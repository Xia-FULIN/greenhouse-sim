"""Independent paired rescore of AGC causal floor-heat initialization (not fitting).

python -B -m tools.agc_causal_heat_store_robustness --output docs/reports/AGC_CAUSAL_HEAT_STORE_ROBUSTNESS_20261217.json
Reproduce every published aggregate, then resample fixed calendar blocks.
No external observations or production changes. Requires local AGC workbooks.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import date, timedelta
from hashlib import sha256
import inspect
import json
from pathlib import Path

import numpy as np

from greenhouse_digital_twin.physics import universal_microclimate as core
from tools import agc_causal_heat_store_init as study
from tools import agc_vent_floor_sensitivity as gate
from tools.agc_cross_edition_scorecard import REVIEW_EXCLUSIONS
from tools.agc_four_physics_forecast import DATA, reset_strict_grid
from tools.agc_measured_forcing_replay import eligible

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "docs/reports"
COHORTS = ("agc3_exp2", "agc3_exp1", "pretrial", "agc4")
BASES = ("replay", "forecast")
NATIVE = ("replay", "forecast_repeated")
WARMUP = ("replay_warmup", "forecast_warmup")
VAR = ("T", "RH", "AH")
N = 8000
SEED = 184621
EXCEL_ZERO = date(1899, 12, 30)

def dump(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf8")

def campaign(name):
    if name == "agc4":
        hw, crop, loader = DATA[name]
        points = []
        for team, (raw, _) in loader().items():
            if "reference" in team.casefold() or team.casefold() in REVIEW_EXCLUSIONS.get(name, {}):
                continue
            rows, _ = reset_strict_grid(raw)
            ticks, idx = eligible(rows)
            if not idx:
                continue
            sub = study.one_team(rows, idx, lambda i: ticks[i]-ticks[0],
                                 core.EDITION_HARDWARE_SPECS[hw], crop)
            points.extend(dict(p, team=team) for p in sub)
            print(name, team, len(idx), flush=True)
        return points, None
    old = gate.one_team
    try:
        gate.one_team = study.one_team
        if name == "pretrial":
            p = ROOT / "challenge documents/ClimateTimeseries.xlsx"
            return gate.pretrial(*study.grid(p)), {"climate_workbook_sha256": sha256(p.read_bytes()).hexdigest()}
        return gate.agc3(name)
    finally:
        gate.one_team = old

def iso(day):
    return (EXCEL_ZERO+timedelta(days=int(day))).isoformat()

def assess_published(cohort, horizon, stratum, points, published):
    expected = published[cohort][str(horizon)][stratum]
    got = {"n": len(points), "metrics": study.metrics(points)}
    if got != expected:
        raise AssertionError(f"Original {cohort}/{horizon}/{stratum} summary did not reproduce: {got!r}")

def group_index(keys):
    groups = defaultdict(list)
    for i, key in enumerate(keys):
        groups[key].append(i)
    return dict(sorted(groups.items()))

def error_array(points, labels, actual):
    return (np.array([[p[label] for p in points] for label in labels], dtype=float).transpose(1, 0, 2)
            - actual[:, None, :])

def rounded(x):
    return x.round(7).tolist()

def delta(sums, count):
    vals = np.sqrt(sums / np.asarray(count)[..., None, None, None])
    return vals[..., 1, :] - vals[..., 0, :]

def cluster_band(e2, groups, seed, *, loo=False):
    """Resample whole issue-date blocks, weighting each paired point equally."""
    keys = list(groups)
    count = np.array([len(groups[x]) for x in keys])
    ss = np.stack([e2[groups[x]].sum(axis=0) for x in keys])
    g = len(keys)
    info = {"n_clusters": g, "origin_count_per_cluster_range": [int(count.min()), int(count.max())]}
    if loo and g > 1:
        variances = delta(ss.sum(axis=0) - ss, count.sum() - count)
        info["leave_one_out_max_delta"] = rounded(variances.max(axis=0))
        info["leave_one_out_min_delta"] = rounded(variances.min(axis=0))
        info["change_sign_when_dropping_one_cluster_counts"] = np.sum(
            np.sign(delta(ss.sum(axis=0), count.sum())) != np.sign(variances), axis=0).tolist()
    if g >= 3:
        draw = np.random.default_rng(seed).multinomial(g, [1/g]*g, size=N)
        weighted = (draw @ ss.reshape(g, -1)).reshape(N, *ss.shape[1:])
        diffs = delta(weighted, draw @ count)
        info["percentile_95"] = [rounded(a) for a in np.quantile(diffs, [0.025, 0.975], axis=0)]
        info["bootstrap_fraction_delta_below_zero"] = rounded((diffs < 0).mean(axis=0))
    return info

def describe(points, *, blocks=True):
    actual = np.array([p["actual"] for p in points], dtype=float)
    e = np.stack([error_array(points, labels, actual) for labels in zip(NATIVE, WARMUP)], axis=1)
    e2 = e**2
    simple = error_array(points, ("persistence", "yesterday"), actual)
    days = [p["origin"]//288 for p in points]
    dd = {
        "n": len(points),
        "n_dates": len(set(days)),
        "first_issue_date": iso(min(days)),
        "last_issue_date": iso(max(days)),
        "rmse": rounded(np.sqrt(e2.mean(axis=0))),
        "rmse_delta_warmup_minus_original": rounded(delta(e2.sum(axis=0), len(points))),
        "bias": rounded(e.mean(axis=0)),
        "simple_rmse": rounded(np.sqrt((simple**2).mean(axis=0))),
        "fraction_individual_absolute_error_strictly_smaller": rounded((e2[:, :, 1, :] < e2[:, :, 0, :]).mean(axis=0)),
    }
    if blocks:
        dd["date_blocks"] = cluster_band(e2, group_index(days), SEED, loo=True)
        dd["monday_calendar_week_blocks"] = cluster_band(
            e2, group_index([(d - 2) // 7 for d in days]), SEED + 1, loo=True)
    return dd

def scan(points, name, published):
    strata = (
        ("all", lambda x: True),
        ("dark", lambda x: x["aligned_rad"] < 5),
        ("bright", lambda x: x["aligned_rad"] >= 350),
    )
    out = {"by_horizon_and_slice": {}, "portability_24h": {}}
    for h in (1, 6, 24):
        hh = [q for q in points if q["h"] == h]
        unique = {(q["team"], q["origin"], q["target"]) for q in hh}
        if len(unique) != len(hh) or any(q["target"]-q["origin"]!=h*12 for q in hh):
            raise AssertionError("Duplicate or non-continuous paired points")
        out["by_horizon_and_slice"][str(h)] = results = {}
        for label, predicate in strata:
            cur = [q for q in hh if predicate(q)]
            if cur:
                assess_published(name, h, label, cur, published)
                results[label] = describe(cur)
        print(name, h, len(hh), "T delta [replay, forecast]",
              [q[0] for q in results["all"]["rmse_delta_warmup_minus_original"]], flush=True)
        if h != 24:
            continue
        ports = out["portability_24h"]
        teams = sorted({q["team"] for q in hh})
        ports["each_team"] = {t: describe([p for p in hh if p["team"]==t], blocks=False) for t in teams}
        ports["all_except_team"] = {t: describe([p for p in hh if p["team"]!=t], blocks=False)
                                    for t in teams if len(teams)>1}
        dates = sorted({q["origin"]//288 for q in hh})
        k = dates[len(dates)//2]
        ports["earlier_dates"] = describe([p for p in hh if p["origin"]//288<k])
        ports["later_dates"] = describe([p for p in hh if p["origin"]//288>=k])
        mass = np.asarray([p["mass_delta"] for p in hh], dtype=float)
        ports["mass_warmup_minus_original_C_quantiles_0_25_50_75_100"] = rounded(np.quantile(mass, [0,.25,.5,.75,1]))
    return out

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--only", choices=COHORTS, action="append")
    parser.add_argument("--per-origin", type=Path, help="Optional paired traces for separate reproducibility audit")
    args = parser.parse_args()
    predicted = {}
    source_files = ("AGC_CAUSAL_HEAT_STORE_INIT_20261217.json", "AGC4_CAUSAL_HEAT_STORE_INIT_20261217.json")
    for file in source_files:
        predicted.update(json.loads((REPORTS/file).read_text(encoding="utf8"))["campaigns"])
    result = {"design": {
        "methods_array": list(BASES), "methods_labels": {"replay":"actual recorded future inputs (conditional playback, not forecast)",
            "forecast":"repeat observed prior day's weather and actions only (date-past baseline, not live weather forecast)"},
        "variant_array": ["original", "causal_warmup"],
        "response_array": list(VAR),
        "simple_comparator_array": ["persistence", "yesterday"],
        "units": ["degC", "percentage points RH", "g/m3 AH reconstructed from reported T/RH"],
        "delta_definition": "RMSE(candidate) minus RMSE(original); negative is lower error.",
        "same_data": "All published paired supports and original 6-way mean metrics reproduced exactly at six decimal places for all available horizons and target radiation slices.",
        "same_protocol": "Causal thermal warmup helper used without change, no parameter fitting, no perturbation to production. No data collection. The only direct observation substitution is the air-to-floor warmup exchange. Coupling can change the simulated crop state carried into rollout as well as floor state.",
        "bootstrap": "Fixed pairs, case/date-clustered resampling (all compartments and all origins with the same campaign calendar issue date together), 8000 replicates equally resampling represented clusters with replacement, weighted by original paired-point count. Fixed Monday-start 7-calendar-day blocks for autocorrelation/overlapping-window sensitivity. Range and point statistics are descriptive on the reused data only; omitted bands for fewer than 3 represented blocks; small/serial clusters or multiple slices preclude formal inferential claim. Time-split cuts before the median represented issue date. Single facility, four cohorts, not four independent locations or all AGC editions.",
        "persistence_note": "At 24 hours yesterday and persistence are identical by construction. Simple comparison is descriptive, not thresholded.",
        "seed": SEED, "replicates": N,
        "core_sha256": sha256(Path(inspect.getsourcefile(core)).read_bytes()).hexdigest(),
        "treatment_sha256": sha256(Path(inspect.getsourcefile(study)).read_bytes()).hexdigest(),
        "published_reports_sha256": {k: sha256((REPORTS/k).read_bytes()).hexdigest() for k in source_files},
    }, "campaigns": {}}
    raw_path = args.per_origin
    raw = {}
    for name in args.only or COHORTS:
        points, provenance = campaign(name)
        data = scan(points, name, predicted)
        data["provenance"] = provenance
        data["published_summary_reproduced"] = True
        result["campaigns"][name] = data
        if raw_path is not None:
            raw[name] = sorted(points, key=lambda p:(p["h"], p["origin"], p["team"]))
            dump(raw_path, raw)
        dump(args.output, result)

if __name__ == "__main__":
    main()
