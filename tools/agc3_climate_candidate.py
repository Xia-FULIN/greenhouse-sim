"""AGC #3 climate iteration: score linked temperature/water vapor on kept-out teams.

Run from a checkout with the official local AGC workbooks:
    python -m tools.agc3_climate_candidate --output docs/reports/agc3_climate_iteration.json

This is a conditional diagnostic, not a forecast, policy test, or publication tool.
Candidate selection uses only summer Reference. The five other teams in summer
and all five non-Reference teams in winter are never used to choose parameters.
There is no measured CO2 dose in this input and light commands are not metered.
"""
from __future__ import annotations

import argparse
from dataclasses import replace
import hashlib
import json
import math
from pathlib import Path
from statistics import mean

from tools.benchmark_four_editions import ROOT, load_agc3
from tools.build_four_editions_web_data import IISIParams, MicroclimateParams, _abs_hum, _sim_core

DATA = ROOT / "agc_editions_1_2_3" / "agc3_2022"
PATHS = {
    "winter": DATA / "1st Experiment" / "1st Experiment" / "TimeSeries_1stExperiment",
    "summer": DATA / "2nd Experiment" / "2nd Experiment" / "TimeSeries",
}
ASSETS = {"winter": "agc3_exp1_full_cycle.json", "summer": "agc3_exp2_full_cycle.json"}
METRICS = ("t", "rh", "ah", "par", "co2")
# Explore a narrow, predeclared engineering neighborhood, not broad error fitting.
GRID = (
    ("vent", (0.75, 1.00, 1.30, 1.65, 2.00)),
    ("canopy_water", (0.65, 0.80, 1.00, 1.20, 1.40)),
    ("thermal_mass", (0.75, 1.00, 1.25, 1.50)),
)
IDENTITY = {name: 1.0 for name, _ in GRID}


def apply_scales(fit, scales):
    p, ip, k_tr, k_yield = fit
    return (
        replace(p, k_vent=p.k_vent * scales["vent"], cap_mass=p.cap_mass * scales["thermal_mass"]),
        ip, k_tr * scales["canopy_water"], k_yield,
    )


class Errors:
    def __init__(self):
        self.data = {}

    def __call__(self, row, t, rh, ah, co2, par):
        values = {
            "t": t - row.t_air, "rh": rh - row.rh_air, "ah": ah - _abs_hum(row.t_air, row.rh_air),
            "par": None if row.par_in is None else par - row.par_in,
            "co2": None if row.co2_air is None or not 250 <= row.co2_air <= 1800 else co2 - row.co2_air,
        }
        # A large opening and high radiation are useful diagnostics, not independent replicates.
        groups = ("all", "rad_ge_100" if row.rad >= 100.0 else "rad_lt_100",
                  "vent_ge_35pct" if max(row.vent_lee, row.vent_wind) >= 0.35 else "vent_lt_35pct")
        for group in groups:
            bucket = self.data.setdefault(group, {})
            for key, error in values.items():
                if error is not None:
                    n, total, square = bucket.get(key, (0, 0.0, 0.0))
                    bucket[key] = (n + 1, total + error, square + error * error)

    def summary(self, detailed):
        data = self.data if detailed else {"all": self.data["all"]}
        return {
            group: {key: {"n": n, "bias": total / n, "rmse": math.sqrt(square / n)}
                    for key, (n, total, square) in metrics.items()}
            for group, metrics in data.items()
        }


def evaluate(rows, actual_yield, fit, scales, *, detailed=True, closed=False):
    if not rows:
        raise ValueError("Cannot score an empty compartment")
    p, ip, k_tr, k_yield = apply_scales(fit, scales)
    tracker = Errors()
    _, _, _, yield_g = _sim_core(
        rows, "agc3_lettuce", "lettuce", p, ip, k_tr, k_yield,
        has_vip=closed, closed_loop=closed, collect_hourly=False, on_scored_step=tracker,
    )
    return {
        "scores": tracker.summary(detailed),
        "yield_g_head": yield_g,
        "official_yield_g_head": actual_yield,
        "yield_ape_pct": None if not actual_yield or actual_yield <= 0 else 100 * abs(yield_g / actual_yield - 1),
        "rows_imputed": sum(r.imputed for r in rows),
    }


def objective(metrics):
    # The two terms have independent units; don't optimize RH alone, which also
    # changes when temperature changes without adding/remove water.
    scores = metrics["scores"]["all"]
    return scores["t"]["rmse"] / 2.0 + scores["ah"]["rmse"] / 2.0


def reference_search(rows, actual, fit):
    cache = {}

    def run(candidate):
        key = tuple(candidate[name] for name, _ in GRID)
        if key not in cache:
            stats = evaluate(rows, actual, fit, candidate, detailed=False)
            cache[key] = {"scales": candidate.copy(), "objective": objective(stats),
                          "reference_rmse": {m: v["rmse"] for m, v in stats["scores"]["all"].items()}}
        return cache[key]["objective"]

    current = IDENTITY.copy()
    run(current)
    for _ in range(2):
        before = current.copy()
        for coord, values in GRID:
            alternatives = [dict(current, **{coord: v}) for v in values]
            # Prefer the currently selected value on an exact tie.
            current = min([current, *alternatives], key=run)
        if current == before:
            break
    return current, list(cache.values())


def mean_rmse(teams, group="all"):
    return {metric: mean(values) for metric in METRICS
            if (values := [block["scores"][group][metric]["rmse"] for block in teams.values()
                           if group in block["scores"] and metric in block["scores"][group]])}


def decision(summer_before, summer_after, winter_before, winter_after):
    # Exploratory thresholds, specific to this evidence gate, not plant limits.
    primary = (
        summer_after["t"] <= 0.97 * summer_before["t"] and summer_after["ah"] <= summer_before["ah"] * 1.01
        or summer_after["ah"] <= 0.97 * summer_before["ah"] and summer_after["t"] <= summer_before["t"] * 1.01
    )
    gates = {
        "summer_primary_improvement": primary,
        "summer_rh_and_co2": summer_after["rh"] <= summer_before["rh"] + 0.25
                              and summer_after["co2"] <= summer_before["co2"] + 10.0,
        "winter_transfer_not_worse": winter_after["t"] <= winter_before["t"] + 0.10
                                     and winter_after["rh"] <= winter_before["rh"] + 0.50
                                     and winter_after["ah"] <= winter_before["ah"] + 0.10
                                     and winter_after["co2"] <= winter_before["co2"] + 15.0,
    }
    return {"gates": gates, "status": "research_candidate" if all(gates.values()) else "do_not_promote",
            "published_default_changed": False}


def shipped_metadata(season):
    path = ROOT / "docs" / "site" / "vendor" / ASSETS[season]
    data = path.read_bytes()
    j = json.loads(data)
    m = j["meta"]
    fit = MicroclimateParams(**m["micro"]), IISIParams(**m["iisi"]), m["k_tr"], m["k_yield"]
    teams = {team: values["rmse_full"] for team, values in j["teams"].items() if team != "reference"}
    avg = {metric: mean(v[metric] for v in teams.values()) for metric in ("t", "rh", "par", "co2")}
    return fit, hashlib.sha256(data).hexdigest(), avg


# Audit of the published AGC3 raw workbook: summer Monday Lettuce's T/RH/CO2/PAR
# is near-identical to summer Reference in >86% of matched variable samples.
# Keep it in the per-team diagnostic output, not the independent promotion gate.
SUMMER_SHARED_CLIMATE = frozenset({"monday-lettuce"})


def apply_independent_cohort(result):
    """Rescore the gate only; no reference refit or parameter reselection."""
    variants = ("command_aligned_baseline", "candidate")
    result["independent_cohort"] = {
        "excluded_summer": sorted(SUMMER_SHARED_CLIMATE),
        "reason": "Summer Monday Lettuce climate channels strongly overlap contemporaneous Reference",
    }
    result["decision_unfiltered_diagnostic"] = result.get("decision")
    gate_inputs = []
    for season in ("summer", "winter"):
        excluded = SUMMER_SHARED_CLIMATE if season == "summer" else frozenset()
        for key in variants:
            block = result["seasons"][season][key]
            kept = {team: v for team, v in block["teams"].items() if team not in excluded}
            block["independent_mean_rmse"] = mean_rmse(kept)
            block["independent_team_count"] = len(kept)
            gate_inputs.append(block["independent_mean_rmse"])
    result["decision"] = decision(*gate_inputs)
    return result


def experiment(paths, *, full_legacy=False):
    result = {
        "protocol": "AGC3 measured-actuator conditional replay, command-only LED extraction, round only up to ±2s export jitter",
        "training": "Summer Reference only; existing baseline parameters were fitted on each season Reference",
        "holdout": "All five non-reference teams in each of summer and winter; no winner chosen on them",
        "limits": ["Recorded realized climate actions and density are inputs",
                   "No indoor PAR is used to infer LED in command-only branch; missing command is assumed off and counted",
                   "CO2 dosage unavailable; results cannot validate dosing control",
                   "Command is not electricity/irradiance; timestamps require logger provenance for causal forecasting"],
        "seasons": {},
    }
    loaded = {}
    for season in ("summer", "winter"):
        print(f"Loading {season} ...", flush=True)
        clock, lighting = {}, {}
        data = load_agc3(paths[season], led_input="logged_command", lighting_audit=lighting,
                         align_clock=True, clock_audit=clock)
        if len(data) != 6 or "reference" not in data:
            raise ValueError(f"Expected full six-compartment {season} dataset; got {sorted(data)}")
        fit, digest, legacy = shipped_metadata(season)
        loaded[season] = (data, fit)
        result["seasons"][season] = {
            "published_json_sha256": digest, "published_mean_rmse_legacy_different_input_or_support": legacy,
            "clock_audit": clock, "lighting_audit": lighting,
        }

    data, fit = loaded["summer"]
    print("Fitting on summer Reference only ...", flush=True)
    selected, tried = reference_search(*data["reference"], fit)
    result["reference_search"] = {"objective": "T RMSE/2°C + absolute humidity RMSE/(2g/m³)",
                                  "selected": selected, "tested": tried}
    for season, (data, fit) in loaded.items():
        scores = result["seasons"][season]
        for label, scales in (("command_aligned_baseline", IDENTITY), ("candidate", selected)):
            print(f"Scoring {season} {label} ...", flush=True)
            teams = {team: evaluate(rows, y, fit, scales) for team, (rows, y) in data.items() if team != "reference"}
            scores[label] = {"teams": teams, "mean_rmse": mean_rmse(teams),
                             "mean_daylight_rmse": mean_rmse(teams, "rad_ge_100"),
                             "mean_lowlight_rmse": mean_rmse(teams, "rad_lt_100")}
        if full_legacy:
            print(f"Scoring legacy input on aligned {season} clock ...", flush=True)
            rows_by_team = load_agc3(paths[season], align_clock=True)
            teams = {team: evaluate(rows, y, fit, IDENTITY) for team, (rows, y) in rows_by_team.items() if team != "reference"}
            scores["legacy_light_same_aligned_clock"] = {"teams": teams, "mean_rmse": mean_rmse(teams)}
    args = [result["seasons"][s][v]["mean_rmse"] for s in ("summer", "winter")
            for v in ("command_aligned_baseline", "candidate")]
    result["decision"] = decision(*args)
    return apply_independent_cohort(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summer", type=Path, default=PATHS["summer"])
    parser.add_argument("--winter", type=Path, default=PATHS["winter"])
    parser.add_argument("--output", type=Path)
    parser.add_argument("--legacy-light-control", action="store_true")
    args = parser.parse_args()
    if args.output and args.output.resolve().is_relative_to(ROOT / "docs" / "site"):
        parser.error("Experimental outputs may not overwrite the published site")
    result = experiment({"summer": args.summer, "winter": args.winter}, full_legacy=args.legacy_light_control)
    print(json.dumps({season: {k: result["seasons"][season][k]["independent_mean_rmse"]
                              for k in ("command_aligned_baseline", "candidate")}
                      for season in ("summer", "winter")}, indent=2))
    print(result["decision"])
    if args.output:
        args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
