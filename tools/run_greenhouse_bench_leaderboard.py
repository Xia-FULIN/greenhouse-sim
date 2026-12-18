"""Phase 2: Run the official 12-Task GreenhouseBench Leaderboard across all 4 built-in baselines.

Outputs:
  - docs/reports/GREENHOUSEBENCH_LEADERBOARD_20261218.md
  - docs/reports/GREENHOUSEBENCH_LEADERBOARD_20261218.json
"""
from __future__ import annotations

import json
import time
from pathlib import Path

from greenhouse_digital_twin.benchmark.baselines import ALL_BASELINES
from greenhouse_digital_twin.benchmark.env import make_env
from greenhouse_digital_twin.benchmark.tasks import TASKS

ROOT = Path(__file__).resolve().parents[1]


def evaluate_controller(task_id: str, ctrl_cls, seed: int = 42) -> dict:
    env = make_env(task_id, control_mode="setpoint")
    ctrl = ctrl_cls()
    ctrl.reset(env.task_spec)
    obs, _ = env.reset(seed=seed)
    t0 = time.perf_counter()
    tot_reward = 0.0
    done = False
    info = {}
    while not done:
        act = ctrl.act(obs, env)
        obs, r, term, trunc, info = env.step(act)
        tot_reward += r
        done = term or trunc
    wall_ms = (time.perf_counter() - t0) * 1000.0
    k = info["kpis"]
    k["total_reward"] = round(tot_reward, 3)
    k["wall_ms"] = round(wall_ms, 1)
    return k


def main() -> None:
    results: dict[str, dict[str, dict]] = {}
    md_lines = [
        "# GreenhouseBench v1.0 Official 12-Task Leaderboard (Deterministic & MPC Baselines)",
        "",
        "Evaluation protocol: `control_mode='setpoint'`, `dt_s=300s`, real WUR AGC 1–4 & Open-Meteo ERA5 weather packs.",
        "",
        "## Summary Table (Net Margin EUR/m² | Yield kg/m² | Energy kWh/kg | Carbon kgCO₂e/kg | Stress h)",
        "",
        "| Task ID | Tier | RBC-Standard | Grower-Reference | IDEAS-Champion | Economic-MPC | Best Controller |",
        "|---|---|---:|---:|---:|---:|---|",
    ]

    tier_wins = {c.name: 0 for c in ALL_BASELINES}
    for task_id, spec in TASKS.items():
        results[task_id] = {}
        row_cells = []
        best_name = ""
        best_margin = -1e18
        for ctrl_cls in ALL_BASELINES:
            k = evaluate_controller(task_id, ctrl_cls, seed=42)
            results[task_id][ctrl_cls.name] = k
            if k["net_margin_eur_m2"] > best_margin:
                best_margin = k["net_margin_eur_m2"]
                best_name = ctrl_cls.name
            row_cells.append(
                f"{k['net_margin_eur_m2']:+.2f}€ ({k['yield_kg_m2']:.2f}kg, {k['heat_stress_h']+k['cold_stress_h']:.0f}h)"
            )
        tier_wins[best_name] += 1
        md_lines.append(
            f"| `{task_id}` | {spec.tier} | {' | '.join(row_cells)} | **{best_name}** |"
        )
        print(
            f"{task_id:28s} | "
            + " | ".join(f"{c.name[:5]}={results[task_id][c.name]['net_margin_eur_m2']:+6.2f}€" for c in ALL_BASELINES)
            + f" | BEST={best_name}"
        )

    md_lines.extend([
        "",
        "## OOD Hardware Retrofit Impact (IDEAS-Champion Baseline)",
        "",
        "| Region | Base Margin (€/m²) | Retrofit Margin (€/m²) | ΔMargin | Base Heat+Elec (kWh/m²) | Retrofit Heat+Elec | Base Stress (h) | Retrofit Stress (h) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for region, base_id, ret_id in [
        ("Beijing Winter", "L2-beijing-winter-base", "L2-beijing-winter-retrofit"),
        ("Shanghai Humid", "L2-shanghai-humid-base", "L2-shanghai-humid-retrofit"),
        ("Riyadh Hot", "L2-riyadh-hot-base", "L2-riyadh-hot-retrofit"),
    ]:
        b = results[base_id]["IDEAS-Champion"]
        r = results[ret_id]["IDEAS-Champion"]
        be = b["heat_kwh_m2"] + b["elec_kwh_m2"]
        re = r["heat_kwh_m2"] + r["elec_kwh_m2"]
        bs = b["heat_stress_h"] + b["cold_stress_h"] + b["cond_risk_h"]
        rs = r["heat_stress_h"] + r["cold_stress_h"] + r["cond_risk_h"]
        md_lines.append(
            f"| {region} | {b['net_margin_eur_m2']:+.2f} | {r['net_margin_eur_m2']:+.2f} | **{r['net_margin_eur_m2']-b['net_margin_eur_m2']:+.2f}** | "
            f"{be:.1f} | {re:.1f} | {bs:.1f} | {rs:.1f} |"
        )

    md_lines.extend([
        "",
        "## Win Count Across 12 Standard Tasks",
        "",
        *[f"- **{k}**: {v} / {len(TASKS)} tasks" for k, v in tier_wins.items()],
    ])

    out_md = ROOT / "docs" / "reports" / "GREENHOUSEBENCH_LEADERBOARD_20261218.md"
    out_json = ROOT / "docs" / "reports" / "GREENHOUSEBENCH_LEADERBOARD_20261218.json"
    out_md.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    out_json.write_text(json.dumps({"wins": tier_wins, "results": results}, indent=2), encoding="utf-8")
    print(f"\nWrote {out_md} and {out_json}")


if __name__ == "__main__":
    main()
