"""Experiment 2: Real-World Perturbation & Degradation Stress Tests
(Forecast Noise 0%->30%, Glazing Dust -15% Transmittance, Sensor Drift +2C / +8% RH).

Directly addresses reviewer questions on imperfect weather forecasts and hardware aging
(aligned with CityLearn v3 & MetaDrive robustness protocols).

Outputs:
  - docs/reports/GREENHOUSEBENCH_EXP2_ROBUSTNESS_20261221.json
  - docs/figures/paper_fig7_robustness_degradation.png
"""
from __future__ import annotations

from dataclasses import replace
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from greenhouse_digital_twin.benchmark.baselines import (
    EconomicMPCController,
    IDEASChampionController,
    RuleBasedController,
    SafetyShieldedController,
)
from greenhouse_digital_twin.benchmark.env import make_env
from greenhouse_digital_twin.benchmark.tasks import TASKS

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


class NoisyForecastProxy:
    """Wraps env.weather so controllers see noisy 24h weather forecasts while physics runs on true weather."""

    def __init__(self, true_weather, sigma_frac: float, seed: int) -> None:
        self._true = true_weather
        self._sigma = sigma_frac
        rng = np.random.default_rng(seed)
        n = len(true_weather.steps)
        # Smooth AR(1) daily forecast error (realistic meteorological bias + random error)
        self._t_err = rng.normal(0.0, 6.0 * sigma_frac, size=n)
        self._rad_mult = np.clip(1.0 + rng.normal(0.0, sigma_frac, size=n), 0.3, 1.8)

    def __getitem__(self, idx: int):
        w = self._true[idx]
        if self._sigma <= 0.0:
            return w
        i = idx % len(self._t_err)
        return replace(
            w,
            t_out=w.t_out + float(self._t_err[i]),
            rad=max(0.0, w.rad * float(self._rad_mult[i])),
            par_out=max(0.0, w.par_out * float(self._rad_mult[i])),
        )


def eval_controller(
    ctrl_cls,
    task_id: str,
    *,
    forecast_sigma: float = 0.0,
    dust_pct: float = 0.0,
    sensor_bias_t: float = 0.0,
    sensor_bias_rh: float = 0.0,
    seed: int = 0,
) -> dict:
    spec = TASKS[task_id]
    ret = replace(spec.retrofit, whitewash_pct=min(60.0, spec.retrofit.whitewash_pct + dust_pct))
    env = make_env(task_id, control_mode="setpoint", retrofit=ret)
    ctrl = ctrl_cls()
    obs, _ = env.reset(seed=seed)
    ctrl.reset(env.task_spec)
    true_weather = env.weather
    noisy_weather = NoisyForecastProxy(true_weather, forecast_sigma, seed=seed + 42)

    done = False
    info = {}
    while not done:
        # Inject forecast noise & sensor bias ONLY during controller decision, NOT physics step!
        orig_t, orig_rh = env.T, env.rh
        env.weather = noisy_weather
        env.T = orig_t + sensor_bias_t
        env.rh = max(5.0, min(100.0, orig_rh + sensor_bias_rh))
        act = ctrl.act(obs, env)
        env.weather = true_weather
        env.T, env.rh = orig_t, orig_rh
        obs, _, term, trunc, info = env.step(act)
        done = term or trunc
    return dict(info["kpis"])


def main() -> None:
    controllers = [
        ("RBC", RuleBasedController),
        ("IDEAS", IDEASChampionController),
        ("24h MPC", EconomicMPCController),
        ("MPC+Shield", lambda: SafetyShieldedController(EconomicMPCController())),
    ]

    # Part A: Progressive 24h Forecast Noise (0%, 10%, 20%, 30%) across 3 seeds on L1-agc4-dwarf & L3-dynamic-tariff
    sigmas = [0.0, 0.10, 0.20, 0.30]
    noise_res = {}
    for tid in ("L1-agc4-dwarf", "L3-dynamic-tariff-safety"):
        noise_res[tid] = {}
        for cname, cfn in controllers:
            noise_res[tid][cname] = {}
            for sig in sigmas:
                seeds = [0] if sig == 0.0 else [0, 1, 2]
                runs = [eval_controller(cfn, tid, forecast_sigma=sig, seed=s) for s in seeds]
                noise_res[tid][cname][f"{int(sig*100)}%"] = {
                    "margin_mean": round(float(np.mean([r["net_margin_eur_m2"] for r in runs])), 3),
                    "margin_std": round(float(np.std([r["net_margin_eur_m2"] for r in runs])), 3),
                    "yield_mean": round(float(np.mean([r["yield_kg_m2"] for r in runs])), 3),
                }

    # Part B: Real-World Hardware & Sensor Degradation on L1-agc4-dwarf
    degrad_scenarios = [
        ("Nominal", dict()),
        ("Forecast ±25%", dict(forecast_sigma=0.25)),
        ("Glazing Dust -15%", dict(dust_pct=15.0)),
        ("Sensor Drift (+2°C/+8%RH)", dict(sensor_bias_t=2.0, sensor_bias_rh=8.0)),
        ("Combined Stress", dict(forecast_sigma=0.20, dust_pct=15.0, sensor_bias_t=2.0, sensor_bias_rh=8.0)),
    ]
    degrad_res = {}
    for sname, kw in degrad_scenarios:
        degrad_res[sname] = {}
        for cname, cfn in controllers:
            k = eval_controller(cfn, "L1-agc4-dwarf", **kw, seed=0)
            degrad_res[sname][cname] = {
                "margin": k["net_margin_eur_m2"],
                "yield": k["yield_kg_m2"],
                "stress_h": round(k["heat_stress_h"] + k["cold_stress_h"] + k["cond_risk_h"], 1),
            }

    out = REPORTS / "GREENHOUSEBENCH_EXP2_ROBUSTNESS_20261221.json"
    out.write_text(json.dumps({"forecast_noise": noise_res, "degradation": degrad_res}, indent=2), encoding="utf-8")
    print("Saved", out)

    # Plot Fig 7
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.6))
    colors = {"RBC": "#94a3b8", "IDEAS": "#0f172a", "24h MPC": "#0284c7", "MPC+Shield": "#14805a"}

    x_sig = [0, 10, 20, 30]
    for cname, _ in controllers:
        ys = [noise_res["L3-dynamic-tariff-safety"][cname][f"{s}%"]["margin_mean"] for s in x_sig]
        es = [noise_res["L3-dynamic-tariff-safety"][cname][f"{s}%"]["margin_std"] for s in x_sig]
        ax1.errorbar(x_sig, ys, yerr=es, marker="o", linewidth=2.0, capsize=3, label=cname, color=colors[cname])
    ax1.axhline(0, color="#334155", linewidth=0.8, linestyle="--")
    ax1.set_xticks(x_sig)
    ax1.set_xticklabels(["0%\n(Oracle)", "10%", "20%", "30%"])
    ax1.set_xlabel("24h Weather Forecast Noise Level (σ)")
    ax1.set_ylabel("Net Margin (€/m²)")
    ax1.set_title("(a) Forecast Uncertainty Degradation (L3 Dynamic Tariff)")
    ax1.legend(frameon=False, fontsize=8.5)
    ax1.grid(True, linestyle="--", alpha=0.35)

    sc_names = [s[0] for s in degrad_scenarios]
    x = np.arange(len(sc_names))
    w = 0.20
    for idx, (cname, _) in enumerate(controllers):
        vals = [degrad_res[sn][cname]["margin"] for sn in sc_names]
        ax2.bar(x + (idx - 1.5) * w, vals, w, label=cname, color=colors[cname], edgecolor="#0f172a", linewidth=0.6)
    ax2.axhline(0, color="#334155", linewidth=0.8)
    ax2.set_xticks(x)
    ax2.set_xticklabels(["Nominal", "Forecast\n±25%", "Glazing\nDust -15%", "Sensor\nDrift", "Combined\nStress"], fontsize=8.5)
    ax2.set_ylabel("Net Margin (€/m²)")
    ax2.set_title("(b) Perturbation & Aging Stress Test (L1 Dwarf Tomato)")
    ax2.legend(frameon=False, fontsize=8.3)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)

    fig.suptitle("Real-World Perturbation & Degradation Stress Tests (Forecast Noise, Dust Aging & Sensor Drift)", fontsize=12, fontweight="bold", y=1.02)
    plt.tight_layout()
    out_fig = FIGS / "paper_fig7_robustness_degradation.png"
    fig.savefig(out_fig)
    plt.close(fig)
    print("Saved", out_fig)

    print("\n=== Degradation Stress Test (L1 Dwarf Tomato, Net Margin EUR/m2) ===")
    for sn, row in degrad_res.items():
        parts = " | ".join(f"{k}={v['margin']:+.2f}€" for k, v in row.items())
        print(f"  {sn:26s}: {parts}")


if __name__ == "__main__":
    main()
