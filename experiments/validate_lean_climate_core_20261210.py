"""Strict internal holdout validation of Lean V2 single-zone climate core vs V1 baseline.

Evaluates Temperature (°C), Relative Humidity (pp), Humidity Ratio (g/kg),
and Indoor PAR (umol m-2 s-1) across:
1. Temporal holdout (calibration teams after 2024-10-20)
2. Compartment holdout (unseen teams across the full season)
3. Frozen T6 60-window common benchmark (direct comparison against M0/M1/M4)

Note: All data come from existing AGC exports; these are strict internal
holdouts (never touched during Lean V2 parameter selection), not external
unseen-season blind tests.
"""

from __future__ import annotations

from dataclasses import replace
from datetime import datetime, timedelta, timezone
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from greenhouse_digital_twin.calibration.runtime_parameters import simulator_parameters_from_registry
from greenhouse_digital_twin.climate.psychrometrics import relative_humidity_from_ratio
from greenhouse_digital_twin.core.lean_climate_core import (
    LeanClimateParameters,
    build_lean_simulator_parameters,
)
from greenhouse_digital_twin.core.simulator import GreenhouseSimulator
from greenhouse_digital_twin.data.agc_adapter import (
    load_team_csv,
    load_weather_csv,
    observation_to_actuator_output,
    observation_to_state,
    state_quality_error,
)

DATA_DIR = ROOT / "autonomous_greenhouse_challenge4_timeseries" / "timeseries"
OUT_DIR = ROOT / "outputs" / "lean_climate_and_robust_control_20261210"

TEMPORAL_HOLDOUT_TEAMS = ("agrifusion", "ideas", "mugrow")
TEMPORAL_HOLDOUT_DATES = (
    (2024, 10, 21), (2024, 10, 24), (2024, 10, 28),
    (2024, 11, 1), (2024, 11, 4), (2024, 11, 8),
)

COMPARTMENT_HOLDOUT_TEAMS = ("reference", "tomatonuts", "trigger")
COMPARTMENT_HOLDOUT_DATES = (
    (2024, 9, 10), (2024, 9, 20), (2024, 10, 1), (2024, 10, 10),
    (2024, 10, 21), (2024, 10, 28), (2024, 11, 1), (2024, 11, 8),
)

T6_ALL_TEAMS = ("agrifusion", "ideas", "mugrow", "reference", "tomatonuts", "trigger")
T6_DATES = (
    (2024, 9, 5), (2024, 9, 25), (2024, 10, 5), (2024, 10, 25), (2024, 11, 5),
)


def _load_all_data():
    weather = {w.timestamp: w for w in load_weather_csv(DATA_DIR / "weather.csv")}
    teams = {}
    for team in T6_ALL_TEAMS:
        teams[team] = {o.timestamp: o for o in load_team_csv(DATA_DIR / f"{team}.csv", team)}
    return weather, teams


def _build_episodes(weather, teams, team_names, dates, hours=(0, 12), horizon_steps=24):
    episodes = []
    for team in team_names:
        obs_by_ts = teams[team]
        for y, m, d in dates:
            for h in hours:
                start = datetime(y, m, d, h, tzinfo=timezone.utc)
                seq = []
                ok = True
                for k in range(horizon_steps + 1):
                    ts = start + timedelta(minutes=5 * k)
                    o = obs_by_ts.get(ts)
                    if o is None or ts not in weather or state_quality_error(o) is not None:
                        ok = False
                        break
                    seq.append((o, weather[ts], observation_to_actuator_output(o), observation_to_state(o)))
                if ok:
                    episodes.append((team, start.isoformat(), seq))
    return episodes


def _evaluate_episodes(params, episodes, horizons=(3, 6, 12, 24)):
    sim = GreenhouseSimulator(params)
    by_h = {h: {"se_t": 0.0, "se_rh": 0.0, "se_w": 0.0, "se_par": 0.0, "n": 0} for h in horizons}
    all_acc = {"se_t": 0.0, "se_rh": 0.0, "se_w": 0.0, "se_par": 0.0, "n": 0}
    completed = 0
    failed = 0
    for team, start_iso, seq in episodes:
        try:
            st = replace(seq[0][3], canopy_lai=1.0, crop_biomass_kg_m2=0.05, root_zone_water_fraction=0.15)
            sim.reset(st)
            for k in range(24):
                res = sim.step_observed_output(st, seq[k][2], seq[k][1], dt=300.0)
                st = res.next_state
                obs_next = seq[k + 1][3]
                pred_rh = relative_humidity_from_ratio(
                    st.air_temperature_c, st.humidity_ratio, params.climate.outdoor_pressure_pa
                )
                obs_rh = obs_next.diagnostics["relative_humidity_pct"]
                e_t = (st.air_temperature_c - obs_next.air_temperature_c) ** 2
                e_rh = (pred_rh - obs_rh) ** 2
                e_w = ((st.humidity_ratio - obs_next.humidity_ratio) * 1000.0) ** 2
                e_par = (st.indoor_par_umol_m2_s - obs_next.indoor_par_umol_m2_s) ** 2
                if not all(math.isfinite(v) for v in (e_t, e_rh, e_w, e_par)):
                    raise ValueError("non-finite simulation state")
                all_acc["se_t"] += e_t
                all_acc["se_rh"] += e_rh
                all_acc["se_w"] += e_w
                all_acc["se_par"] += e_par
                all_acc["n"] += 1
                step_idx = k + 1
                if step_idx in by_h:
                    acc = by_h[step_idx]
                    acc["se_t"] += e_t
                    acc["se_rh"] += e_rh
                    acc["se_w"] += e_w
                    acc["se_par"] += e_par
                    acc["n"] += 1
            completed += 1
        except Exception:
            failed += 1

    def _rmse(acc):
        n = max(1, acc["n"])
        return {
            "n_points": acc["n"],
            "temperature_rmse_c": round(math.sqrt(acc["se_t"] / n), 4),
            "rh_rmse_pp": round(math.sqrt(acc["se_rh"] / n), 4),
            "humidity_ratio_rmse_g_kg": round(math.sqrt(acc["se_w"] / n), 4),
            "par_rmse_umol_m2_s": round(math.sqrt(acc["se_par"] / n), 2),
        }

    return {
        "completed_windows": completed,
        "total_windows": len(episodes),
        "failed_windows": failed,
        "pooled_all_steps": _rmse(all_acc),
        "by_horizon_min": {f"{h * 5}min": _rmse(by_h[h]) for h in horizons},
    }


def _evaluate_rapid_vent_events(v1_params, lean_params, weather, teams):
    """Check 5-min step response on strong window-opening events across unseen teams."""
    sim_v1 = GreenhouseSimulator(v1_params)
    sim_lean = GreenhouseSimulator(lean_params)
    obs_dt = []
    v1_dt = []
    lean_dt = []
    obs_dw = []
    v1_dw = []
    lean_dw = []
    for team in COMPARTMENT_HOLDOUT_TEAMS:
        obs_by_ts = teams[team]
        sorted_ts = sorted(obs_by_ts)
        for i in range(1, len(sorted_ts) - 1):
            ts_prev, ts_cur, ts_next = sorted_ts[i - 1], sorted_ts[i], sorted_ts[i + 1]
            if (ts_cur - ts_prev) != timedelta(minutes=5) or (ts_next - ts_cur) != timedelta(minutes=5):
                continue
            if ts_cur not in weather:
                continue
            o_prev, o_cur, o_next = obs_by_ts[ts_prev], obs_by_ts[ts_cur], obs_by_ts[ts_next]
            if any(state_quality_error(o) is not None for o in (o_prev, o_cur, o_next)):
                continue
            a_prev = observation_to_actuator_output(o_prev)
            a_cur = observation_to_actuator_output(o_cur)
            open_prev = ((a_prev.ventilation_opening_lee_pct or 0.0) + (a_prev.ventilation_opening_wind_pct or 0.0)) / 2.0
            open_cur = ((a_cur.ventilation_opening_lee_pct or 0.0) + (a_cur.ventilation_opening_wind_pct or 0.0)) / 2.0
            st_cur = observation_to_state(o_cur)
            st_next = observation_to_state(o_next)
            if open_prev < 20.0 and open_cur >= 80.0 and (st_next.air_temperature_c - st_cur.air_temperature_c) <= -2.0:
                st0 = replace(st_cur, canopy_lai=1.0, crop_biomass_kg_m2=0.05, root_zone_water_fraction=0.15)
                sim_v1.reset(st0)
                sim_lean.reset(st0)
                r_v1 = sim_v1.step_observed_output(st0, a_cur, weather[ts_cur], dt=300.0).next_state
                r_lean = sim_lean.step_observed_output(st0, a_cur, weather[ts_cur], dt=300.0).next_state
                obs_dt.append(st_next.air_temperature_c - st_cur.air_temperature_c)
                v1_dt.append(r_v1.air_temperature_c - st_cur.air_temperature_c)
                lean_dt.append(r_lean.air_temperature_c - st_cur.air_temperature_c)
                obs_dw.append((st_next.humidity_ratio - st_cur.humidity_ratio) * 1000.0)
                v1_dw.append((r_v1.humidity_ratio - st_cur.humidity_ratio) * 1000.0)
                lean_dw.append((r_lean.humidity_ratio - st_cur.humidity_ratio) * 1000.0)

    def _median(vals):
        s = sorted(vals)
        return round(s[len(s) // 2], 4) if s else None

    return {
        "event_count": len(obs_dt),
        "median_obs_dT_c": _median(obs_dt),
        "median_v1_dT_c": _median(v1_dt),
        "median_lean_dT_c": _median(lean_dt),
        "median_obs_dw_g_kg": _median(obs_dw),
        "median_v1_dw_g_kg": _median(v1_dw),
        "median_lean_dw_g_kg": _median(lean_dw),
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    weather, teams = _load_all_data()
    v1_params = replace(simulator_parameters_from_registry(), internal_substep_s=30.0)
    lean_cfg = LeanClimateParameters()
    lean_params = build_lean_simulator_parameters(lean_cfg)

    splits = {
        "temporal_holdout": _build_episodes(weather, teams, TEMPORAL_HOLDOUT_TEAMS, TEMPORAL_HOLDOUT_DATES),
        "compartment_holdout": _build_episodes(weather, teams, COMPARTMENT_HOLDOUT_TEAMS, COMPARTMENT_HOLDOUT_DATES),
        "t6_frozen_60_windows": _build_episodes(weather, teams, T6_ALL_TEAMS, T6_DATES),
    }

    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "model_status": "experimental",
        "promotion_status": "hold",
        "scope_warning": "Strict internal holdout on existing AGC exports; not an external unseen-season blind test.",
        "lean_parameters": lean_cfg.to_dict(),
        "splits": {},
    }

    for split_name, episodes in splits.items():
        v1_res = _evaluate_episodes(v1_params, episodes)
        lean_res = _evaluate_episodes(lean_params, episodes)
        report["splits"][split_name] = {
            "v1_baseline": v1_res,
            "lean_v2": lean_res,
        }
        p_v1 = v1_res["pooled_all_steps"]
        p_ln = lean_res["pooled_all_steps"]
        print(
            f"[{split_name}] ({lean_res['completed_windows']}/{lean_res['total_windows']} win) "
            f"V1: T={p_v1['temperature_rmse_c']} RH={p_v1['rh_rmse_pp']} w={p_v1['humidity_ratio_rmse_g_kg']} PAR={p_v1['par_rmse_umol_m2_s']}  |  "
            f"LeanV2: T={p_ln['temperature_rmse_c']} RH={p_ln['rh_rmse_pp']} w={p_ln['humidity_ratio_rmse_g_kg']} PAR={p_ln['par_rmse_umol_m2_s']}"
        )
        h120_v1 = v1_res["by_horizon_min"]["120min"]
        h120_ln = lean_res["by_horizon_min"]["120min"]
        print(
            f"   @120min  V1: T={h120_v1['temperature_rmse_c']} RH={h120_v1['rh_rmse_pp']} w={h120_v1['humidity_ratio_rmse_g_kg']} PAR={h120_v1['par_rmse_umol_m2_s']}  |  "
            f"LeanV2: T={h120_ln['temperature_rmse_c']} RH={h120_ln['rh_rmse_pp']} w={h120_ln['humidity_ratio_rmse_g_kg']} PAR={h120_ln['par_rmse_umol_m2_s']}"
        )

    rapid = _evaluate_rapid_vent_events(v1_params, lean_params, weather, teams)
    report["rapid_vent_events_unseen_teams"] = rapid
    print("Rapid vent events:", rapid)

    out_path = OUT_DIR / "lean_v2_holdout_validation_20261210.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Saved -> {out_path}")


if __name__ == "__main__":
    main()
