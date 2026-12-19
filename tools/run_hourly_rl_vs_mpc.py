"""Head-to-head experiment: Fair Hourly-Decision + 24h-Forecast RL (PPO / TD3 / SAC)
vs. IDEAS-Champion and 24h Economic-MPC.

With `decision_interval_steps=12` (1-hour control interval, exact 5-min internal physics),
a 60-day episode is 1,440 RL steps (~12x faster convergence & ~14-day horizon at gamma=0.997).
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import time

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "docs" / "reports"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def _run_job(cfg: dict) -> dict:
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
    reward_mode = cfg["reward_mode"]
    timesteps = cfg["timesteps"]
    eval_tasks = cfg["eval_tasks"]

    env_kwargs = dict(
        control_mode="setpoint",
        reward_mode=reward_mode,
        decision_interval_steps=12,
        include_forecast=True,
    )

    raw_train = DummyVecEnv([lambda: make_env(train_task, **env_kwargs)])
    vec_train = VecNormalize(raw_train, norm_obs=True, norm_reward=True, clip_obs=10.0)

    t0 = time.perf_counter()
    if algo == "ppo":
        model = PPO(
            "MlpPolicy",
            vec_train,
            seed=seed,
            n_steps=2048,
            batch_size=256,
            learning_rate=3e-4,
            gamma=0.997,
            gae_lambda=0.95,
            policy_kwargs=dict(net_arch=[256, 256]),
            device="cpu",
            verbose=0,
        )
    elif algo == "td3":
        n_act = raw_train.action_space.shape[0]
        noise = NormalActionNoise(mean=np.zeros(n_act), sigma=0.10 * np.ones(n_act))
        model = TD3(
            "MlpPolicy",
            vec_train,
            seed=seed,
            batch_size=256,
            learning_rate=3e-4,
            gamma=0.997,
            buffer_size=100_000,
            learning_starts=2000,
            train_freq=2,
            gradient_steps=2,
            action_noise=noise,
            policy_kwargs=dict(net_arch=[256, 256]),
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
            gamma=0.997,
            buffer_size=100_000,
            learning_starts=2000,
            train_freq=2,
            gradient_steps=2,
            policy_kwargs=dict(net_arch=[256, 256]),
            device="cpu",
            verbose=0,
        )

    model.learn(total_timesteps=timesteps)
    train_s = time.perf_counter() - t0
    obs_rms = vec_train.obs_rms

    def _eval(tid: str, use_shield: bool) -> dict:
        env = make_env(tid, **env_kwargs)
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

    return {
        "algo": algo,
        "train_task": train_task,
        "reward_mode": reward_mode,
        "timesteps": timesteps,
        "train_seconds": round(train_s, 1),
        "eval": {tid: _eval(tid, False) for tid in eval_tasks},
        "eval_shield": {tid: _eval(tid, True) for tid in eval_tasks},
    }


def main() -> None:
    dwarf_evals = [
        "L1-agc4-dwarf",
        "L2-beijing-winter-retrofit",
        "L2-shanghai-humid-retrofit",
        "L2-riyadh-hot-retrofit",
        "L3-dynamic-tariff-safety",
    ]
    jobs = [
        # L1-agc4-dwarf: compare PPO / TD3 / SAC (dense_phys) + SAC (pure sparse_margin!)
        {"algo": "ppo", "seed": 0, "train_task": "L1-agc4-dwarf", "reward_mode": "dense_phys", "timesteps": 150_000, "eval_tasks": dwarf_evals},
        {"algo": "td3", "seed": 0, "train_task": "L1-agc4-dwarf", "reward_mode": "dense_phys", "timesteps": 60_000, "eval_tasks": dwarf_evals},
        {"algo": "sac", "seed": 0, "train_task": "L1-agc4-dwarf", "reward_mode": "dense_phys", "timesteps": 60_000, "eval_tasks": dwarf_evals},
        {"algo": "sac", "seed": 0, "train_task": "L1-agc4-dwarf", "reward_mode": "sparse_margin", "timesteps": 60_000, "eval_tasks": dwarf_evals},
        # L1-agc1-cucumber: can converged RL beat IDEAS (+44.50 EUR) & MPC (+44.12 EUR)?
        {"algo": "ppo", "seed": 0, "train_task": "L1-agc1-cucumber", "reward_mode": "dense_phys", "timesteps": 150_000, "eval_tasks": ["L1-agc1-cucumber"]},
        {"algo": "sac", "seed": 0, "train_task": "L1-agc1-cucumber", "reward_mode": "dense_phys", "timesteps": 60_000, "eval_tasks": ["L1-agc1-cucumber"]},
    ]

    t0 = time.perf_counter()
    print(f"Launching {len(jobs)} hourly-decision + 24h-forecast RL jobs across 6 workers...")
    with ProcessPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(_run_job, jobs))
    wall_s = round(time.perf_counter() - t0, 1)

    out_path = OUT_DIR / "GREENHOUSEBENCH_HOURLY_RL_VS_MPC_20261219.json"
    out_path.write_text(json.dumps({"wall_seconds": wall_s, "runs": results}, indent=2), encoding="utf-8")
    print(f"Done in {wall_s}s -> {out_path}")
    for r in results:
        t_main = r["train_task"]
        e = r["eval"][t_main]
        es = r["eval_shield"][t_main]
        print(
            f"  {r['algo'].upper():3s} [{r['reward_mode']:13s}] on {t_main:18s} | "
            f"Raw: {e['net_margin_eur_m2']:+6.2f} EUR ({e['yield_kg_m2']:5.2f} kg) | "
            f"Shield: {es['net_margin_eur_m2']:+6.2f} EUR ({es['yield_kg_m2']:5.2f} kg) | {r['train_seconds']}s"
        )


if __name__ == "__main__":
    main()
