"""Multi-seed Stable-Baselines3 (PPO / SAC) training & zero-shot OOD evaluation for GreenhouseBench.

Features:
  - VecNormalize observation normalization (frozen at evaluation, zero leakage)
  - Parallel multi-seed execution (--workers N) with torch.set_num_threads(1)
  - RLiable-style summary statistics: Mean +/- Std and Interquartile Mean (IQM)

Usage:
  python tools/train_benchmark_rl.py --algo ppo --train-task L1-agc4-dwarf --timesteps 250000 --seeds 0 1 2 3 4 --workers 4
  python tools/train_benchmark_rl.py --algo sac --train-task L1-agc4-dwarf --timesteps 120000 --seeds 0 1 2 3 4 --workers 4
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import statistics
import time

import numpy as np


def _iqm(values: list[float]) -> float:
    arr = sorted(values)
    n = len(arr)
    if n < 4:
        return sum(arr) / max(1, n)
    lo = n // 4
    hi = n - lo
    return sum(arr[lo:hi]) / max(1, hi - lo)


def _run_single_seed(cfg: dict) -> dict:
    import torch
    from stable_baselines3 import PPO, SAC, TD3
    from stable_baselines3.common.noise import NormalActionNoise
    from stable_baselines3.common.vec_env import DummyVecEnv, VecNormalize
    from greenhouse_digital_twin.benchmark.baselines import apply_physical_safety_shield
    from greenhouse_digital_twin.benchmark.env import make_env

    torch.set_num_threads(1)
    algo = cfg["algo"]
    seed = cfg["seed"]
    train_task = cfg["train_task"]
    control_mode = cfg["control_mode"]
    reward_mode = cfg.get("reward_mode", "dense_phys")
    timesteps = cfg["timesteps"]
    eval_tasks = cfg["eval_tasks"]
    eval_shield = bool(cfg.get("eval_shield", False))

    t0 = time.perf_counter()
    raw_train = DummyVecEnv([lambda: make_env(train_task, control_mode=control_mode, reward_mode=reward_mode)])
    vec_train = VecNormalize(raw_train, norm_obs=True, norm_reward=True, clip_obs=10.0)

    if algo == "ppo":
        model = PPO(
            "MlpPolicy",
            vec_train,
            seed=seed,
            n_steps=2048,
            batch_size=256,
            learning_rate=3e-4,
            gamma=0.995,
            gae_lambda=0.95,
            device="cpu",
            verbose=0,
        )
    elif algo == "td3":
        n_act = raw_train.action_space.shape[0]
        action_noise = NormalActionNoise(mean=np.zeros(n_act), sigma=0.12 * np.ones(n_act))
        model = TD3(
            "MlpPolicy",
            vec_train,
            seed=seed,
            batch_size=256,
            learning_rate=3e-4,
            gamma=0.995,
            buffer_size=100_000,
            learning_starts=2000,
            train_freq=4,
            gradient_steps=2,
            action_noise=action_noise,
            device="cpu",
            verbose=0,
        )
    else:
        model = SAC(
            "MlpPolicy",
            vec_train,
            seed=seed,
            batch_size=256,
            learning_rate=3e-4,
            gamma=0.995,
            buffer_size=100_000,
            learning_starts=2000,
            train_freq=4,
            gradient_steps=2,
            device="cpu",
            verbose=0,
        )

    model.learn(total_timesteps=timesteps)
    train_s = time.perf_counter() - t0

    # Frozen observation normalizer stats from training (strict zero-shot OOD)
    obs_rms = vec_train.obs_rms

    def _eval_one(tid: str, use_shield: bool) -> dict:
        env = make_env(tid, control_mode=control_mode)
        obs, _ = env.reset(seed=100 + seed)
        done = False
        tot_r = 0.0
        interventions = 0
        steps = 0
        info = {}
        while not done:
            norm_obs = np.clip((obs - obs_rms.mean) / np.sqrt(obs_rms.var + 1e-8), -10.0, 10.0).astype(np.float32)
            act, _ = model.predict(norm_obs, deterministic=True)
            if use_shield:
                act, hit = apply_physical_safety_shield(act, env)
                if hit:
                    interventions += 1
            obs, r, term, trunc, info = env.step(act)
            tot_r += r
            steps += 1
            done = term or trunc
        k = dict(info["kpis"])
        k["total_reward"] = round(tot_r, 3)
        if use_shield:
            k["shield_intervention_pct"] = round(100.0 * interventions / max(1, steps), 1)
        return k

    eval_out = {}
    eval_shield_out = {}
    for tid in eval_tasks:
        eval_out[tid] = _eval_one(tid, use_shield=False)
        if eval_shield:
            eval_shield_out[tid] = _eval_one(tid, use_shield=True)

    res = {"seed": seed, "train_seconds": round(train_s, 1), "eval": eval_out}
    if eval_shield:
        res["eval_shield"] = eval_shield_out
    return res


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--algo", choices=("ppo", "sac", "td3"), default="ppo")
    parser.add_argument("--train-task", default="L1-agc4-dwarf")
    parser.add_argument("--control-mode", choices=("setpoint", "actuator"), default="setpoint")
    parser.add_argument("--reward-mode", choices=("dense_phys", "sparse_margin"), default="dense_phys")
    parser.add_argument("--eval-shield", action="store_true")
    parser.add_argument("--timesteps", type=int, default=200_000)
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument(
        "--eval-tasks",
        nargs="+",
        default=[
            "L1-agc4-dwarf",
            "L2-beijing-winter-base",
            "L2-beijing-winter-retrofit",
            "L3-dynamic-tariff-safety",
        ],
    )
    parser.add_argument("--output", type=Path, default=Path("docs/reports/GREENHOUSEBENCH_RL_RESULTS.json"))
    args = parser.parse_args()

    jobs = [
        {
            "algo": args.algo,
            "seed": s,
            "train_task": args.train_task,
            "control_mode": args.control_mode,
            "reward_mode": args.reward_mode,
            "timesteps": args.timesteps,
            "eval_tasks": args.eval_tasks,
            "eval_shield": args.eval_shield,
        }
        for s in args.seeds
    ]

    t_all = time.perf_counter()
    if args.workers > 1 and len(jobs) > 1:
        with ProcessPoolExecutor(max_workers=min(args.workers, len(jobs))) as pool:
            runs = list(pool.map(_run_single_seed, jobs))
    else:
        runs = [_run_single_seed(j) for j in jobs]
    total_s = time.perf_counter() - t_all

    summary = {}
    print(f"\n=== {args.algo.upper()} ({len(runs)} seeds, {args.timesteps} steps, total {total_s:.1f}s) ===")
    for tid in args.eval_tasks:
        margins = [r["eval"][tid]["net_margin_eur_m2"] for r in runs]
        yields = [r["eval"][tid]["yield_kg_m2"] for r in runs]
        stress = [r["eval"][tid]["heat_stress_h"] + r["eval"][tid]["cold_stress_h"] + r["eval"][tid]["cond_risk_h"] for r in runs]
        m_mean = statistics.mean(margins)
        m_std = statistics.stdev(margins) if len(margins) > 1 else 0.0
        m_iqm = _iqm(margins)
        summary[tid] = {
            "margin_mean": round(m_mean, 3),
            "margin_std": round(m_std, 3),
            "margin_iqm": round(m_iqm, 3),
            "yield_mean": round(statistics.mean(yields), 3),
            "stress_h_mean": round(statistics.mean(stress), 1),
        }
        print(
            f"  {tid:28s} | Margin = {m_mean:+6.2f} +/- {m_std:4.2f} EUR/m2 (IQM {m_iqm:+6.2f}) "
            f"| Yield = {statistics.mean(yields):.2f} kg/m2 | Stress = {statistics.mean(stress):.1f} h"
        )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "algo": args.algo,
        "train_task": args.train_task,
        "control_mode": args.control_mode,
        "timesteps": args.timesteps,
        "seeds": args.seeds,
        "total_wall_seconds": round(total_s, 1),
        "summary": summary,
        "runs": runs,
    }
    args.output.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Saved -> {args.output}")


if __name__ == "__main__":
    main()
