"""Resumable 5-seed unified final benchmark runner for GreenhouseBench paper.

Protocol (100% unified across all 12 tasks):
  - Control interval: 1 hour (`decision_interval_steps=12`, exact 5-min internal physics)
  - Observation: 20-D with 24-hour weather & electricity tariff preview (`include_forecast=True`)
  - Seeds: [0, 1, 2, 3, 4] (5 seeds -> Mean +/- Std and Interquartile Mean / IQM)
  - Controllers:
      * Deterministic: RBC-Standard, Grower-Reference, IDEAS-Champion, 24h Economic-MPC
      * Pure RL (+ white-box SafetyShield): PPO (120k), TD3 (60k), SAC (60k)
      * Hybrid RL-MPC (PPO residual on 24h MPC + SafetyShield, pure unshaped sparse_margin, 100k)
  - Ablations (5 seeds on L1-agc4-dwarf -> zero-shot OOD):
      * Direct Actuator Mode (`control_mode='actuator'`, PPO & SAC)
      * 5-min Frequency without forecast (`decision_interval_steps=1, include_forecast=False`, PPO)

Every single job writes an atomic checkpoint file under
`docs/reports/paper_final_5seed_cache/<job_key>.json` so interruptions lose ZERO progress.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
from pathlib import Path
import statistics
import time

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "docs" / "reports"
CACHE_DIR = REPORTS / "paper_final_5seed_cache"
REPORTS.mkdir(parents=True, exist_ok=True)
CACHE_DIR.mkdir(parents=True, exist_ok=True)

DWARF_EVALS = [
    "L1-agc4-dwarf",
    "L2-beijing-winter-base",
    "L2-beijing-winter-retrofit",
    "L2-shanghai-humid-base",
    "L2-shanghai-humid-retrofit",
    "L2-riyadh-hot-base",
    "L2-riyadh-hot-retrofit",
    "L3-dynamic-tariff-safety",
]
LETTUCE_EVALS = ["L1-agc3-lettuce", "L3-sensor-fault-robust"]
CUCUMBER_EVALS = ["L1-agc1-cucumber"]
CHERRY_EVALS = ["L1-agc2-cherry"]
ABLATION_EVALS = [
    "L1-agc4-dwarf",
    "L2-beijing-winter-retrofit",
    "L2-riyadh-hot-retrofit",
    "L3-dynamic-tariff-safety",
]


def _iqm(values: list[float]) -> float:
    arr = sorted(values)
    n = len(arr)
    if n < 4:
        return sum(arr) / max(1, n)
    lo = n // 4
    hi = n - lo
    return sum(arr[lo:hi]) / max(1, hi - lo)


def _run_job(cfg: dict) -> dict:
    cache_file = CACHE_DIR / f"{cfg['job_key']}.json"
    if cache_file.exists():
        return json.loads(cache_file.read_text(encoding="utf-8"))

    import os
    import sys
    import torch
    from stable_baselines3 import PPO, SAC, TD3
    from stable_baselines3.common.callbacks import BaseCallback
    from stable_baselines3.common.noise import NormalActionNoise
    from stable_baselines3.common.vec_env import DummyVecEnv, VecNormalize
    from greenhouse_digital_twin.benchmark.baselines import (
        apply_physical_safety_shield,
        make_residual_env,
    )
    from greenhouse_digital_twin.benchmark.env import make_env

    # Keep Windows UI completely responsive by lowering worker process priority
    if sys.platform == "win32":
        try:
            import ctypes
            ctypes.windll.kernel32.SetPriorityClass(
                ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000  # BELOW_NORMAL_PRIORITY_CLASS
            )
        except Exception:
            pass
    torch.set_num_threads(1)
    kind = cfg["kind"]  # "rl" | "rl_mpc"
    algo = cfg["algo"]
    seed = cfg["seed"]
    train_task = cfg["train_task"]
    eval_tasks = cfg["eval_tasks"]
    timesteps = cfg["timesteps"]
    control_mode = cfg.get("control_mode", "setpoint")
    decision_interval = cfg.get("decision_interval_steps", 12)
    include_forecast = cfg.get("include_forecast", True)
    reward_mode = cfg.get("reward_mode", "dense_phys")
    record_curve = bool(cfg.get("record_curve", False))

    def _build_env(tid: str):
        if kind == "rl_mpc":
            return make_residual_env(
                tid,
                base="mpc",
                residual_scale=cfg.get("residual_scale", 0.25),
                use_safety_shield=True,
                decision_interval_steps=decision_interval,
                include_forecast=include_forecast,
                reward_mode="sparse_margin",
            )
        return make_env(
            tid,
            control_mode=control_mode,
            decision_interval_steps=decision_interval,
            include_forecast=include_forecast,
            reward_mode=reward_mode,
        )

    raw_train = DummyVecEnv([lambda: _build_env(train_task)])
    vec_train = VecNormalize(raw_train, norm_obs=True, norm_reward=True, clip_obs=10.0)

    curve: list[dict] = []
    eval_every = max(10_000, timesteps // 5)

    class CurveCallback(BaseCallback):
        def __init__(self) -> None:
            super().__init__()
            self._next = eval_every

        def _on_step(self) -> bool:
            if record_curve and self.num_timesteps >= self._next:
                self._next += eval_every
                obs_rms = vec_train.obs_rms
                env = _build_env(train_task)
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
    net = [128, 128] if kind == "rl_mpc" else [256, 256]
    gamma = 0.997 if decision_interval >= 6 else 0.995

    if algo == "ppo":
        model = PPO(
            "MlpPolicy",
            vec_train,
            seed=seed,
            n_steps=2048,
            batch_size=256,
            learning_rate=2.5e-4 if kind == "rl_mpc" else 3e-4,
            gamma=gamma,
            gae_lambda=0.95,
            ent_coef=0.005 if kind == "rl_mpc" else 0.0,
            policy_kwargs=dict(net_arch=net),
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
            gamma=gamma,
            buffer_size=100_000,
            learning_starts=2000,
            train_freq=4,
            gradient_steps=2,
            action_noise=noise,
            policy_kwargs=dict(net_arch=net),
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
            gamma=gamma,
            buffer_size=100_000,
            learning_starts=2000,
            train_freq=4,
            gradient_steps=2,
            policy_kwargs=dict(net_arch=net),
            device="cpu",
            verbose=0,
        )

    model.learn(total_timesteps=timesteps, callback=CurveCallback() if record_curve else None)
    train_s = time.perf_counter() - t0
    obs_rms = vec_train.obs_rms

    def _eval(tid: str, use_shield: bool) -> dict:
        env = _build_env(tid)
        obs, _ = env.reset(seed=100 + seed)
        done = False
        info = {}
        while not done:
            n_obs = np.clip((obs - obs_rms.mean) / np.sqrt(obs_rms.var + 1e-8), -10.0, 10.0).astype(np.float32)
            act, _ = model.predict(n_obs, deterministic=True)
            if use_shield and kind == "rl":
                act, _ = apply_physical_safety_shield(act, env)
            obs, _, term, trunc, info = env.step(act)
            done = term or trunc
        return dict(info["kpis"])

    eval_raw = {tid: _eval(tid, False) for tid in eval_tasks}
    eval_shield = {tid: _eval(tid, True) for tid in eval_tasks} if kind == "rl" else {}

    out = {
        "job_key": cfg["job_key"],
        "group": cfg["group"],
        "kind": kind,
        "algo": algo,
        "seed": seed,
        "train_task": train_task,
        "control_mode": control_mode,
        "decision_interval_steps": decision_interval,
        "include_forecast": include_forecast,
        "reward_mode": reward_mode,
        "timesteps": timesteps,
        "train_seconds": round(train_s, 1),
        "curve": curve,
        "eval": eval_raw,
        "eval_shield": eval_shield,
    }
    tmp = cache_file.with_suffix(".tmp")
    tmp.write_text(json.dumps(out, indent=2), encoding="utf-8")
    tmp.replace(cache_file)
    return out


def build_jobs(seeds: list[int]) -> list[dict]:
    jobs: list[dict] = []
    l1_specs = [
        ("L1-agc1-cucumber", CUCUMBER_EVALS),
        ("L1-agc2-cherry", CHERRY_EVALS),
        ("L1-agc3-lettuce", LETTUCE_EVALS),
        ("L1-agc4-dwarf", DWARF_EVALS),
    ]

    # 1. Main 12-task PPO (120k), TD3 (60k), SAC (60k) — 1h decision + 24h forecast
    for algo, steps in (("ppo", 120_000), ("td3", 60_000), ("sac", 60_000)):
        for train_task, evals in l1_specs:
            for s in seeds:
                jobs.append({
                    "job_key": f"main_{algo}__{train_task}__s{s}",
                    "group": f"main_{algo}",
                    "kind": "rl",
                    "algo": algo,
                    "seed": s,
                    "train_task": train_task,
                    "eval_tasks": evals,
                    "timesteps": steps,
                    "control_mode": "setpoint",
                    "decision_interval_steps": 12,
                    "include_forecast": True,
                    "reward_mode": "dense_phys",
                    "record_curve": train_task in ("L1-agc1-cucumber", "L1-agc4-dwarf"),
                })

    # 2. Main 12-task Hybrid RL-MPC (PPO residual on 24h MPC + shield, 100k)
    for train_task, evals in l1_specs:
        for s in seeds:
            jobs.append({
                "job_key": f"main_rl_mpc__{train_task}__s{s}",
                "group": "main_rl_mpc",
                "kind": "rl_mpc",
                "algo": "ppo",
                "seed": s,
                "train_task": train_task,
                "eval_tasks": evals,
                "timesteps": 100_000,
                "control_mode": "setpoint",
                "decision_interval_steps": 12,
                "include_forecast": True,
                "reward_mode": "sparse_margin",
                "residual_scale": 0.30 if train_task == "L1-agc1-cucumber" else 0.25,
                "record_curve": train_task in ("L1-agc1-cucumber", "L1-agc4-dwarf"),
            })

    # 2b. Hybrid RL-MPC adapted to Beijing Winter Retrofit (5 seeds)
    for s in seeds:
        jobs.append({
            "job_key": f"adapt_rl_mpc__L2-beijing-winter-retrofit__s{s}",
            "group": "adapt_rl_mpc",
            "kind": "rl_mpc",
            "algo": "ppo",
            "seed": s,
            "train_task": "L2-beijing-winter-retrofit",
            "eval_tasks": ["L2-beijing-winter-retrofit"],
            "timesteps": 100_000,
            "control_mode": "setpoint",
            "decision_interval_steps": 12,
            "include_forecast": True,
            "reward_mode": "sparse_margin",
            "residual_scale": 0.30,
            "record_curve": False,
        })

    # 3. Ablation: Direct Actuator Mode (PPO 120k + SAC 60k, 5 seeds)
    for algo, steps in (("ppo", 120_000), ("sac", 60_000)):
        for s in seeds:
            jobs.append({
                "job_key": f"ablation_actuator_{algo}__L1-agc4-dwarf__s{s}",
                "group": f"ablation_actuator_{algo}",
                "kind": "rl",
                "algo": algo,
                "seed": s,
                "train_task": "L1-agc4-dwarf",
                "eval_tasks": ABLATION_EVALS,
                "timesteps": steps,
                "control_mode": "actuator",
                "decision_interval_steps": 12,
                "include_forecast": True,
                "reward_mode": "dense_phys",
                "record_curve": False,
            })

    # 4. Ablation: 5-min Frequency without forecast (PPO 120k, 5 seeds)
    for s in seeds:
        jobs.append({
            "job_key": f"ablation_5min_ppo__L1-agc4-dwarf__s{s}",
            "group": "ablation_5min_ppo",
            "kind": "rl",
            "algo": "ppo",
            "seed": s,
            "train_task": "L1-agc4-dwarf",
            "eval_tasks": ABLATION_EVALS,
            "timesteps": 120_000,
            "control_mode": "setpoint",
            "decision_interval_steps": 1,
            "include_forecast": False,
            "reward_mode": "dense_phys",
            "record_curve": False,
        })

    return jobs


def aggregate_results(completed: list[dict]) -> dict:
    # Organize: group -> task_id -> list of KPI dicts (and shielded)
    grouped: dict[str, dict[str, list[dict]]] = {}
    curves: dict[str, dict[str, list[list[dict]]]] = {}

    for r in completed:
        g = r["group"]
        if r.get("curve"):
            curves.setdefault(g, {}).setdefault(r["train_task"], []).append(r["curve"])
        for tid, k in r["eval"].items():
            grouped.setdefault(g, {}).setdefault(tid, []).append(k)
        for tid, k in r.get("eval_shield", {}).items():
            grouped.setdefault(f"{g}_shield", {}).setdefault(tid, []).append(k)

    summary: dict[str, dict[str, dict]] = {}
    for g, tmap in grouped.items():
        summary[g] = {}
        for tid, klist in tmap.items():
            margins = [k["net_margin_eur_m2"] for k in klist]
            yields = [k["yield_kg_m2"] for k in klist]
            stresses = [k["heat_stress_h"] + k["cold_stress_h"] + k["cond_risk_h"] for k in klist]
            wears = [k["actuator_wear"] for k in klist]
            summary[g][tid] = {
                "n_seeds": len(klist),
                "margin_mean": round(statistics.mean(margins), 3),
                "margin_std": round(statistics.stdev(margins), 3) if len(margins) > 1 else 0.0,
                "margin_iqm": round(_iqm(margins), 3),
                "yield_mean": round(statistics.mean(yields), 3),
                "yield_std": round(statistics.stdev(yields), 3) if len(yields) > 1 else 0.0,
                "stress_h_mean": round(statistics.mean(stresses), 1),
                "wear_mean": round(statistics.mean(wears), 1),
            }
    return {"summary": summary, "curves": curves}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    jobs = build_jobs(args.seeds)
    cached = sum(1 for j in jobs if (CACHE_DIR / f"{j['job_key']}.json").exists())
    print(f"Total jobs: {len(jobs)} | Already cached: {cached} | Remaining: {len(jobs) - cached}", flush=True)
    if args.dry_run:
        return

    t0 = time.perf_counter()
    completed: list[dict] = []
    done_cnt = 0
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(_run_job, j): j for j in jobs}
        for fut in as_completed(futs):
            res = fut.result()
            completed.append(res)
            done_cnt += 1
            el = time.perf_counter() - t0
            rem_jobs = len(jobs) - done_cnt
            eta_min = (el / max(1, done_cnt)) * rem_jobs / 60.0
            t_main = res["train_task"]
            m = res["eval"][t_main]["net_margin_eur_m2"]
            y = res["eval"][t_main]["yield_kg_m2"]
            print(
                f"[{done_cnt:3d}/{len(jobs)}] {res['job_key']:48s} | {m:+6.2f} EUR ({y:5.2f} kg) "
                f"| {res['train_seconds']:5.1f}s | elapsed {el/60:5.1f}m | ETA {eta_min:5.1f}m",
                flush=True,
            )

    agg = aggregate_results(completed)
    # Include latest deterministic + 24h MPC leaderboard if present
    det_path = REPORTS / "GREENHOUSEBENCH_LEADERBOARD_20261218.json"
    det_data = json.loads(det_path.read_text(encoding="utf-8")) if det_path.exists() else {}

    out_path = REPORTS / "GREENHOUSEBENCH_PAPER_FINAL_5SEED_20261219.json"
    payload = {
        "protocol": "Unified 5-seed GreenhouseBench Paper Final (1h decision + 24h forecast + SafetyShield + Hybrid RL-MPC + Ablations)",
        "seeds": args.seeds,
        "total_jobs": len(jobs),
        "total_wall_seconds": round(time.perf_counter() - t0, 1),
        "deterministic": det_data.get("results", det_data),
        "summary": agg["summary"],
        "curves": agg["curves"],
    }
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"\nALL {len(jobs)} JOBS COMPLETE -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
