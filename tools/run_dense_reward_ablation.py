"""Verify dense physiological reward (`dense_phys`) vs sparse fruit-only reward (`sparse_margin`)
across PPO, TD3, and SAC on GreenhouseBench, with full learning-curve logging.

Usage:
  # Fast local verification (1 seed, 3 workers):
  python tools/run_dense_reward_ablation.py --seeds 0 --workers 3

  # Full publication 5-seed cluster run:
  python tools/run_dense_reward_ablation.py --seeds 0 1 2 3 4 --ppo-steps 300000 --offpolicy-steps 150000 --workers 8
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import time

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "docs" / "reports"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def _train_with_curve(cfg: dict) -> dict:
    import torch
    from stable_baselines3 import PPO, SAC, TD3
    from stable_baselines3.common.callbacks import BaseCallback
    from stable_baselines3.common.noise import NormalActionNoise
    from stable_baselines3.common.vec_env import DummyVecEnv, VecNormalize
    from greenhouse_digital_twin.benchmark.baselines import apply_physical_safety_shield
    from greenhouse_digital_twin.benchmark.env import make_env

    torch.set_num_threads(1)
    algo = cfg["algo"]
    seed = cfg["seed"]
    train_task = cfg["train_task"]
    reward_mode = cfg["reward_mode"]
    timesteps = cfg["timesteps"]
    eval_tasks = cfg["eval_tasks"]
    eval_every = cfg["eval_every"]

    raw_train = DummyVecEnv([lambda: make_env(train_task, control_mode="setpoint", reward_mode=reward_mode)])
    vec_train = VecNormalize(raw_train, norm_obs=True, norm_reward=True, clip_obs=10.0)

    curve: list[dict] = []

    class CurveCallback(BaseCallback):
        def __init__(self) -> None:
            super().__init__()
            self._next_eval = eval_every

        def _on_step(self) -> bool:
            if self.num_timesteps >= self._next_eval:
                self._next_eval += eval_every
                obs_rms = vec_train.obs_rms
                env = make_env(train_task, control_mode="setpoint", reward_mode=reward_mode)
                obs, _ = env.reset(seed=100 + seed)
                done = False
                info = {}
                while not done:
                    n_obs = np.clip((obs - obs_rms.mean) / np.sqrt(obs_rms.var + 1e-8), -10.0, 10.0).astype(np.float32)
                    act, _ = self.model.predict(n_obs, deterministic=True)
                    obs, _, term, trunc, info = env.step(act)
                    done = term or trunc
                k = info["kpis"]
                curve.append({
                    "step": int(self.num_timesteps),
                    "margin": k["net_margin_eur_m2"],
                    "yield": k["yield_kg_m2"],
                    "stress_h": round(k["heat_stress_h"] + k["cold_stress_h"] + k["cond_risk_h"], 1),
                })
            return True

    t0 = time.perf_counter()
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
        noise = NormalActionNoise(mean=np.zeros(n_act), sigma=0.12 * np.ones(n_act))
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
            action_noise=noise,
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

    model.learn(total_timesteps=timesteps, callback=CurveCallback())
    train_s = time.perf_counter() - t0
    obs_rms = vec_train.obs_rms

    def _eval(tid: str, use_shield: bool) -> dict:
        env = make_env(tid, control_mode="setpoint", reward_mode=reward_mode)
        obs, _ = env.reset(seed=100 + seed)
        done = False
        info = {}
        while not done:
            n_obs = np.clip((obs - obs_rms.mean) / np.sqrt(obs_rms.var + 1e-8), -10.0, 10.0).astype(np.float32)
            act, _ = model.predict(n_obs, deterministic=True)
            if use_shield:
                act, _ = apply_physical_safety_shield(act, env)
            obs, _, term, trunc, info = env.step(act)
            done = term or trunc
        return dict(info["kpis"])

    eval_raw = {tid: _eval(tid, False) for tid in eval_tasks}
    eval_shield = {tid: _eval(tid, True) for tid in eval_tasks}
    return {
        "algo": algo,
        "seed": seed,
        "reward_mode": reward_mode,
        "train_seconds": round(train_s, 1),
        "curve": curve,
        "eval": eval_raw,
        "eval_shield": eval_shield,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--train-task", default="L1-agc4-dwarf")
    parser.add_argument("--seeds", type=int, nargs="+", default=[0])
    parser.add_argument("--ppo-steps", type=int, default=120_000)
    parser.add_argument("--offpolicy-steps", type=int, default=60_000)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--output", type=Path, default=OUT_DIR / "GREENHOUSEBENCH_DENSE_REWARD_VERIFY_20261219.json")
    args = parser.parse_args()

    eval_tasks = [
        "L1-agc4-dwarf",
        "L2-beijing-winter-retrofit",
        "L2-shanghai-humid-retrofit",
        "L2-riyadh-hot-retrofit",
        "L3-dynamic-tariff-safety",
    ]

    jobs = []
    for s in args.seeds:
        for algo, steps in (("ppo", args.ppo_steps), ("td3", args.offpolicy_steps), ("sac", args.offpolicy_steps)):
            jobs.append({
                "algo": algo,
                "seed": s,
                "train_task": args.train_task,
                "reward_mode": "dense_phys",
                "timesteps": steps,
                "eval_tasks": eval_tasks,
                "eval_every": max(10_000, steps // 6),
            })

    t0 = time.perf_counter()
    with ProcessPoolExecutor(max_workers=min(args.workers, len(jobs))) as pool:
        runs = list(pool.map(_train_with_curve, jobs))
    wall_s = round(time.perf_counter() - t0, 1)

    payload = {
        "train_task": args.train_task,
        "reward_mode": "dense_phys",
        "seeds": args.seeds,
        "wall_seconds": wall_s,
        "runs": runs,
    }
    args.output.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Completed {len(runs)} runs in {wall_s}s -> {args.output}")
    for r in runs:
        e = r["eval"]["L1-agc4-dwarf"]
        es = r["eval_shield"]["L1-agc4-dwarf"]
        print(
            f"  {r['algo'].upper():3s} seed={r['seed']} | L1-agc4-dwarf Raw: {e['net_margin_eur_m2']:+6.2f} EUR ({e['yield_kg_m2']:.2f} kg) "
            f"| Shield: {es['net_margin_eur_m2']:+6.2f} EUR ({es['yield_kg_m2']:.2f} kg)"
        )


if __name__ == "__main__":
    main()
