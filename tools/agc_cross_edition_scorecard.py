"""All-edition greenhouse comparison on the same exported and historical supports.

Run from the repo root: python -B -m tools.agc_cross_edition_scorecard --output PATH
Published hourly rows are sufficient for T/RH comparison, not for treating
placeholder PAR or CO2 export values as observed zero/420. Native metrics for
those channels are reported separately, without naïve-baseline claims.
"""
from __future__ import annotations

import argparse
import csv
from collections import defaultdict
import hashlib
import json
import math
from pathlib import Path
from statistics import mean

from greenhouse_digital_twin.physics.agc_time import slot

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "docs" / "reports"
VENDOR = ROOT / "docs" / "site" / "vendor"
FILES = {
    "agc1": "agc1_full_cycle.json",
    "agc2": "agc2_full_cycle.json",
    "agc3_exp1": "agc3_exp1_full_cycle.json",
    "agc3_exp2": "agc3_exp2_full_cycle.json",
    "agc4": "six_teams_full_cycle.json",
}
REVIEW_EXCLUSIONS = {"agc3_exp2": {"monday-lettuce": "raw T/RH/CO2/PAR near-duplicate of Reference"}}
METRICS = ("T_C", "RH_pp", "AH_g_m3")


def ah(t, rh):
    """Absolute humidity from temperature, relative humidity and vapor gas law."""
    return 2.16679 * (610.78 * math.exp(17.2694 * t / (t + 237.3))) / (t + 273.15) * rh / 100


def relative(t, water):
    return max(0.0, min(100.0, 100 * water / ah(t, 100)))


def values(row, kind):
    t, rh = row["t_" + kind], row["rh_" + kind]
    return t, rh, ah(t, rh)


def key_hour(row):
    return slot(row["ts"]) // 12 % 24


def shift_group(row):
    return (0 if row["par_out"] < 40 else 1 if row["par_out"] < 300 else 2,
            0 if row["t_out"] < 12 else 1 if row["t_out"] < 22 else 2)


def features(row):
    """Contemporaneous measured weather and achieved-action inputs, not future-known data."""
    t = row["t_out"]
    rad = row["par_out"]
    vent = row.get("vl_act", 0) / 100
    phi = 2 * math.pi * key_hour(row) / 24
    return [
        1, (t - 18) / 10, (ah(t, row["rh_out"]) - 12) / 7, min(2, rad / 1000),
        max(0, row.get("pipe", 0) - t) / 40, vent, row.get("se", 0) / 100,
        row.get("sb", 0) / 100, math.sin(phi), math.cos(phi), vent * (t - 18) / 10,
    ]


def solvelin(matrix, y):
    a = [list(row) + [v] for row, v in zip(matrix, y)]
    n = len(a)
    for i in range(n):
        j = max(range(i, n), key=lambda k: abs(a[k][i]))
        a[i], a[j] = a[j], a[i]
        if abs(a[i][i]) < 1e-12:
            raise ValueError("singular benchmark fit")
        div = a[i][i]
        a[i] = [v / div for v in a[i]]
        for k in range(n):
            if k != i:
                scale = a[k][i]
                a[k] = [x - scale * z for x, z in zip(a[k], a[i])]
    return [row[-1] for row in a]


def ridge_fit(training, alpha=24):
    n = len(training[0][0])
    xx = [[0.] * n for _ in range(n)]
    xy = [[0.] * n for _ in range(2)]
    for xs, ys in training:
        for i in range(n):
            for j in range(n):
                xx[i][j] += xs[i] * xs[j]
            for j in range(2):
                xy[j][i] += ys[j] * xs[i]
    for i in range(1, n):
        xx[i][i] += alpha
    return [solvelin(xx, y) for y in xy]


def fit_reference(rows):
    residuals, profile = defaultdict(list), defaultdict(list)
    training = []
    all_obs, all_errors = [], []
    for r in rows:
        t, rh, vapor = values(r, "act")
        sim = values(r, "sim")
        delta = (t - sim[0], vapor - sim[2])
        profile[key_hour(r)].append((t, vapor))
        all_obs.append((t, vapor))
        residuals[shift_group(r)].append(delta)
        all_errors.append(delta)
        training.append((features(r), (t, vapor)))
    center = tuple(mean(col) for col in zip(*all_obs))
    global_bias = tuple(mean(col) for col in zip(*all_errors))
    coefficients = ridge_fit(training)
    hourly = {h: tuple(mean(col) for col in zip(*points)) for h, points in profile.items()}
    effects = {g: tuple(sum(col) / (48 + len(points)) for col in zip(*points))
               for g, points in residuals.items()}
    return center, global_bias, coefficients, hourly, effects


def scored_hourly_rows(rows):
    return [r for r in rows if all(isinstance(r.get(k), (int, float)) and math.isfinite(r[k])
            for k in ("t_act", "rh_act", "t_sim", "rh_sim", "t_cl", "rh_cl", "t_out", "rh_out", "par_out"))
            and 0 <= r["rh_act"] <= 100]


def predictions(row, fit):
    center, global_bias, coefficients, profile, effects = fit
    ref_t, ref_ah = profile.get(key_hour(row), center)
    base_x = features(row)
    reg_t, reg_ah = (sum(a*b for a, b in zip(base_x, b)) for b in coefficients)
    # A Reference-only observation correction, not a revision to physical state.
    dt, dv = effects.get(shift_group(row), global_bias)
    t, _, vapor = values(row, "sim")
    corrected_t = t + max(-2, min(2, dt))
    corrected_v = max(0, min(ah(corrected_t, 100), vapor + max(-2, min(2, dv))))
    ref_ah = max(0, min(ah(ref_t, 100), ref_ah))
    reg_ah = max(0, min(ah(reg_t, 100), reg_ah))
    return {
       "reference_hour": (ref_t, relative(ref_t, ref_ah), ref_ah),
       "weather_actions_linear": (reg_t, relative(reg_t, reg_ah), reg_ah),
       "physical_replay": values(row, "sim"),
       "conditional_closed_loop": values(row, "cl"),
       "bounded_reference_residual": (corrected_t, relative(corrected_t, corrected_v), corrected_v),
    }


def summarize(triples):
    result = {}
    for model, errs in triples.items():
        result[model] = {
            metric: {"rmse": math.sqrt(mean(v*v for v in values)), "bias": mean(values), "n": len(values)}
            for metric, values in zip(METRICS, zip(*errs))
        }
    return result


def means(teams):
    if not teams:
        return {}
    return {model: {metric: mean(r[model][metric]["rmse"] for r in teams.values())
                    for metric in METRICS}
            for model in next(iter(teams.values()))}


def observed_plateaus(teams, ref_key, candidates):
    wanted = ("t_act", "rh_act", "co2_act", "par_act")
    ref = {slot(r["ts"]): r for r in teams[ref_key]["series"]}
    result = {}
    for key in candidates:
        acc = defaultdict(list)
        for row in teams[key]["series"]:
            r = ref.get(slot(row["ts"]))
            if r is None:
                continue
            for col in wanted:
                a, b = r.get(col), row.get(col)
                if a is None or b is None:
                    continue
                if col == "par_act" and min(a, b) <= 20 or col == "co2_act" and min(a,b) <= 425:
                    continue
                acc[col].append((a,b))
        result[key] = {
            k: {"matched": len(v), "exact_fraction": mean(a==b for a,b in v),
                "unique_min": min(len(set(x)) for x in zip(*v))}
            for k,v in acc.items() if v
        }
    return result


def terminal_resource_scores(teams, selected, key):
    notes = {
        "agc1": "daily resource records; check endpoint alignment and estimation",
        "agc2": "daily resource records; check endpoint alignment and estimation",
        "agc3_exp1": "pipe/lamp proxies, not verified independent meters",
        "agc3_exp2": "pipe/lamp proxies, not verified independent meters",
        "agc4": "interval heat and lighting energy telemetry; absolute normalization to endpoint",
    }
    result = {"observed_source_note": notes[key]}
    for kind in ("heat", "led"):
        for mode in ("sim", "cl"):
            obs_key, model_key = f"{kind}_act", f"{kind}_{mode}"
            matches = [(end[obs_key], end[model_key]) for team in selected
                       if (end := teams[team]["series"][-1]).get(obs_key, 0) > 0 and model_key in end]
            if not matches:
                continue
            total = sum(o for o,_ in matches)
            result[f"{kind}_{mode}"] = {"teams": len(matches),
                "cumulative_wape_pct": 100 * sum(abs(m-o) for o,m in matches) / total,
                "cumulative_bias_pct": 100 * sum(m-o for o,m in matches) / total}
    return result


def climate(path, key):
    raw = path.read_bytes()
    j = json.loads(raw)
    teams = j["teams"]
    ref = next(team for team in teams if "reference" in team)
    candidates = [t for t in teams if t != ref]
    overlap = observed_plateaus(teams, ref, candidates)
    excluded = REVIEW_EXCLUSIONS.get(key, {}).copy()
    # Independent safeguard on rounded published T and RH, no inference from
    # repeated zeros, bounded CO2 or a single tail channel.
    for team, diag in overlap.items():
        if all(diag.get(k, {}).get("matched", 0) >= 96
               and diag[k]["exact_fraction"] >= .80 and diag[k]["unique_min"] >= 10
               for k in ("t_act", "rh_act")):
            excluded.setdefault(team, "published T/RH repeated against Reference")
    fit = fit_reference(scored_hourly_rows(teams[ref]["series"]))
    pairs, extremes, hot_counts = {}, {}, {}
    for team in candidates:
        if team in excluded:
            continue
        errors, hot = defaultdict(list), defaultdict(list)
        for row in scored_hourly_rows(teams[team]["series"]):
            actual = values(row, "act")
            for model, guess in predictions(row, fit).items():
                e = tuple(a-b for a,b in zip(guess, actual))
                errors[model].append(e)
                if actual[0] >= 26:
                    hot[model].append(e)
        pairs[team] = summarize(errors)
        if hot:
            extremes[team] = summarize(hot)
            hot_counts[team] = len(next(iter(hot.values())))
    metrics = means(pairs)
    phys = metrics["physical_replay"]
    adj = metrics["bounded_reference_residual"]
    gate = (
        (adj["T_C"] <= phys["T_C"]*.95 and adj["AH_g_m3"] <= phys["AH_g_m3"]*1.01
         or adj["AH_g_m3"] <= phys["AH_g_m3"]*.95 and adj["T_C"] <= phys["T_C"]*1.01)
        and adj["RH_pp"] <= phys["RH_pp"] + .25
        and all(r["bounded_reference_residual"]["T_C"]["rmse"] <=
                r["physical_replay"]["T_C"]["rmse"] + .20 for r in pairs.values())
    )
    saved = {}
    for mode in ("rmse_full", "rmse_cl"):
        saved[mode] = {metric: mean(teams[k][mode][metric] for k in pairs)
                       for metric in ("t","rh","par","co2")
                       if metric != "par" or j["meta"].get("has_par",True)}
    return {
        "published_sha256": hashlib.sha256(raw).hexdigest(), "reference": ref,
        "excluded": excluded, "overlap_with_reference": overlap, "covered_teams": len(pairs),
        "matched_hourly_rows": sum(v["physical_replay"]["T_C"]["n"] for v in pairs.values()),
        "mean_equal_team_rmse": metrics, "native_published_rmse_not_same_support": saved,
        "per_team": pairs, "hot_threshold_C": 26, "hot_points_per_team": hot_counts,
        "hot_per_team": extremes, "bounded_residual_engineering_gate": gate,
        "terminal_resource": terminal_resource_scores(teams, pairs, key),
    }


def historical_rolling(path, excluded, expected):
    """Re-score archived forecasts on common support; never refit from final truths."""
    bins = defaultdict(lambda: defaultdict(list))
    expected = {s.casefold() for s in expected}
    excluded = {s.casefold() for s in excluded}
    with path.open(newline="",encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            team = r["team"].casefold()
            if team not in expected or team in excluded:
                continue
            h = int(r["h"])
            t, a, b = (float(r[k]) for k in ("actual","persistence","previous_day"))
            phys = float(r["model"])
            bins[h][team].append((a-t,b-t,.5*(a+b)-t,phys-t,float(r["oracle_weather"])-t,
                                  .5*phys + .25*(a+b) - t))
    return {
       str(h): {"origins": sum(map(len,ts.values())), "teams": len(ts),
               "T_rmse_equal_teams": {k: mean(math.sqrt(mean(e[i]*e[i] for e in seq)) for seq in ts.values())
                 for i,k in enumerate(("persistence","previous_day","equal_blend",
                                        "mechanistic_repeated_inputs","oracle_real_future_weather", "half_physics_half_naive_blend"))}}
       for h,ts in sorted(bins.items())
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    args = parser.parse_args()
    if args.output and args.output.resolve().is_relative_to(ROOT / "docs" / "site"):
        parser.error("Evaluation outputs cannot replace the published site")
    j = {"protocol": {
            "conditional_replay": "same timestamp and rooms, full Reference-only fit; contemporaneous weather and realized actions; not a forecast",
            "strict_exclusions": "raw audit flags plus >=80% exact published variable T and RH overlap with Reference",
            "physical_rolling": "ARCHIVED rolling windows using repeated prior-day weather/actions, shared priors may be derived later (not verified forecast-vintage); oracle separately",
            "observation_candidate": "bounded Reference-only residual recalibration; no changes to state or energy",
         }, "editions": {}}
    for key,name in FILES.items():
        r = climate(VENDOR/name,key)
        r["archive_rolling"] = historical_rolling(REPORTS/"agc_progress"/f"rolling_{key}.csv",
                                                  r["excluded"],r["per_team"])
        j["editions"][key] = r
        print(key,r["covered_teams"],r["matched_hourly_rows"],
              {m: {k:round(v,2) for k,v in q.items()} for m,q in r["mean_equal_team_rmse"].items()},
              "gated candidate:",r["bounded_residual_engineering_gate"],flush=True)
    if args.output:
        args.output.write_text(json.dumps(j,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()
