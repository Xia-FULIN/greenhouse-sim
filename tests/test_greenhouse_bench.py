"""Automated regression & Gymnasium compliance tests for GreenhouseBench."""
from __future__ import annotations

import numpy as np
import pytest
from gymnasium.utils.env_checker import check_env

from greenhouse_digital_twin.benchmark import TASKS, list_tasks, make_env
from greenhouse_digital_twin.benchmark.baselines import (
    IDEASChampionController,
    RuleBasedController,
    SafetyShieldedController,
    apply_physical_safety_shield,
    make_residual_env,
)


@pytest.mark.parametrize("control_mode", ["setpoint", "actuator"])
def test_gymnasium_env_checker_passes(control_mode):
    env = make_env("L1-agc4-dwarf", control_mode=control_mode, episode_days=2)
    check_env(env, skip_render_check=True)


def test_all_12_standard_tasks_step_cleanly():
    tasks = list_tasks()
    assert len(tasks) == 12
    for tid in tasks:
        env = make_env(tid, episode_days=1)
        obs, info = env.reset(seed=0)
        assert obs.shape == (16,)
        assert np.all(np.isfinite(obs))
        ctrl = RuleBasedController()
        ctrl.reset(env.task_spec)
        done = False
        while not done:
            obs, r, term, trunc, info = env.step(ctrl.act(obs, env))
            assert np.isfinite(r)
            assert np.all(np.isfinite(obs))
            done = term or trunc
        assert "kpis" in info
        assert info["kpis"]["energy_closure_err_pct"] < 0.25
        assert info["kpis"]["moisture_closure_err_pct"] < 1.00


def test_beijing_winter_double_glass_retrofit_saves_heating_energy():
    def run_heat(task_id: str) -> float:
        env = make_env(task_id, episode_days=10)
        ctrl = IDEASChampionController()
        ctrl.reset(env.task_spec)
        obs, _ = env.reset(seed=7)
        done = False
        while not done:
            obs, _, term, trunc, info = env.step(ctrl.act(obs, env))
            done = term or trunc
        return info["kpis"]["heat_kwh_m2"]

    heat_base = run_heat("L2-beijing-winter-base")
    heat_ret = run_heat("L2-beijing-winter-retrofit")
    assert heat_ret < heat_base * 0.85, f"Double-glass retrofit should cut Beijing heating: {heat_base} vs {heat_ret}"


def test_riyadh_hot_pad_fan_retrofit_cuts_heat_stress():
    def run_stress(task_id: str) -> float:
        env = make_env(task_id, episode_days=10)
        ctrl = RuleBasedController()
        ctrl.reset(env.task_spec)
        obs, _ = env.reset(seed=7)
        done = False
        while not done:
            obs, _, term, trunc, info = env.step(ctrl.act(obs, env))
            done = term or trunc
        return info["kpis"]["heat_stress_h"]

    stress_base = run_stress("L2-riyadh-hot-base")
    stress_ret = run_stress("L2-riyadh-hot-retrofit")
    assert stress_ret < stress_base * 0.70, f"Pad&Fan+ExtShade should cut Riyadh heat stress: {stress_base} vs {stress_ret}"


@pytest.mark.parametrize("control_mode", ["setpoint", "actuator"])
def test_safety_shield_protects_against_extreme_cold_and_heat(control_mode):
    env = make_env("L2-beijing-winter-base", control_mode=control_mode, episode_days=2)
    env.reset(seed=0)
    # Simulate an unsafe zero-heating RL action during cold conditions
    env.T = 11.0
    unsafe = np.zeros(env.action_space.shape, dtype=np.float32)
    safe, hit = apply_physical_safety_shield(unsafe, env)
    assert hit is True
    assert float(safe[0]) > 0.25

    # Simulate an unsafe full-heating + closed-vent action during extreme heat
    env.T = 33.0
    unsafe_hot = np.zeros(env.action_space.shape, dtype=np.float32)
    unsafe_hot[0] = 1.0
    safe_hot, hit_hot = apply_physical_safety_shield(unsafe_hot, env)
    assert hit_hot is True
    assert float(safe_hot[0]) < 0.35

    # Wrapped controller runs cleanly end-to-end
    if control_mode == "setpoint":
        shielded = SafetyShieldedController(RuleBasedController())
        shielded.reset(env.task_spec)
        obs, _ = env.reset(seed=0)
        obs, r, _, _, _ = env.step(shielded.act(obs, env))
        assert np.all(np.isfinite(obs)) and np.isfinite(r)


@pytest.mark.parametrize("base", ["mpc", "ideas"])
def test_residual_rl_env_passes_gymnasium_checker(base):
    env = make_residual_env("L1-agc4-dwarf", base=base, episode_days=2)
    check_env(env, skip_render_check=True)
    obs, _ = env.reset(seed=0)
    assert obs.shape == (20,)
    obs, r, term, trunc, info = env.step(np.zeros(6, dtype=np.float32))
    assert np.all(np.isfinite(obs)) and np.isfinite(r)


def test_llm_agent_controller_reflection_and_safeloop():
    import json as _json
    from greenhouse_digital_twin.benchmark.llm_agent import LLMAgentController

    prompts_seen = []

    def mock_llm(sys_p: str, usr_p: str):
        prompts_seen.append(_json.loads(usr_p))
        if len(prompts_seen) == 2:
            return "not valid json", {"prompt_tokens": 100, "completion_tokens": 10}
        return _json.dumps({
            "day_heat_c": 20.5,
            "night_heat_c": 16.0,
            "vent_band_c": 3.5,
            "co2_ppm": 800.0,
            "valley_led": 0.8,
            "day_led": 0.0,
            "night_es": 0.95,
            "night_bs": 0.95,
            "reasoning": "Use off-peak LED with closed screens.",
        }), {"prompt_tokens": 250, "completion_tokens": 60}

    env = make_env("L1-agc4-dwarf", control_mode="setpoint", decision_interval_steps=12, episode_days=3)
    ctrl = LLMAgentController(mock_llm, model_name="mock-llm", use_reflection=True, use_safety_shield=True)
    obs, _ = env.reset(seed=0)
    ctrl.reset(env.task_spec)
    done = False
    info = {}
    while not done:
        obs, _, term, trunc, info = env.step(ctrl.act(obs, env))
        done = term or trunc
    am = ctrl.agent_metrics()
    assert am["api_calls"] == 3
    assert am["schema_valid_pct"] == pytest.approx(66.7, abs=0.2)
    assert "recent_daily_feedback" in prompts_seen[-1]
    assert "kpis" in info
