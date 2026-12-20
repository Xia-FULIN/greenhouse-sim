"""Evaluate any OpenAI-compatible LLM Agent (DeepSeek, Qwen, GPT-4o, Gemini, Claude, Ollama)
on GreenhouseBench under the standardized Daily Supervisory + Reflection + SafeLoop protocol.

Examples:
  # DeepSeek-V3 / DeepSeek-Chat (~60 calls/season, ~$0.02 per task!)
  python tools/run_llm_agent_benchmark.py --model deepseek-chat --base-url https://api.deepseek.com/v1 --api-key $DEEPSEEK_API_KEY

  # Qwen-Plus (Alibaba DashScope OpenAI-compatible endpoint)
  python tools/run_llm_agent_benchmark.py --model qwen-plus --base-url https://dashscope.aliyuncs.com/compatible-mode/v1 --api-key $DASHSCOPE_API_KEY

  # GPT-4o-mini
  python tools/run_llm_agent_benchmark.py --model gpt-4o-mini --api-key $OPENAI_API_KEY

  # Local Ollama (Llama-3 / Qwen2.5, zero cost)
  python tools/run_llm_agent_benchmark.py --model qwen2.5:14b --base-url http://localhost:11434/v1 --api-key ollama
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path

from greenhouse_digital_twin.benchmark.env import make_env
from greenhouse_digital_twin.benchmark.llm_agent import (
    LLMAgentController,
    make_openai_compat_caller,
)

DEFAULT_TASKS = [
    "L1-agc1-cucumber",
    "L1-agc4-dwarf",
    "L2-beijing-winter-retrofit",
    "L2-shanghai-humid-retrofit",
    "L2-riyadh-hot-retrofit",
    "L3-dynamic-tariff-safety",
]


def evaluate_llm_on_task(
    task_id: str,
    *,
    model: str,
    api_key: str | None,
    base_url: str | None,
    use_reflection: bool,
    use_safety_shield: bool,
    replan_hours: int,
    episode_days: int | None,
) -> dict:
    caller = make_openai_compat_caller(model=model, api_key=api_key, base_url=base_url)
    ctrl = LLMAgentController(
        caller,
        model_name=model,
        use_reflection=use_reflection,
        use_safety_shield=use_safety_shield,
        replan_interval_hours=replan_hours,
    )
    env = make_env(task_id, control_mode="setpoint", decision_interval_steps=12, episode_days=episode_days)
    obs, _ = env.reset(seed=0)
    ctrl.reset(env.task_spec)
    done = False
    info = {}
    while not done:
        act = ctrl.act(obs, env)
        obs, _, term, trunc, info = env.step(act)
        done = term or trunc
    return {
        "task_id": task_id,
        "controller": ctrl.name,
        "kpis": info["kpis"],
        "agent_metrics": ctrl.agent_metrics(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True, help="Model name (e.g. deepseek-chat, qwen-plus, gpt-4o-mini)")
    parser.add_argument("--base-url", default=None, help="OpenAI-compatible base URL")
    parser.add_argument("--api-key", default=None, help="API key (or set OPENAI_API_KEY)")
    parser.add_argument("--tasks", nargs="+", default=DEFAULT_TASKS)
    parser.add_argument("--no-reflection", action="store_true")
    parser.add_argument("--no-shield", action="store_true")
    parser.add_argument("--replan-hours", type=int, default=24)
    parser.add_argument("--episode-days", type=int, default=None)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    out_path = args.output or Path(f"docs/reports/GREENHOUSEBENCH_LLM_{args.model.replace(':', '_').replace('/', '_')}.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    def _run_one(tid: str) -> dict:
        return evaluate_llm_on_task(
            tid,
            model=args.model,
            api_key=args.api_key,
            base_url=args.base_url,
            use_reflection=not args.no_reflection,
            use_safety_shield=not args.no_shield,
            replan_hours=args.replan_hours,
            episode_days=args.episode_days,
        )

    results = {}
    with ThreadPoolExecutor(max_workers=max(1, min(args.workers, len(args.tasks)))) as pool:
        for res in pool.map(_run_one, args.tasks):
            tid = res["task_id"]
            results[tid] = res
            k = res["kpis"]
            am = res["agent_metrics"]
            print(
                f"{tid:28s} | Margin={k['net_margin_eur_m2']:+6.2f} EUR ({k['yield_kg_m2']:5.2f} kg) "
                f"| Valid={am['schema_valid_pct']:5.1f}% | Shield={am['safety_override_pct']:4.1f}% "
                f"| Calls={am['api_calls']} | Latency={am['avg_latency_ms']:.0f}ms | Tokens={am['prompt_tokens']+am['completion_tokens']}",
                flush=True,
            )

    out_path.write_text(json.dumps({"model": args.model, "results": results}, indent=2), encoding="utf-8")
    print(f"Saved -> {out_path}")


if __name__ == "__main__":
    main()
