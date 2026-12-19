"""Train & evaluate Hybrid RL-MPC (`PPO + Residual on 24h Economic-MPC`) and
Residual-IDEAS (`PPO + Residual on IDEAS-Champion`) across core GreenhouseBench tasks.

Because the base controller already keeps crops healthy from Episode 1, Residual RL
optimizes the 100% pure unshaped economic net margin (`reward_mode='sparse_margin'`)
at 1-hour decision intervals with 24-hour forecast observations.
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


def _run_residual_job(cfg: dict) -> dict:
    import torch
    from stable_baselines3 import PPO
    from stable_baselines3.common.vec_env import DummyVecEnv, VecNormalize
    from greenhouse_digital_twin.benchmark.baselines import make_residual_env

    torch.set_num_threads(1)
    base = cfg["base"]
    task_id = cfg["task_id"]
    eval_tasks = cfg["eval_tasks"]
    timesteps = cfg["timesteps"]
    seed = cfg["seed"]
    residual_scale = cfg.get("residual_scale", 0.25)

    def _make(tid: str):
        return make_residual_env(
            tid,
            base=base,
            residual_scale=residual_scale,
            use_safety_shield=True,
            decision_interval_steps=12,
            include_forecast=True,
            reward_mode="sparse_margin",
        )

    # Measure zero-residual baseline (pure base controller + shield)
    base_eval = {}
    for tid in eval_tasks:
        e0 = _make(tid)
        obs, _ = e0.reset(seed=100 + seed)
        done = False
        info = {}
        while not done:
            obs, _, term, trunc, info = e0.step(np.zeros(6, dtype=np.float32))
            done = term or trunc
        base_eval[tid] = dict(info["kpis"])

    raw_train = DummyVecEnv([lambda: _make(task_id)])
    vec_train = VecNormalize(raw_train, norm_obs=True, norm_reward=True, clip_obs=10.0)

    t0 = time.perf_counter()
    model = PPO(
        "MlpPolicy",
        vec_train,
        seed=seed,
        n_steps=2048,
        batch_size=256,
        learning_rate=2.5e-4,
        gamma=0.997,
        gae_lambda=0.95,
        ent_coef=0.005,
        policy_kwargs=dict(net_arch=[128, 128]),
        device="cpu",
        verbose=0,
    )
    model.learn(total_timesteps=timesteps)
    train_s = time.perf_counter() - t0
    obs_rms = vec_train.obs_rms

    rl_eval = {}
    for tid in eval_tasks:
        env = _make(tid)
        obs, _ = env.reset(seed=100 + seed)
        done = False
        info = {}
        while not done:
            n_obs = np.clip((obs - obs_rms.mean) / np.sqrt(obs_rms.var + 1e-8), -10.0, 10.0).astype(np.float32)
            act, _ = model.predict(n_obs, deterministic=True)
            obs, _, term, trunc, info = env.step(act)
            done = term or trunc
        rl_eval[tid] = dict(info["kpis"])

    return {
        "name": f"Hybrid-RL-{base.upper()}",
        "base": base,
        "train_task": task_id,
        "timesteps": timesteps,
        "train_seconds": round(train_s, 1),
        "base_eval": base_eval,
        "rl_eval": rl_eval,
    }


def main() -> None:
    dwarf_ood = [
        "L1-agc4-dwarf",
        "L2-beijing-winter-retrofit",
        "L2-shanghai-humid-retrofit",
        "L2-riyadh-hot-retrofit",
        "L3-dynamic-tariff-safety",
    ]
    jobs = [
        # 1. Hybrid RL-MPC on Dwarf Tomato (+ zero-shot OOD on Beijing/Shanghai/Riyadh/Tariff)
        {"base": "mpc", "task_id": "L1-agc4-dwarf", "eval_tasks": dwarf_ood, "timesteps": 100_000, "seed": 0, "residual_scale": 0.25},
        # 2. Residual-IDEAS on Dwarf Tomato (+ zero-shot OOD)
        {"base": "ideas", "task_id": "L1-agc4-dwarf", "eval_tasks": dwarf_ood, "timesteps": 100_000, "seed": 0, "residual_scale": 0.25},
        # 3. Hybrid RL-MPC on Cucumber (L1)
        {"base": "mpc", "task_id": "L1-agc1-cucumber", "eval_tasks": ["L1-agc1-cucumber"], "timesteps": 100_000, "seed": 0, "residual_scale": 0.30},
        # 4. Residual-IDEAS on Cucumber (L1)
        {"base": "ideas", "task_id": "L1-agc1-cucumber", "eval_tasks": ["L1-agc1-cucumber"], "timesteps": 100_000, "seed": 0, "residual_scale": 0.30},
        # 5. Hybrid RL-MPC directly adapted to Beijing Winter Retrofit
        {"base": "mpc", "task_id": "L2-beijing-winter-retrofit", "eval_tasks": ["L2-beijing-winter-retrofit"], "timesteps": 100_000, "seed": 0, "residual_scale": 0.30},
        # 6. Residual-IDEAS directly adapted to Dynamic Peak Tariff
        {"base": "ideas", "task_id": "L3-dynamic-tariff-safety", "eval_tasks": ["L3-dynamic-tariff-safety"], "timesteps": 100_000, "seed": 0, "residual_scale": 0.30},
    ]

    t0 = time.perf_counter()
    print(f"Launching {len(jobs)} Hybrid RL-MPC & Residual-IDEAS jobs across 6 workers...")
    with ProcessPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(_run_residual_job, jobs))
    wall_s = round(time.perf_counter() - t0, 1)

    out_path = OUT_DIR / "GREENHOUSEBENCH_RESIDUAL_RL_20261219.json"
    out_path.write_text(json.dumps({"wall_seconds": wall_s, "runs": results}, indent=2), encoding="utf-8")
    print(f"Done in {wall_s}s -> {out_path}")
    for r in results:
        tid = r["train_task"]
        b = r["base_eval"][tid]
        e = r["rl_eval"][tid]
        diff = e["net_margin_eur_m2"] - b["net_margin_eur_m2"]
        print(
            f"  {r['name']:16s} on {tid:27s} | Base: {b['net_margin_eur_m2']:+6.2f} EUR ({b['yield_kg_m2']:5.2f} kg) "
            f"-> RL: {e['net_margin_eur_m2']:+6.2f} EUR ({e['yield_kg_m2']:5.2f} kg) | Delta: {diff:+6.2f} EUR"
        )


if __name__ == "__main__":
    main()
