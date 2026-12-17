"""Read-only AGC four-edition replay/target audit with optional raw scans.

Run python tools/agc_observation_audit.py [--raw-overlap] [--agc1-dose-trial] [--agc4-actuators].
Diagnostics write to stdout, never regenerate published replay JSON.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import csv
from dataclasses import replace
from itertools import combinations
import json
import math
import re
from pathlib import Path
from statistics import fmean
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from greenhouse_digital_twin.physics.agc_time import slot

VENDOR = ROOT / "docs" / "site" / "vendor"
FILES = {name: f"{name}_full_cycle.json" for name in ("agc1", "agc2", "agc3_exp1", "agc3_exp2")}
FILES["agc4"] = "six_teams_full_cycle.json"
MODES = ("sim", "cl")


def rm(errors):
    n = len(errors)
    if not n:
        return {"n": 0, "rmse": None, "bias": None}
    return {"n": n, "rmse": round(math.sqrt(fmean(x * x for x in errors)), 3),
            "bias": round(fmean(errors), 3)}


def is_valid(metric, x, positive_par=False):
    lower, upper = {"t": (8, 38), "rh": (15, 100), "co2": (250, 1800),
                    "par": ((20.0001 if positive_par else 0), 3500)}[metric]
    return isinstance(x, (int, float)) and lower <= x <= upper


def pair_audit(traces, tolerance, min_matches=100):
    pairs = {}
    for a, b in combinations(sorted(traces), 2):
        left, right = traces[a], traces[b]
        ts = left.keys() & right.keys()
        n = len(ts)
        same = sum(abs(left[t] - right[t]) < tolerance for t in ts)
        fraction = same/n if n else None
        pairs[f"{a} / {b}"] = {"n": n, "near_exact": same,
                               "fraction": round(fraction, 6) if fraction is not None else None,
                               "flagged": n >= min_matches and fraction >= 0.80}
    return pairs


def export_overlap(obj, has_par):
    out = {}
    for metric, tol in (("t", 0.0001), ("rh", 0.0001), ("co2", 0.0001), ("par", 0.0001)):
        if metric == "par" and not has_par:
            continue
        traces = {
            team: {slot(r["ts"]): r[f"{metric}_act"] for r in item["series"]
                   if is_valid(metric, r.get(f"{metric}_act"), positive_par=True)
                   and (metric != "par" or r.get("par_out", 0) > 40)
                   and (metric != "co2" or r.get("co2_act") != 420)}
            for team, item in obj["teams"].items()
        }
        out[metric] = pair_audit(traces, tol)
    return out


def sat_gm3(t):
    return 610.78 * math.exp(17.2694*t/(t+237.3)) * 2.16679/(t+273.15)


def diagnose(rows, has_par):
    masks = {
        "all": lambda r: True,
        "solar_day": lambda r: r["par_out"] >= 40,
        "solar_night": lambda r: r["par_out"] <= 10,
        "outside_freezing_proxy_not_cover_ice": lambda r: r["t_out"] <= 0,
        "actual_rh_ge90": lambda r: r["rh_act"] >= 90,
        "actual_co2_600_999": lambda r: 600 <= r["co2_act"] < 1000,
        "actual_co2_ge1000": lambda r: 1000 <= r["co2_act"] <= 1800,
        "day_actual_lee_vent_le5": lambda r: r["par_out"] >= 40 and r["vl_act"] <= 5,
        "day_actual_lee_vent_ge35": lambda r: r["par_out"] >= 40 and r["vl_act"] >= 35,
        "day_blackout_partial": lambda r: r["par_out"] >= 40 and 5 <= r["sb"] < 95,
    }
    out = {}
    for label, include in masks.items():
        candidates = [r for r in rows if include(r)]
        panel = {"paired_hourly_snapshots": len(candidates)}
        for v in ("t", "rh", "co2", "par"):
            if v == "par" and not has_par:
                continue
            rr = [r for r in candidates if is_valid(v, r.get(f"{v}_act"))
                  and all(isinstance(r.get(f"{v}_{m}"), (int, float)) for m in MODES)]
            panel[v] = {m: rm([r[f"{v}_{m}"] - r[f"{v}_act"] for r in rr]) for m in MODES}
        for m in MODES:
            valid_rh = [r for r in candidates if 5.1 <= r[f"rh_{m}"] < 99.9]
            vap = [(sat_gm3(r[f"t_{m}"])*r[f"rh_{m}"]/100,
                    sat_gm3(r["t_act"])*r["rh_act"]/100, r["t_act"], r["rh_act"]) for r in valid_rh]
            panel.setdefault("rh_vapor_diagnostic", {})[m] = {
                "gas_phase_water_g_m3": rm([a-b for a, b, _, _ in vap]),
                "reported_rh_on_same_unclipped_rows": rm([r[f"rh_{m}"]-r["rh_act"] for r in valid_rh]),
                "hypothetical_rh_at_observed_t_not_model_skill": rm([a*100/sat_gm3(t)-rh for a, _, t, rh in vap]),
                "model_rh_ge99_9": sum(r[f"rh_{m}"] >= 99.9 for r in candidates),
            }
        out[label] = panel
    return out


def canonical_team(name):
    return re.sub(r"[^a-z0-9]+", "", name.casefold())


def export_audit():
    report = {
        "target_provenance": {
            "agc1": "No published indoor PAR. CO2 interval dose imputed from daily totals; VIP screen/lamp absent, use recorded states.",
            "agc2": "Archive ReadMe pp.3–4: Tot_PAR is computed from exterior PAR, 0.5 cover transmissivity, 0.75/0.02 screen transmissivities and processed lamp PAR. co2_dos is computed and calibrated using monthly meter readings. PAR agreement is estimator concordance, not an independent optical measurement.",
            "agc3_exp1": "Legacy lamps inferred from scored PAR at night and daytime when VIP unavailable. CO2 dose not available as measured mass. Winter Reference controls file has no in-period valid lamp commands.",
            "agc3_exp2": "Same historical proxy limitations; Monday and Reference overlap in logged climate channels and are not independent optical/climate holdouts.",
            "agc4": "Logged interval CO2 mass, recorded lamp activation, VIP/requested controls, true interior PAR sensor; conditional replay still uses historical mass and weather.",
        },
        "scope": "Rounded, hourly plotted snapshots; not the published native 5-min RMSE. RH and CO2 are instrument targets, not causal component estimates. RH at observed T is a diagnostic projection, not a new predictive model. Exported missing PAR can be rendered as 0, and AGC4 missing CO2 as 420: native data needed to separate those placeholders.",
        "coincidence_rule": "Exact 5-minute slot overlap; no alignment by best lag. Pair screen excludes low-light PAR and 420 ppm CO2 (potential export placeholder). Agreement on one channel does not show same whole compartment.",
        "editions": {},
    }
    for eid, file in FILES.items():
        with (VENDOR / file).open(encoding="utf-8") as f:
            obj = json.load(f)
        ref = canonical_team(obj["meta"]["calibration_team"])
        has_par = obj["meta"].get("has_par", True)
        named = obj["teams"]
        holdout = {k: a for k, a in named.items() if canonical_team(k) != ref}
        screened = {k: a for k, a in holdout.items() if not (eid == "agc3_exp2" and k == "monday-lettuce")}
        ref_only = {k: a for k, a in named.items() if canonical_team(k) == ref}
        if len(ref_only) != 1 or len(holdout) != 5:
            raise ValueError(f"Unexpected Reference/holdout split in {eid}")
        samples = [row for a in holdout.values() for row in a["series"]]
        daylight = [r for r in samples if r["par_out"] >= 40 and r.get("par_act", 0) > 0]
        table = {"native_rmse_macro": {
            key: {m: round(fmean(a[mode][key] for a in holdout.values()), 3)
                  for m, mode in (("sim", "rmse_full"), ("cl", "rmse_cl"))}
            for key in ("t", "rh", "co2", "par") if key != "par" or has_par},
            "native_rmse_macro_overlap_screened": {
                key: {m: round(fmean(a[mode][key] for a in screened.values()), 3)
                      for m, mode in (("sim", "rmse_full"), ("cl", "rmse_cl"))}
                for key in ("t", "rh", "co2", "par") if key != "par" or has_par},
            "co2_target_above_model_cap_in_snapshots": sum(1500 < r["co2_act"] <= 1800 for r in samples),
            "co2_target_outside_scoring_range_or_placeholder_zero": sum(not is_valid("co2", r["co2_act"]) for r in samples),
            "daytime_positive_par_snapshots": len(daylight) if has_par else None,
            "known_duplicate_sensor_cohorts_excluded": sorted(holdout.keys() - screened.keys()),
            "sensor_regimes_holdout_all": diagnose(samples, has_par),
            "sensor_regimes_without_known_overlap": diagnose(
                [r for a in screened.values() for r in a["series"]], True
            ) if has_par and screened.keys() != holdout.keys() else None,
            "per_team_daylight": {k: diagnose(a["series"], has_par)["solar_day"] for k, a in named.items()},
            "reference_cohort": list(ref_only),
            "pair_overlap": export_overlap(obj, has_par)}
        report["editions"][eid] = table
    return report


def raw_overlap(edition, dataset=None):
    # Raw native cadence, weather-joined by the benchmark's existing loader;
    # never use interval target values to estimate model input in this scan.
    from tools.benchmark_four_editions import load_agc1, load_agc2, load_agc4
    loader = {"agc1": load_agc1, "agc2": load_agc2, "agc4": load_agc4}[edition]
    dataset = loader() if dataset is None else dataset
    fields = {"t": "t_air", "rh": "rh_air", "co2": "co2_air"}
    if edition != "agc1":
        fields["par"] = "par_in"
    return {
        metric: pair_audit({
            team: {slot(r.ts): value for r in rows if not r.imputed
                   and is_valid(metric, (value := getattr(r, attr)), positive_par=True)
                   and (metric != "par" or r.par_out > 40)
                   and (metric != "co2" or value != 420)}
            for team, (rows, _yield) in dataset.items()
        }, 0.0001)
        for metric, attr in fields.items()
    }


def agc2_recipe_audit(dataset):
    """Recreate documented processed Tot_PAR, not a greenhouse prediction."""
    from tools.benchmark_four_editions import _f
    base = ROOT / "agc_editions_1_2_3" / "agc2_2019" / "extracted"
    result = {}
    for team, (rows, _) in dataset.items():
        lamps = {}
        with (base / team / "GreenhouseClimate.csv").open(newline="", encoding="utf-8-sig") as stream:
            for r in csv.DictReader(stream):
                ts, photons = _f(r.get("%time")), _f(r.get("Tot_PAR_Lamps"))
                if ts is not None and photons is not None:
                    lamps[round(ts * 288)] = photons
        all_errors, day_errors = [], []
        for r in rows:
            lamp = lamps.get(slot(r.ts))
            if r.imputed or r.par_in is None or lamp is None:
                continue
            recalc = r.par_out * 0.50 * (1 - .25*r.en_scr) * (1 - .98*r.blk_scr) + lamp
            residual = recalc - r.par_in
            all_errors.append(residual)
            if r.par_out >= 40:
                day_errors.append(residual)
        result[team] = {"all": rm(all_errors), "solar_day": rm(day_errors)}
    return result


def agc4_lamp_requests():
    """Raw (pre-loader) request/actual availability; no imputed/measured inputs."""
    from tools import build_six_teams_full_cycle as agc4
    counts = {}
    for tid, _, _ in agc4.TEAMS:
        with (agc4.DATA_DIR / f"{tid}.csv").open(newline="", encoding="utf-8-sig") as stream:
            n = actual_missing = request_missing = mismatch = pair_count = 0
            for row in csv.DictReader(stream):
                actual = agc4._f(row.get("compartment/lamps_activation_percentage"))
                request = agc4._f(row.get("compartment/lamps_activation_percentage_setpoint"))
                n += 1
                actual_missing += actual is None
                request_missing += request is None
                if actual is not None and request is not None:
                    pair_count += 1
                    mismatch += abs(actual - (request if request >= 10 else 0)) > 1
        counts[tid] = {
            "raw_rows": n, "actual_missing": actual_missing, "request_missing": request_missing,
            "request_missing_fraction": round(request_missing / n, 6),
            "raw_pairs": pair_count, "requested_rule_mismatch_gt1_pct": mismatch,
        }
    return counts


def weighted_capped(total, weights, capacity):
    """Allocate nonnegative mass, keeping the total and interval capacity."""
    n = len(weights)
    if total < -1e-12 or total > n * capacity + 1e-12:
        raise ValueError("dose outside total capacity")
    if n == 0:
        return []
    if not any(weights) or total == 0:
        return [total / n] * n
    if min(weights) <= 0:
        raise ValueError("provide positive allocation weights")
    low, high = 0.0, capacity / min(weights)
    for _ in range(48):
        scale = (low + high) / 2
        if sum(min(capacity, scale*w) for w in weights) < total:
            low = scale
        else:
            high = scale
    return [min(capacity, (low + high) * 0.5 * w) for w in weights]


def redistribute(rows, vip, capacity, separate):
    """Post hoc candidate; never uses greenhouse CO2 measurements."""
    groups = defaultdict(list)
    out = list(rows)
    for i, row in enumerate(rows):
        if row.imputed:
            continue
        is_lit = row.rad > 20 or row.led > 0.05
        groups[(slot(row.ts) // 288, is_lit if separate else None)].append(i)
    for group in groups.values():
        mass = sum(rows[i].co2_dose for i in group)
        # 5% scheduling floor: a requested ppm is not a valve/nozzle reading;
        # missing VIP retains a nominal neutral demand, never measured CO2.
        targets = [vip.get(slot(rows[i].ts), {}).get("co2_vip", [None])[0] for i in group]
        if not any(t is not None for t in targets):
            continue
        weights = [1.0 if v is None else min(2.5, max(.05, (v-420)/380)) for v in targets]
        for i, amount in zip(group, weighted_capped(mass, weights, capacity)):
            out[i] = replace(rows[i], co2_dose=amount)
    return out


def agc1_trial():
    from greenhouse_digital_twin.control.iisi_climate_computer import IISIParams
    from greenhouse_digital_twin.physics.universal_microclimate import MicroclimateParams
    from tools.agc_daily_dose import MAX_STEP, daily_totals, reconstruct
    from tools.benchmark_four_editions import _load_agc1_vip, load_agc1
    from tools.build_four_editions_web_data import _sim_core
    with (VENDOR / FILES["agc1"]).open(encoding="utf-8") as f:
        meta = json.load(f)["meta"]
    params, iisi = MicroclimateParams(**meta["micro"]), IISIParams(**meta["iisi"])
    epoch = ROOT / "agc_editions_1_2_3" / "agc1_2018" / "extracted"
    all_teams = {}
    for team, (rows, y_actual) in load_agc1().items():
        totals = daily_totals(team)
        baseline = reconstruct(rows, totals)
        vip = _load_agc1_vip(epoch / team / "vip.csv")
        variants = {
            "legacy_lit_first": baseline,
            "vip_weight_within_lit_dark": redistribute(baseline, vip, MAX_STEP, True),
            "vip_weight_within_day": redistribute(baseline, vip, MAX_STEP, False),
        }
        expected_daily = defaultdict(float)
        for row in baseline:
            expected_daily[slot(row.ts)//288] += row.co2_dose
        stats = {}
        for key, replay in variants.items():
            dsum = defaultdict(float)
            for x in replay:
                dsum[slot(x.ts)//288] += x.co2_dose
            stats[key] = {
                "total_dose_kg_m2": round(sum(dsum.values()), 8),
                "day_mass_delta_max_kg_m2": max(abs(dsum[d] - v) for d, v in expected_daily.items()),
                "max_interval_dose_kg_m2": max(x.co2_dose for x in replay),
            }
            for mode in ("decoupled", "conditional"):
                rmse, _, _, pred = _sim_core(
                    replay, "agc1_cucumber", "cucumber", params, iisi,
                    meta["k_tr"], meta["k_yield"], True, mode == "conditional", None, False,
                )
                stats[key][mode] = {"rmse": rmse, "yield_sim_kg_m2": pred}
        all_teams[team] = {
            "reported_mass_kg_m2": round(sum(totals.values()), 8),
            "valid_vip_fraction": round(fmean("co2_vip" in vip.get(slot(x.ts), {}) for x in baseline if not x.imputed), 6),
            "actual_yield_kg_m2": y_actual, "models": stats,
        }
    return all_teams


def agc4_actuator_ablation():
    """Same AGC4 conditional equations and recorded dose; replace chosen realized devices only."""
    from unittest.mock import patch
    from tools import build_six_teams_full_cycle as agc4

    states = {
        "vents": (("lee_vent_pct", 8, 100.0), ("wind_vent_pct", 9, 100.0)),
        "screens": (("energy_screen_pct", 6, 100.0), ("blackout_screen_pct", 7, 100.0)),
        "lamps": (("led_pct", 10, 100.0),),
        "pipe": (("pipe_temp_c", 5, 1.0),),
    }
    base_controller = agc4.HoogendoornIISIComputer
    weather = agc4.load_weather()
    with (VENDOR / FILES["agc4"]).open(encoding="utf-8") as f:
        fleet = json.load(f)
    params = fleet["meta"]["params"]
    result = {}
    for key, _, _ in agc4.TEAMS:
        rows = agc4.load_team(key, weather)
        ordinary, _ = agc4.simulate_team_closed_loop(rows, params)
        expected = fleet["teams"][key]["rmse_cl"]
        if any(ordinary[v] != expected[v] for v in ("t", "rh", "co2", "par")):
            raise ValueError(f"AGC4 conditional baseline mismatch: {key}")
        trials = {"conditional": ordinary}
        for arm in (*states, "all"):
            knobs = tuple(v for group in states.values() for v in group) if arm == "all" else states[arm]
            reads = iter(rows)

            class ActuatorOverride(base_controller):
                def step(self, **kwargs):
                    prediction = super().step(**kwargs)
                    observed = next(reads)
                    return replace(prediction, **{field: observed[col] * scale for field, col, scale in knobs})

            # Local replay hook only. No code or caller state changes after this block.
            # Remaining simulated actuators may respond to changed simulated states.
            with patch.object(agc4, "HoogendoornIISIComputer", ActuatorOverride):
                trials[arm], _ = agc4.simulate_team_closed_loop(rows, params)
            if next(reads, None) is not None:
                raise ValueError(f"AGC4 controller/measurement time alignment failure: {key}/{arm}")
        result[key] = trials
    result["holdout_macro_rmse"] = {
        arm: {v: round(fmean(result[t][arm][v] for t in result if t != "reference"), 3)
              for v in ("t", "rh", "co2", "par")}
        for arm in ("conditional", *states, "all")
    }
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-overlap", action="store_true")
    parser.add_argument("--agc1-dose-trial", action="store_true")
    parser.add_argument("--agc4-actuators", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        weights = [.05, 1, 1.7, .05, .2]
        allocated = weighted_capped(.64, weights, .2)
        assert abs(sum(allocated) - .64) < 1e-10
        assert 0 <= min(allocated) <= max(allocated) <= .2
        assert allocated[2] > allocated[0]
        assert weighted_capped(.0, weights, .2) == [0]*5
        assert weighted_capped(.2, [0, 0], .2) == [.1, .1]
        assert canonical_team("Reference(Growers)") == canonical_team("reference_growers")
        print("AGC observation audit self-test passed")
        return
    report = export_audit()
    if args.raw_overlap:
        from tools.benchmark_four_editions import load_agc2
        agc2 = load_agc2()
        report["raw_overlap"] = {e: raw_overlap(e, agc2 if e == "agc2" else None)
                                 for e in ("agc1", "agc2", "agc4")}
        report["agc2_published_processed_par_formula_check"] = agc2_recipe_audit(agc2)
        report["agc4_lamp_request_coverage"] = agc4_lamp_requests()
    if args.agc1_dose_trial:
        report["agc1_dose_trial_historical_only"] = agc1_trial()
    if args.agc4_actuators:
        report["agc4_conditional_actuator_ablation"] = agc4_actuator_ablation()
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
