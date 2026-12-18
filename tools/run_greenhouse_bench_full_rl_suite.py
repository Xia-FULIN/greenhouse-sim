"""Run complete 12-task GreenhouseBench RL suite (PPO, SAC, TD3 + SafetyShield)
and Setpoint vs. Direct Actuator Control ablation.

Outputs:
  - docs/reports/GREENHOUSEBENCH_FULL_RL_12TASKS_20261218.json
  - docs/reports/GREENHOUSEBENCH_ACTUATOR_ABLATION_20261218.json
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import time

from tools.train_benchmark_rl import _run_single_seed

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "docs" / "reports"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def run_full_12task_rl() -> dict:
    dwarf_evals = [
        "L1-agc4-dwarf",
        "L2-beijing-winter-base",
        "L2-beijing-winter-retrofit",
        "L2-shanghai-humid-base",
        "L2-shanghai-humid-retrofit",
        "L2-riyadh-hot-base",
        "L2-riyadh-hot-retrofit",
        "L3-dynamic-tariff-safety",
    ]
    lettuce_evals = ["L1-agc3-lettuce", "L3-sensor-fault-robust"]
    cucumber_evals = ["L1-agc1-cucumber"]
    cherry_evals = ["L1-agc2-cherry"]

    specs = [
        ("L1-agc1-cucumber", cucumber_evals),
        ("L1-agc2-cherry", cherry_evals),
        ("L1-agc3-lettuce", lettuce_evals),
        ("L1-agc4-dwarf", dwarf_evals),
    ]
    algo_steps = [("ppo", 120_000), ("td3", 60_000), ("sac", 60_000)]

    jobs = []
    for train_task, eval_tasks in specs:
        for algo, steps in algo_steps:
            jobs.append(
                {
                    "algo": algo,
                    "seed": 0,
                    "train_task": train_task,
                    "control_mode": "setpoint",
                    "timesteps": steps,
                    "eval_tasks": eval_tasks,
                    "eval_shield": True,
                }
            )

    t0 = time.perf_counter()
    print(f"[Suite A] Launching {len(jobs)} jobs (4 L1 crops x PPO/TD3/SAC + SafetyShield) across 6 workers...")
    with ProcessPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(_run_single_seed, jobs))
    elapsed = time.perf_counter() - t0
    print(f"[Suite A] Completed in {elapsed:.1f}s")

    by_task: dict[str, dict] = {}
    train_times: dict[str, float] = {}
    for job, res in zip(jobs, results):
        algo = job["algo"]
        train_times[f"{job['train_task']}:{algo}"] = res["train_seconds"]
        for tid in job["eval_tasks"]:
            entry = by_task.setdefault(tid, {})
            entry[algo] = res["eval"][tid]
            entry[f"{algo}_shield"] = res["eval_shield"][tid]

    payload = {
        "protocol": "L1 in-distribution training + zero-shot L2/L3 evaluation (with & without white-box SafetyShield)",
        "control_mode": "setpoint",
        "timesteps": {"ppo": 120_000, "td3": 60_000, "sac": 60_000},
        "total_wall_seconds": round(elapsed, 1),
        "train_times": train_times,
        "results": by_task,
    }
    out_path = OUT_DIR / "GREENHOUSEBENCH_FULL_RL_12TASKS_20261218.json"
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[Suite A] Saved -> {out_path}")
    return payload


def run_actuator_ablation() -> dict:
    eval_tasks = [
        "L1-agc4-dwarf",
        "L2-beijing-winter-retrofit",
        "L2-riyadh-hot-retrofit",
        "L3-dynamic-tariff-safety",
    ]
    jobs = [
        {
            "algo": algo,
            "seed": 0,
            "train_task": "L1-agc4-dwarf",
            "control_mode": "actuator",
            "timesteps": steps,
            "eval_tasks": eval_tasks,
            "eval_shield": True,
        }
        for algo, steps in [("ppo", 120_000), ("td3", 60_000), ("sac", 60_000)]
    ]

    t0 = time.perf_counter()
    print(f"[Suite B] Launching {len(jobs)} direct-actuator jobs (PPO/TD3/SAC + SafetyShield)...")
    with ProcessPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(_run_single_seed, jobs))
    elapsed = time.perf_counter() - t0
    print(f"[Suite B] Completed in {elapsed:.1f}s")

    by_task: dict[str, dict] = {}
    for job, res in zip(jobs, results):
        algo = job["algo"]
        for tid in eval_tasks:
            entry = by_task.setdefault(tid, {})
            entry[f"{algo}_actuator"] = res["eval"][tid]
            entry[f"{algo}_actuator_shield"] = res["eval_shield"][tid]

    payload = {
        "protocol": "Direct 7-D actuator control mode (L1-agc4-dwarf train -> zero-shot OOD eval, with & without SafetyShield)",
        "control_mode": "actuator",
        "timesteps": {"ppo": 120_000, "td3": 60_000, "sac": 60_000},
        "total_wall_seconds": round(elapsed, 1),
        "results": by_task,
    }
    out_path = OUT_DIR / "GREENHOUSEBENCH_ACTUATOR_ABLATION_20261218.json"
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[Suite B] Saved -> {out_path}")
    return payload


if __name__ == "__main__":
    run_full_12task_rl()
    run_actuator_ablation()
