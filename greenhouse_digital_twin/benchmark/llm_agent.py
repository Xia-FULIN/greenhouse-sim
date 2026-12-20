"""Standardized LLM Agent Controller & SafeLoop Benchmark Protocol for GreenhouseBench.

Follows the 2025-2026 hierarchical supervisory LLM control paradigm (AgroNova / SafeLoop / LLM-BEMS):
  - High-level LLM Supervisor is queried once per day (60 calls per 60-day season, ~$0.02-$0.10/season)
    with structured JSON telemetry, 24-hour weather & electricity tariff forecast, and optional
    3-day episodic reflection memory (yield gained, energy bill, stress hours).
  - Outputs a structured JSON Daily Climate Schedule (`day_heat_c`, `night_heat_c`, `vent_band_c`,
    `co2_ppm`, `valley_led`, `day_led`, `night_es`, `night_bs`, `reasoning`).
  - Optional white-box `SafetyShield` (SafeLoop) gates unsafe LLM actions and tracks exact
    `safety_override_rate`, `schema_valid_rate`, latency, and token usage.

Works with ANY OpenAI-compatible HTTP endpoint (OpenAI, DeepSeek, Qwen/DashScope, Gemini,
OpenRouter, vLLM, Ollama) using Python's standard library (zero extra dependencies).
"""
from __future__ import annotations

from dataclasses import dataclass
import json
import os
import re
import time
from typing import Any, Callable
import urllib.request

import numpy as np

from greenhouse_digital_twin.benchmark.baselines import (
    BaseController,
    _pack_setpoint,
    apply_physical_safety_shield,
)
from greenhouse_digital_twin.benchmark.env import GreenhouseBenchEnv
from greenhouse_digital_twin.benchmark.tasks import TaskSpec

SYSTEM_PROMPT = """You are an expert commercial Venlo greenhouse head grower and climate-control AI agent.
Your goal is to maximize net economic margin (crop revenue minus heating, electricity, and CO2 costs)
while preventing crop stress (frost < 12C, blossom-drop heat > 30C, Botrytis condensation > 90% RH).

Every day you receive a JSON summary of the crop, hardware retrofits, electricity tariff, 24-hour
weather forecast, and (if enabled) recent daily performance feedback.
Respond with ONLY a single valid JSON object (no markdown fences, no extra text) with these exact keys:
{
  "day_heat_c": float (12.0 to 25.0),
  "night_heat_c": float (12.0 to 22.0),
  "vent_band_c": float (1.0 to 7.0, degrees above heating setpoint before roof vents open),
  "co2_ppm": float (420.0 to 1100.0, daytime/lit target),
  "valley_led": float (0.0 to 1.0, supplemental LED dimming during off-peak 23:00-07:00),
  "day_led": float (0.0 to 1.0, supplemental LED dimming during overcast daytime 07:00-16:00),
  "night_es": float (0.0 to 1.0, thermal energy screen closure at night/low radiation),
  "night_bs": float (0.0 to 1.0, blackout screen closure when night LED is active),
  "reasoning": string (1 short sentence explaining today's key trade-off)
}"""


@dataclass
class DailySchedule:
    day_heat_c: float = 20.0
    night_heat_c: float = 16.5
    vent_band_c: float = 3.0
    co2_ppm: float = 750.0
    valley_led: float = 0.0
    day_led: float = 0.0
    night_es: float = 0.90
    night_bs: float = 0.0
    reasoning: str = "fallback_default"

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DailySchedule":
        def _f(key: str, default: float, lo: float, hi: float) -> float:
            val = float(d.get(key, default))
            return max(lo, min(hi, val))

        return cls(
            day_heat_c=_f("day_heat_c", 20.0, 12.0, 25.0),
            night_heat_c=_f("night_heat_c", 16.5, 12.0, 22.0),
            vent_band_c=_f("vent_band_c", 3.0, 1.0, 7.0),
            co2_ppm=_f("co2_ppm", 750.0, 420.0, 1100.0),
            valley_led=_f("valley_led", 0.0, 0.0, 1.0),
            day_led=_f("day_led", 0.0, 0.0, 1.0),
            night_es=_f("night_es", 0.90, 0.0, 1.0),
            night_bs=_f("night_bs", 0.0, 0.0, 1.0),
            reasoning=str(d.get("reasoning", ""))[:200],
        )


def _extract_json_object(text: str) -> dict[str, Any]:
    s = text.strip()
    if s.startswith("```"):
        s = re.sub(r"^```(?:json)?\s*", "", s)
        s = re.sub(r"\s*```$", "", s)
    start = s.find("{")
    end = s.rfind("}")
    if start < 0 or end <= start:
        raise ValueError("No JSON object found in LLM response")
    return json.loads(s[start : end + 1])


def make_openai_compat_caller(
    *,
    model: str,
    api_key: str | None = None,
    base_url: str | None = None,
    temperature: float = 0.1,
    timeout_s: float = 45.0,
) -> Callable[[str, str], tuple[str, dict[str, int]]]:
    """Build a zero-dependency OpenAI-compatible chat completions caller."""
    resolved_key = api_key or os.environ.get("OPENAI_API_KEY") or ""
    resolved_base = (base_url or os.environ.get("OPENAI_BASE_URL") or "https://api.openai.com/v1").rstrip("/")
    endpoint = f"{resolved_base}/chat/completions"

    def _call(system_prompt: str, user_prompt: str) -> tuple[str, dict[str, int]]:
        payload = {
            "model": model,
            "temperature": temperature,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        body = json.dumps(payload).encode("utf-8")
        headers = {"Content-Type": "application/json"}
        if resolved_key:
            headers["Authorization"] = f"Bearer {resolved_key}"
        req = urllib.request.Request(endpoint, data=body, headers=headers, method="POST")
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        content = data["choices"][0]["message"]["content"]
        usage = data.get("usage", {})
        return content, {
            "prompt_tokens": int(usage.get("prompt_tokens", 0)),
            "completion_tokens": int(usage.get("completion_tokens", 0)),
        }

    return _call


class LLMAgentController(BaseController):
    """Supervisory Daily LLM Agent with optional 3-day Reflection Memory & White-Box SafetyShield."""

    def __init__(
        self,
        llm_call: Callable[[str, str], tuple[str, dict[str, int]]],
        *,
        model_name: str = "llm-agent",
        use_reflection: bool = True,
        use_safety_shield: bool = True,
        replan_interval_hours: int = 24,
    ) -> None:
        self.llm_call = llm_call
        self.model_name = model_name
        self.use_reflection = bool(use_reflection)
        self.use_safety_shield = bool(use_safety_shield)
        self.replan_interval_hours = int(replan_interval_hours)
        suffix = ("+Reflect" if use_reflection else "+ZeroShot") + ("+Shield" if use_safety_shield else "")
        self.name = f"LLM({model_name}){suffix}"

    def reset(self, spec: TaskSpec) -> None:
        super().reset(spec)
        self.schedule = DailySchedule(
            day_heat_c=18.5 if spec.crop_name == "lettuce" else 20.0,
            night_heat_c=15.0 if spec.crop_name == "lettuce" else 16.5,
        )
        self._last_plan_slot = -1
        self._memory: list[dict[str, Any]] = []
        self._prev_snap = {"rev": 0.0, "cost": 0.0, "yield": 0.0, "heat": 0.0, "elec": 0.0, "stress": 0.0}
        self.stats = {
            "api_calls": 0,
            "schema_valid": 0,
            "schema_errors": 0,
            "shield_overrides": 0,
            "total_steps": 0,
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_latency_ms": 0.0,
        }

    def _build_prompt(self, env: GreenhouseBenchEnv, day_idx: int) -> str:
        h24 = min(int(round(86400 / env.dt_s)), env.total_steps - env.step_idx)
        ws = [env.weather[env.step_idx + k] for k in range(max(1, h24))]
        t_outs = [w.t_out for w in ws]
        rh_outs = [w.rh_out for w in ws]
        nat_dli = sum(w.par_out * env.hw.par_sol_trans * env._opt_mult * env.dt_s for w in ws) / 1e6
        prices = [env._elec_price(w.hour_of_day) for w in ws]
        tf = env.task_spec.tariff

        state_summary: dict[str, Any] = {
            "task_id": env.task_spec.task_id,
            "crop": env.task_spec.crop_name,
            "day": f"{day_idx + 1}/{env.episode_days}",
            "crop_price_eur_per_unit": env.task_spec.crop_price_eur_unit,
            "hardware": {
                "cover": env.retrofit.cover_material,
                "top_led_max_par": env.retrofit.top_led_max_par,
                "pad_fan": env.retrofit.pad_fan_spec,
                "dehum": env.retrofit.dehum_spec,
                "ext_shade_pct": env.retrofit.ext_shade_pct,
            },
            "tariff": {
                "heat_eur_kwh": tf.heat_eur_kwh,
                "elec_valley_eur_kwh": tf.elec_valley_eur_kwh,
                "elec_peak_eur_kwh": tf.elec_peak_eur_kwh,
                "dynamic_peak_mult": tf.dynamic_peak_mult,
                "co2_eur_kg": tf.co2_eur_kg,
            },
            "current_indoor": {
                "T_c": round(env.T, 1),
                "RH_pct": round(env.rh, 1),
                "CO2_ppm": round(env.co2, 0),
                "LAI": round(env.lai, 2),
                "crop_health": round(env.crop_health, 3),
                "cum_yield_kg_m2": round(env.cum_yield_kg_m2, 3),
                "cum_margin_eur_m2": round(env.cum_revenue_eur - env.cum_cost_eur, 2),
            },
            "forecast_next_24h": {
                "t_out_min_c": round(min(t_outs), 1),
                "t_out_max_c": round(max(t_outs), 1),
                "rh_out_mean_pct": round(sum(rh_outs) / len(rh_outs), 0),
                "natural_indoor_dli_mol_m2_d": round(nat_dli, 1),
                "elec_min_eur_kwh": round(min(prices), 3),
                "elec_max_eur_kwh": round(max(prices), 3),
            },
        }
        if self.use_reflection and self._memory:
            state_summary["recent_daily_feedback"] = self._memory[-3:]
        return json.dumps(state_summary, ensure_ascii=False)

    def _record_daily_feedback(self, env: GreenhouseBenchEnv, day_idx: int) -> None:
        cur_stress = env.heat_stress_h + env.cold_stress_h + env.cond_risk_h
        d_rev = env.cum_revenue_eur - self._prev_snap["rev"]
        d_cost = env.cum_cost_eur - self._prev_snap["cost"]
        d_y = env.cum_yield_kg_m2 - self._prev_snap["yield"]
        d_h = env.cum_heat_kwh - self._prev_snap["heat"]
        d_e = env.cum_elec_kwh - self._prev_snap["elec"]
        d_s = cur_stress - self._prev_snap["stress"]
        self._memory.append({
            "day": day_idx,
            "margin_delta_eur": round(d_rev - d_cost, 3),
            "yield_delta_kg": round(d_y, 3),
            "heat_kwh": round(d_h, 2),
            "elec_kwh": round(d_e, 2),
            "stress_hours": round(d_s, 1),
        })
        self._prev_snap = {
            "rev": env.cum_revenue_eur,
            "cost": env.cum_cost_eur,
            "yield": env.cum_yield_kg_m2,
            "heat": env.cum_heat_kwh,
            "elec": env.cum_elec_kwh,
            "stress": cur_stress,
        }

    def act(self, obs: np.ndarray, env: GreenhouseBenchEnv) -> np.ndarray:
        elapsed_h = (env.step_idx * env.dt_s) / 3600.0
        slot = int(elapsed_h // self.replan_interval_hours)
        day_idx = int(elapsed_h // 24.0)

        if slot != self._last_plan_slot:
            if self._last_plan_slot >= 0:
                self._record_daily_feedback(env, day_idx)
            self._last_plan_slot = slot
            prompt = self._build_prompt(env, day_idx)
            t0 = time.perf_counter()
            self.stats["api_calls"] += 1
            try:
                raw_txt, usage = self.llm_call(SYSTEM_PROMPT, prompt)
                self.stats["total_latency_ms"] += (time.perf_counter() - t0) * 1000.0
                self.stats["prompt_tokens"] += usage.get("prompt_tokens", 0)
                self.stats["completion_tokens"] += usage.get("completion_tokens", 0)
                parsed = _extract_json_object(raw_txt)
                self.schedule = DailySchedule.from_dict(parsed)
                self.stats["schema_valid"] += 1
            except Exception:
                self.stats["total_latency_ms"] += (time.perf_counter() - t0) * 1000.0
                self.stats["schema_errors"] += 1

        # Execute the LLM's daily schedule at the current sub-step
        w = env.weather[env.step_idx]
        hour = w.hour_of_day
        sc = self.schedule
        is_day = 7.0 <= hour < 19.0
        is_valley = hour >= 23.0 or hour < 7.0
        is_peak_surge = env.task_spec.tariff.dynamic_peak_mult > 1.0 and (16.0 <= hour < 21.0)

        if env.retrofit.top_led_max_par <= 0 or is_peak_surge:
            led = 0.0
        elif is_valley:
            led = sc.valley_led
        elif 7.0 <= hour < 16.0 and w.rad < 120.0:
            led = sc.day_led
        else:
            led = 0.0

        t_heat = sc.day_heat_c if (is_day or led > 0.15) else sc.night_heat_c
        es = sc.night_es if (w.rad < 30.0 and w.t_out < 15.0) else 0.0
        bs = sc.night_bs if (led > 0.1 and w.rad < 5.0 and w.t_out < 16.0) else 0.0
        co2_sp = sc.co2_ppm if ((w.rad > 30.0 or led > 0.15) and w.t_out < 26.0) else 420.0

        raw_act = _pack_setpoint(t_heat, sc.vent_band_c, co2_sp, led, es, bs)
        self.stats["total_steps"] += 1
        if self.use_safety_shield:
            safe_act, hit = apply_physical_safety_shield(raw_act, env)
            if hit:
                self.stats["shield_overrides"] += 1
            return safe_act
        return raw_act

    def agent_metrics(self) -> dict[str, float]:
        calls = max(1, self.stats["api_calls"])
        steps = max(1, self.stats["total_steps"])
        return {
            "api_calls": self.stats["api_calls"],
            "schema_valid_pct": round(100.0 * self.stats["schema_valid"] / calls, 1),
            "safety_override_pct": round(100.0 * self.stats["shield_overrides"] / steps, 2),
            "avg_latency_ms": round(self.stats["total_latency_ms"] / calls, 1),
            "prompt_tokens": self.stats["prompt_tokens"],
            "completion_tokens": self.stats["completion_tokens"],
        }
