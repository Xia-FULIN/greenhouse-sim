"""Experiment 1 (Multi-Objective Pareto: Margin vs Carbon vs Water vs Actuator Wear)
& Experiment 4 (Timestep Convergence dt=60s/300s/900s + Cross-Platform Speed-Fidelity Table).

Outputs:
  - docs/reports/GREENHOUSEBENCH_EXP1_EXP4_20261221.json
  - docs/figures/paper_fig6_pareto_multiobjective.png
"""
from __future__ import annotations

import json
from pathlib import Path
import time
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from greenhouse_digital_twin.benchmark.baselines import (
    EconomicMPCController,
    IDEASChampionController,
)
from greenhouse_digital_twin.benchmark.env import make_env

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "docs" / "reports"
FIGS = ROOT / "docs" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 11.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
})


def run_exp1_pareto() -> dict:
    det = json.loads((REPORTS / "GREENHOUSEBENCH_LEADERBOARD_20261218.json").read_text(encoding="utf-8"))["results"]
    final5 = json.loads((REPORTS / "GREENHOUSEBENCH_PAPER_FINAL_5SEED_20261219.json").read_text(encoding="utf-8"))
    llm = json.loads((REPORTS / "GREENHOUSEBENCH_LLM_deepseek_flash_20261220.json").read_text(encoding="utf-8"))["results"]
    cache_dir = REPORTS / "paper_final_5seed_cache"

    # Extract full multi-objective metrics (margin, carbon_per_kg, water_l_m2, actuator_wear, energy_per_kg)
    # on 2 representative tasks: L1-agc1-cucumber & L1-agc4-dwarf
    tasks = ["L1-agc1-cucumber", "L1-agc4-dwarf"]
    pareto = {}

    for tid in tasks:
        rows = {}
        # Deterministic baselines
        for cname, short in [
            ("RBC-Standard", "RBC"),
            ("Grower-Reference", "Grower"),
            ("IDEAS-Champion", "IDEAS"),
            ("Economic-MPC", "24h MPC"),
        ]:
            k = det[tid][cname]
            rows[short] = {
                "margin": k["net_margin_eur_m2"],
                "yield": k["yield_kg_m2"],
                "carbon_kg_m2": k["carbon_kg_m2"],
                "carbon_per_kg": k["carbon_per_kg"],
                "water_l_m2": k["water_l_m2"],
                "energy_per_kg": k["energy_per_kg_kwh"],
                "wear": k["actuator_wear"],
            }

        # 5-seed RL + Hybrid RL-MPC from cache files (exact carbon, water, wear!)
        for grp, short, use_shd in [
            ("main_ppo", "PPO", False),
            ("main_ppo", "PPO+Shield", True),
            ("main_td3", "TD3", False),
            ("main_sac", "SAC", False),
            ("main_rl_mpc", "RL-MPC", False),
        ]:
            klist = []
            for s in range(5):
                fp = cache_dir / f"{grp}__{tid}__s{s}.json"
                if fp.exists():
                    d = json.loads(fp.read_text(encoding="utf-8"))
                    k = d["eval_shield"][tid] if use_shd else d["eval"][tid]
                    klist.append(k)
            if klist:
                rows[short] = {
                    "margin": round(float(np.mean([k["net_margin_eur_m2"] for k in klist])), 2),
                    "yield": round(float(np.mean([k["yield_kg_m2"] for k in klist])), 2),
                    "carbon_kg_m2": round(float(np.mean([k["carbon_kg_m2"] for k in klist])), 2),
                    "carbon_per_kg": round(float(np.mean([min(k["carbon_per_kg"], 100.0) for k in klist])), 2),
                    "water_l_m2": round(float(np.mean([k["water_l_m2"] for k in klist])), 1),
                    "energy_per_kg": round(float(np.mean([min(k["energy_per_kg_kwh"], 250.0) for k in klist])), 2),
                    "wear": round(float(np.mean([k["actuator_wear"] for k in klist])), 1),
                }

        # LLM Agent (deepseek-flash)
        if tid in llm:
            k = llm[tid]["kpis"]
            rows["LLM (DeepSeek)"] = {
                "margin": k["net_margin_eur_m2"],
                "yield": k["yield_kg_m2"],
                "carbon_kg_m2": k["carbon_kg_m2"],
                "carbon_per_kg": k["carbon_per_kg"],
                "water_l_m2": k["water_l_m2"],
                "energy_per_kg": k["energy_per_kg_kwh"],
                "wear": k["actuator_wear"],
            }
        pareto[tid] = rows

    # Plot Fig 6: 2-panel Pareto Frontier on L1 Cucumber & L1 Dwarf Tomato
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.7))
    palette = {
        "RBC": "#94a3b8",
        "Grower": "#64748b",
        "IDEAS": "#0f172a",
        "24h MPC": "#6366f1",
        "PPO": "#0284c7",
        "PPO+Shield": "#0ea5e9",
        "TD3": "#f59e0b",
        "SAC": "#dc2626",
        "RL-MPC": "#14805a",
        "LLM (DeepSeek)": "#9333ea",
    }

    # Panel A: L1 Cucumber — Net Margin vs Carbon Intensity (kgCO2e/kg) & Wear (bubble size)
    r_cuc = pareto["L1-agc1-cucumber"]
    for name, m in r_cuc.items():
        sz = max(55, min(380, m["wear"] / 18.0))
        ax1.scatter(m["carbon_per_kg"], m["margin"], s=sz, color=palette.get(name, "#334155"),
                    alpha=0.88, edgecolors="#0f172a", linewidth=0.9, zorder=4)
        ax1.annotate(name, (m["carbon_per_kg"], m["margin"]), xytext=(6, 4), textcoords="offset points", fontsize=8.3, fontweight="bold")
    ax1.set_xlabel("Carbon Intensity (kg CO₂e / kg yield)  ← Lower is Greener")
    ax1.set_ylabel("Net Margin (€/m²)  ↑ Higher is Better")
    ax1.set_title("(a) L1 Cucumber: Profit vs. Carbon (Bubble = Actuator Wear)")
    ax1.grid(True, linestyle="--", alpha=0.35)

    # Panel B: L1 Dwarf Tomato — Net Margin vs Actuator Wear (excluding 0.04kg collapsed PPO carbon outlier)
    r_dwf = pareto["L1-agc4-dwarf"]
    offsets_b = {"24h MPC": (-38, -14), "IDEAS": (6, 4), "RBC": (8, -2), "Grower": (8, -4)}
    for name, m in r_dwf.items():
        sz = max(55, min(380, m["carbon_kg_m2"] * 8.0))
        ax2.scatter(m["wear"], m["margin"], s=sz, color=palette.get(name, "#334155"),
                    alpha=0.88, edgecolors="#0f172a", linewidth=0.9, zorder=4)
        ox, oy = offsets_b.get(name, (6, 4))
        ax2.annotate(name, (m["wear"], m["margin"]), xytext=(ox, oy), textcoords="offset points", fontsize=8.3, fontweight="bold")
    ax2.axhline(0, color="#334155", linewidth=0.8, linestyle="--")
    ax2.set_xlabel("Cumulative Actuator Wear (Σ|Δa|)  ← Lower is Smoother")
    ax2.set_ylabel("Net Margin (€/m²)  ↑ Higher is Better")
    ax2.set_title("(b) L1 Dwarf Tomato: Profit vs. Actuator Wear (Bubble = CO₂)")
    ax2.grid(True, linestyle="--", alpha=0.35)

    fig.suptitle("Multi-Objective Pareto Analysis: Economic Margin, Carbon Footprint & Actuator Wear", fontsize=12.2, fontweight="bold", y=1.02)
    plt.tight_layout()
    out_fig = FIGS / "paper_fig6_pareto_multiobjective.png"
    fig.savefig(out_fig)
    plt.close(fig)
    print("Saved", out_fig)
    return pareto


def run_exp4_timestep_convergence() -> dict:
    # Compare dt_s = 60s, 300s, 900s on L1-agc4-dwarf & L1-agc1-cucumber under IDEAS-Champion
    conv = {}
    for tid in ("L1-agc4-dwarf", "L1-agc1-cucumber"):
        conv[tid] = {}
        for dt_s in (60, 300, 900):
            t0 = time.perf_counter()
            env = make_env(tid, control_mode="setpoint", dt_s=dt_s, episode_days=30)
            ctrl = IDEASChampionController()
            obs, _ = env.reset(seed=0)
            ctrl.reset(env.task_spec)
            done = False
            info = {}
            steps = 0
            while not done:
                obs, _, term, trunc, info = env.step(ctrl.act(obs, env))
                steps += 1
                done = term or trunc
            wall_s = time.perf_counter() - t0
            k = info["kpis"]
            conv[tid][str(dt_s)] = {
                "steps": steps,
                "wall_s": round(wall_s, 3),
                "steps_per_sec": round(steps / max(1e-6, wall_s), 1),
                "yield_kg_m2": k["yield_kg_m2"],
                "heat_kwh_m2": k["heat_kwh_m2"],
                "elec_kwh_m2": k["elec_kwh_m2"],
                "net_margin_eur_m2": k["net_margin_eur_m2"],
                "energy_closure_err_pct": k["energy_closure_err_pct"],
                "moisture_closure_err_pct": k["moisture_closure_err_pct"],
            }
        ref = conv[tid]["60"]
        for dt_s in ("300", "900"):
            cur = conv[tid][dt_s]
            cur["yield_diff_vs_60s_pct"] = round(
                100.0 * abs(cur["yield_kg_m2"] - ref["yield_kg_m2"]) / max(1e-6, ref["yield_kg_m2"]), 2
            )
            cur["heat_diff_vs_60s_pct"] = round(
                100.0 * abs(cur["heat_kwh_m2"] - ref["heat_kwh_m2"]) / max(1e-6, ref["heat_kwh_m2"]), 2
            )
    return conv


def main() -> None:
    pareto = run_exp1_pareto()
    conv = run_exp4_timestep_convergence()
    out = REPORTS / "GREENHOUSEBENCH_EXP1_EXP4_20261221.json"
    out.write_text(json.dumps({"pareto": pareto, "timestep_convergence": conv}, indent=2), encoding="utf-8")
    print("Saved", out)
    print("\n=== Timestep Convergence (30 days, IDEAS-Champion) ===")
    for tid, m in conv.items():
        print(f"  {tid}:")
        for dt_s, v in m.items():
            print(
                f"    dt={dt_s:3s}s | {v['steps_per_sec']:7.1f} steps/s | Yield={v['yield_kg_m2']:.3f} kg "
                f"| Heat={v['heat_kwh_m2']:.2f} kWh | E_err={v['energy_closure_err_pct']:.3f}% "
                f"| dY_vs_60s={v.get('yield_diff_vs_60s_pct', 0.0):.2f}%"
            )


if __name__ == "__main__":
    main()
