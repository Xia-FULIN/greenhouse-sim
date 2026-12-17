"""Simulation strategy study: Nominal vs. Envelope-Robust Control under Physical Prior Uncertainty.

SCOPE:
Simulation strategy study under ``LeanPhysicalPriorEnvelope`` (not field-validated
control; does not promote the model out of experimental/hold).
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from greenhouse_digital_twin.climate.psychrometrics import humidity_ratio_from_rh
from greenhouse_digital_twin.control.envelope_robust_control import (
    ClimateSafetySpec,
    MODEL_STATUS,
    PROMOTION_STATUS,
    RESEARCH_SCOPE,
    build_default_study_controllers,
    run_closed_loop_episode,
    summarize_strategy_across_envelope,
)
from greenhouse_digital_twin.core.lean_climate_core import (
    LeanPhysicalPriorEnvelope,
    generate_prior_envelope_scenarios,
)
from greenhouse_digital_twin.data.agc_adapter import load_weather_csv
from greenhouse_digital_twin.data.schema import GreenhouseState

DATA_DIR = ROOT / "autonomous_greenhouse_challenge4_timeseries" / "timeseries"
OUT_DIR = ROOT / "outputs" / "lean_climate_and_robust_control_20261210"

# Four 6-hour (72-step) real AGC weather regimes covering heat, cold, humidity, and transitions
WEATHER_REGIMES = (
    ("warm_sunny_day", datetime(2024, 9, 6, 9, 0, tzinfo=timezone.utc), 22.0, 72.0),
    ("cold_night", datetime(2024, 11, 6, 20, 0, tzinfo=timezone.utc), 18.5, 78.0),
    ("humid_mild_morning", datetime(2024, 10, 22, 4, 0, tzinfo=timezone.utc), 19.5, 83.0),
    ("morning_solar_ramp", datetime(2024, 9, 26, 6, 0, tzinfo=timezone.utc), 19.0, 80.0),
)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    weather_by_ts = {w.timestamp: w for w in load_weather_csv(DATA_DIR / "weather.csv")}
    envelope = LeanPhysicalPriorEnvelope()
    scenarios = generate_prior_envelope_scenarios(envelope)
    spec = ClimateSafetySpec()
    controllers = build_default_study_controllers(envelope=envelope, spec=spec, horizon_steps=4)

    all_results: dict[str, list] = {name: [] for name in controllers}
    by_regime: dict[str, dict[str, object]] = {}

    for regime_name, start_ts, init_t, init_rh in WEATHER_REGIMES:
        seq = []
        for k in range(72):  # 6 hours at 5-min step
            ts = start_ts + timedelta(minutes=5 * k)
            if ts not in weather_by_ts:
                raise RuntimeError(f"missing weather timestamp {ts} for regime {regime_name}")
            seq.append(weather_by_ts[ts])
        init_state = GreenhouseState(
            timestamp=start_ts,
            air_temperature_c=init_t,
            humidity_ratio=humidity_ratio_from_rh(init_t, init_rh),
            co2_ppm=600.0,
            indoor_par_umol_m2_s=0.0,
            pipe_temperature_c=35.0,
            energy_screen_position_pct=0.0,
            blackout_screen_position_pct=0.0,
            diagnostics={"relative_humidity_pct": init_rh},
        )
        regime_metrics: dict[str, list] = {name: [] for name in controllers}
        for strategy_name, ctrl in controllers.items():
            for sc in scenarios:
                m = run_closed_loop_episode(
                    initial_state=init_state,
                    weather_sequence=seq,
                    true_scenario=sc,
                    strategy_name=strategy_name,
                    controller=ctrl,
                    spec=spec,
                    dt_s=300.0,
                )
                regime_metrics[strategy_name].append(m)
                all_results[strategy_name].append(m)

        by_regime[regime_name] = {
            "start_utc": start_ts.isoformat(),
            "steps": len(seq),
            "outdoor_temp_range_c": [
                round(min(w.outdoor_temperature_c for w in seq), 2),
                round(max(w.outdoor_temperature_c for w in seq), 2),
            ],
            "max_global_radiation_w_m2": round(max(w.global_radiation_w_m2 for w in seq), 1),
            "summaries": {
                name: summarize_strategy_across_envelope(ms)
                for name, ms in regime_metrics.items()
            },
        }
        print(f"=== Regime: {regime_name} (Tout {by_regime[regime_name]['outdoor_temp_range_c']} C, maxRad {by_regime[regime_name]['max_global_radiation_w_m2']} W/m2) ===")
        for name in ("baseline_rule", "nominal_predictive", "envelope_robust"):
            s = by_regime[regime_name]["summaries"][name]
            print(
                f"  {name:20s} | worst_viol={s['worst_case_any_violation_rate_pct']:5.1f}% "
                f"mean_viol={s['mean_any_violation_rate_pct']:5.1f}% "
                f"worst_dT={s['worst_case_temp_excursion_c']:.2f}C "
                f"worst_dRH={s['worst_case_rh_excursion_pp']:4.1f}pp "
                f"heat={s['mean_heating_energy_mj_m2']:.3f}MJ/m2"
            )

    overall = {
        name: summarize_strategy_across_envelope(ms)
        for name, ms in all_results.items()
    }
    print("\n=== OVERALL ACROSS ALL 4 WEATHER REGIMES x 9 ENVELOPE SCENARIOS (36 episodes/strategy) ===")
    for name in ("baseline_rule", "nominal_predictive", "envelope_robust"):
        s = overall[name]
        print(
            f"  {name:20s} | worst_viol={s['worst_case_any_violation_rate_pct']:5.1f}% "
            f"mean_viol={s['mean_any_violation_rate_pct']:5.1f}% "
            f"worst_dT={s['worst_case_temp_excursion_c']:.2f}C "
            f"worst_dRH={s['worst_case_rh_excursion_pp']:4.1f}pp "
            f"mean|T-T*|={s['mean_abs_temp_error_c']:.2f}C "
            f"heat={s['mean_heating_energy_mj_m2']:.3f}MJ/m2"
        )

    payload = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "research_scope": RESEARCH_SCOPE,
        "model_status": MODEL_STATUS,
        "promotion_status": PROMOTION_STATUS,
        "safety_spec": {
            "temperature_band_c": [spec.min_temperature_c, spec.max_temperature_c],
            "target_temperature_c": spec.target_temperature_c,
            "relative_humidity_band_pct": [spec.min_relative_humidity_pct, spec.max_relative_humidity_pct],
        },
        "prior_envelope": envelope.to_dict(),
        "scenarios": [sc.to_dict() for sc in scenarios],
        "overall_summary": overall,
        "by_weather_regime": by_regime,
    }
    out_path = OUT_DIR / "envelope_robust_control_study_20261210.json"
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Saved -> {out_path}")


if __name__ == "__main__":
    main()
