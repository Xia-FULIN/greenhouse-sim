"""Generate final 5-seed publication figures (300 DPI) and LaTeX tables from
`docs/reports/GREENHOUSEBENCH_PAPER_FINAL_5SEED_20261219.json`.

Outputs:
  - docs/figures/paper_fig2_leaderboard_5seed.png
  - docs/figures/paper_fig4_ablation_5seed.png
  - docs/figures/paper_fig5_learning_curves_5seed.png
  - docs/reports/GREENHOUSEBENCH_PAPER_FINAL_TABLES_20261219.tex
  - docs/reports/GREENHOUSEBENCH_PAPER_FINAL_REPORT_20261219.md
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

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

TASKS_12 = [
    ("L1-agc1-cucumber", "L1 Cucumber"),
    ("L1-agc2-cherry", "L1 Cherry Tom."),
    ("L1-agc3-lettuce", "L1 Lettuce"),
    ("L1-agc4-dwarf", "L1 Dwarf Tom."),
    ("L2-beijing-winter-base", "L2 Beijing Base"),
    ("L2-beijing-winter-retrofit", "L2 Beijing Retro."),
    ("L2-shanghai-humid-base", "L2 Shanghai Base"),
    ("L2-shanghai-humid-retrofit", "L2 Shanghai Retro."),
    ("L2-riyadh-hot-base", "L2 Riyadh Base"),
    ("L2-riyadh-hot-retrofit", "L2 Riyadh Retro."),
    ("L3-dynamic-tariff-safety", "L3 Dyn. Tariff"),
    ("L3-sensor-fault-robust", "L3 Sensor Fault"),
]


def make_fig2_5seed(data: dict) -> None:
    det = data["deterministic"]
    s = data["summary"]
    cols = ["RBC", "Grower", "IDEAS", "24h MPC", "PPO", "PPO+Shd", "TD3", "SAC", "RL-MPC"]
    mat = np.zeros((len(TASKS_12), len(cols)))
    for i, (tid, _) in enumerate(TASKS_12):
        d = det[tid]
        rl_mpc_val = (
            s["adapt_rl_mpc"][tid]["margin_mean"]
            if tid == "L2-beijing-winter-retrofit" and "adapt_rl_mpc" in s and tid in s["adapt_rl_mpc"]
            else s["main_rl_mpc"][tid]["margin_mean"]
        )
        mat[i] = [
            d["RBC-Standard"]["net_margin_eur_m2"],
            d["Grower-Reference"]["net_margin_eur_m2"],
            d["IDEAS-Champion"]["net_margin_eur_m2"],
            d["Economic-MPC"]["net_margin_eur_m2"],
            s["main_ppo"][tid]["margin_mean"],
            s["main_ppo_shield"][tid]["margin_mean"],
            s["main_td3"][tid]["margin_mean"],
            s["main_sac"][tid]["margin_mean"],
            rl_mpc_val,
        ]

    norm = np.zeros_like(mat)
    for i in range(len(TASKS_12)):
        lo, hi = mat[i].min(), mat[i].max()
        norm[i] = (mat[i] - lo) / max(1e-6, hi - lo)

    fig, ax = plt.subplots(figsize=(12.2, 6.4))
    im = ax.imshow(norm, cmap="RdYlGn", aspect="auto", vmin=0.0, vmax=1.0)
    ax.set_xticks(np.arange(len(cols)))
    ax.set_xticklabels(cols, fontsize=9.2, fontweight="bold")
    ax.set_yticks(np.arange(len(TASKS_12)))
    ax.set_yticklabels([lbl for _, lbl in TASKS_12], fontsize=9.5)

    for i in range(len(TASKS_12)):
        best_j = int(np.argmax(mat[i]))
        for j in range(len(cols)):
            v = mat[i, j]
            color = "#052e16" if j == best_j else ("#0f172a" if 0.25 < norm[i, j] < 0.82 else "#ffffff")
            ax.text(j, i, f"{v:+.2f}", ha="center", va="center", fontsize=8.5, fontweight="bold" if j == best_j else "normal", color=color)

    ax.axhline(3.5, color="#0f172a", linewidth=1.6)
    ax.axhline(9.5, color="#0f172a", linewidth=1.6)
    ax.set_title("GreenhouseBench 12-Task Final Leaderboard (5-Seed Mean Net Margin €/m², Bold = Best)", pad=12)
    cbar = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.02)
    cbar.set_label("Row-Normalized Rank (0 = Worst, 1 = Best)", fontsize=9)
    plt.tight_layout()
    out = FIGS / "paper_fig2_leaderboard_5seed.png"
    fig.savefig(out)
    plt.close(fig)
    print("Saved", out)


def make_fig5_learning_curves(data: dict) -> None:
    curves = data["curves"]
    det = data["deterministic"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.5))
    panels = [
        (ax1, "L1-agc1-cucumber", "(a) L1 Cucumber (High-Margin Fast Fruiting)"),
        (ax2, "L1-agc4-dwarf", "(b) L1 Dwarf Tomato (Thin-Margin Long Vegetative Delay)"),
    ]
    series_cfg = [
        ("main_ppo", "PPO (1h + 24h Forecast)", "#0284c7"),
        ("main_td3", "TD3 (1h + 24h Forecast)", "#f59e0b"),
        ("main_sac", "SAC (1h + 24h Forecast)", "#dc2626"),
        ("main_rl_mpc", "Hybrid RL-MPC (Residual + Shield)", "#14805a"),
    ]
    for ax, tid, title in panels:
        for grp, label, col in series_cfg:
            runs = curves.get(grp, {}).get(tid, [])
            if not runs:
                continue
            steps = np.array([pt["step"] / 1000.0 for pt in runs[0]])
            vals = np.array([[pt["margin"] for pt in r[: len(steps)]] for r in runs if len(r) >= len(steps)])
            if vals.size == 0:
                continue
            mean = vals.mean(axis=0)
            std = vals.std(axis=0)
            ax.plot(steps, mean, marker="o", linewidth=2.0, label=label, color=col)
            ax.fill_between(steps, mean - std, mean + std, color=col, alpha=0.16)
        ax.axhline(det[tid]["IDEAS-Champion"]["net_margin_eur_m2"], color="#0f172a", linestyle="--", linewidth=1.3, label="IDEAS Champion")
        ax.axhline(det[tid]["Economic-MPC"]["net_margin_eur_m2"], color="#64748b", linestyle=":", linewidth=1.3, label="24h Economic-MPC")
        ax.set_xlabel("Environment Steps (×1,000 Hourly Decisions)")
        ax.set_ylabel("Net Margin (€/m²)")
        ax.set_title(title)
        ax.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(frameon=False, fontsize=8.2, loc="lower right")
    fig.suptitle("5-Seed Learning Curves (Mean ± 1 Std): Pure RL vs. Hybrid RL-MPC", fontsize=12.5, fontweight="bold", y=1.02)
    plt.tight_layout()
    out = FIGS / "paper_fig5_learning_curves_5seed.png"
    fig.savefig(out)
    plt.close(fig)
    print("Saved", out)


def make_fig4_ablation_5seed(data: dict) -> None:
    s = data["summary"]
    tasks = [
        ("L1-agc4-dwarf", "L1 Dwarf"),
        ("L2-beijing-winter-retrofit", "L2 Beijing\nRetrofit"),
        ("L2-riyadh-hot-retrofit", "L2 Riyadh\nRetrofit"),
        ("L3-dynamic-tariff-safety", "L3 Dyn.\nTariff"),
    ]
    x = np.arange(len(tasks))
    w = 0.20
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.6))
    groups = [
        ("ablation_5min_ppo", "5-min PPO (No Forecast)", "#94a3b8"),
        ("main_ppo", "1h PPO + 24h Forecast", "#0284c7"),
        ("ablation_actuator_ppo", "1h Direct Actuator PPO", "#f59e0b"),
        ("main_rl_mpc", "Hybrid RL-MPC (+Shield)", "#14805a"),
    ]
    for idx, (g, lbl, col) in enumerate(groups):
        if g not in s:
            continue
        m_means = [s[g][tid]["margin_mean"] for tid, _ in tasks]
        m_stds = [s[g][tid]["margin_std"] for tid, _ in tasks]
        st_means = [s[g][tid]["stress_h_mean"] for tid, _ in tasks]
        offset = (idx - 1.5) * w
        ax1.bar(x + offset, m_means, w, yerr=m_stds, capsize=2.5, label=lbl, color=col, edgecolor="#0f172a", linewidth=0.6)
        ax2.bar(x + offset, st_means, w, label=lbl, color=col, edgecolor="#0f172a", linewidth=0.6)

    ax1.axhline(0, color="#334155", linewidth=0.8)
    ax1.set_xticks(x)
    ax1.set_xticklabels([t[1] for t in tasks], fontsize=9)
    ax1.set_ylabel("5-Seed Net Margin (€/m²)")
    ax1.set_title("(a) Design Ablation: Net Margin (Mean ± Std)")
    ax1.legend(frameon=False, fontsize=8.0)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)

    ax2.set_xticks(x)
    ax2.set_xticklabels([t[1] for t in tasks], fontsize=9)
    ax2.set_ylabel("5-Seed Mean Crop Stress Hours (h)")
    ax2.set_title("(b) Design Ablation: Extreme Climate Stress")
    ax2.grid(axis="y", linestyle="--", alpha=0.35)

    fig.suptitle("5-Seed Control Architecture Ablation: Frequency, Forecast, Action Mode & Hybrid RL-MPC", fontsize=12, fontweight="bold", y=1.02)
    plt.tight_layout()
    out = FIGS / "paper_fig4_ablation_5seed.png"
    fig.savefig(out)
    plt.close(fig)
    print("Saved", out)


def write_latex_and_md(data: dict) -> None:
    det = data["deterministic"]
    s = data["summary"]
    md = [
        "# GreenhouseBench v1.0 — Final 5-Seed Unified Paper Results",
        "",
        "Unified protocol: `decision_interval_steps=12` (1h decision, 5-min internal physics), `include_forecast=True` (24h preview), 5 random seeds (`0..4`).",
        "",
        "## Table 1: Full 12-Task Leaderboard (Mean ± Std Net Margin €/m²)",
        "",
        "| Task | RBC | Grower | IDEAS | 24h MPC | PPO | PPO+Shield | SAC | RL-MPC |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    tex = [
        "% Auto-generated LaTeX Table 1 (5-Seed Unified GreenhouseBench Leaderboard)",
        "\\begin{table*}[t]",
        "\\centering",
        "\\caption{GreenhouseBench 12-task leaderboard: net economic margin (€/m$^2$, 5-seed mean $\\pm$ std for RL methods).}",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{lcccccccc}",
        "\\toprule",
        "Task & RBC & Grower & IDEAS & 24h MPC & PPO & PPO+Shield & SAC & Hybrid RL-MPC \\\\",
        "\\midrule",
    ]

    for tid, lbl in TASKS_12:
        d = det[tid]
        rm_g = "adapt_rl_mpc" if (tid == "L2-beijing-winter-retrofit" and "adapt_rl_mpc" in s and tid in s["adapt_rl_mpc"]) else "main_rl_mpc"
        p = s["main_ppo"][tid]
        ps = s["main_ppo_shield"][tid]
        sc = s["main_sac"][tid]
        rm = s[rm_g][tid]
        md.append(
            f"| {lbl} | {d['RBC-Standard']['net_margin_eur_m2']:+.2f} | {d['Grower-Reference']['net_margin_eur_m2']:+.2f} | "
            f"{d['IDEAS-Champion']['net_margin_eur_m2']:+.2f} | {d['Economic-MPC']['net_margin_eur_m2']:+.2f} | "
            f"{p['margin_mean']:+.2f}±{p['margin_std']:.2f} | {ps['margin_mean']:+.2f}±{ps['margin_std']:.2f} | "
            f"{sc['margin_mean']:+.2f}±{sc['margin_std']:.2f} | {rm['margin_mean']:+.2f}±{rm['margin_std']:.2f} |"
        )
        tex.append(
            f"{lbl} & {d['RBC-Standard']['net_margin_eur_m2']:+.2f} & {d['Grower-Reference']['net_margin_eur_m2']:+.2f} & "
            f"{d['IDEAS-Champion']['net_margin_eur_m2']:+.2f} & {d['Economic-MPC']['net_margin_eur_m2']:+.2f} & "
            f"${p['margin_mean']:+.2f}\\pm{p['margin_std']:.2f}$ & ${ps['margin_mean']:+.2f}\\pm{ps['margin_std']:.2f}$ & "
            f"${sc['margin_mean']:+.2f}\\pm{sc['margin_std']:.2f}$ & ${rm['margin_mean']:+.2f}\\pm{rm['margin_std']:.2f}$ \\\\"
        )

    tex += [
        "\\bottomrule",
        "\\end{tabular}}",
        "\\label{tab:greenhousebench_5seed}",
        "\\end{table*}",
    ]
    md_out = REPORTS / "GREENHOUSEBENCH_PAPER_FINAL_REPORT_20261219.md"
    tex_out = REPORTS / "GREENHOUSEBENCH_PAPER_FINAL_TABLES_20261219.tex"
    md_out.write_text("\n".join(md) + "\n", encoding="utf-8")
    tex_out.write_text("\n".join(tex) + "\n", encoding="utf-8")
    print("Saved", md_out, "and", tex_out)


def main() -> None:
    src = REPORTS / "GREENHOUSEBENCH_PAPER_FINAL_5SEED_20261219.json"
    data = json.loads(src.read_text(encoding="utf-8"))
    make_fig2_5seed(data)
    make_fig5_learning_curves(data)
    make_fig4_ablation_5seed(data)
    write_latex_and_md(data)


if __name__ == "__main__":
    main()
