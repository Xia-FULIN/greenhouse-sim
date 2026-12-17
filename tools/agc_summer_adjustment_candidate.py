"""Read-only AGC3 season-specific B experiment; run from repo root.

python -B "$env:TEMP\agc3_summer_B_forecast.py" --output "$env:TEMP\agc3_summer_B_forecast.json"
Uses only the standard 30 h forecast protocol's reported predictions and known
driver features. Summer split, bases and bounds were set before any scores.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from copy import deepcopy
from datetime import datetime, timedelta
import hashlib
import json
import math
from pathlib import Path
from statistics import mean
import sys

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT))
from tools.agc_cross_edition_scorecard import ah, relative
from tools.agc_four_physics_forecast import (
    DATA, HOURS, MAX, STEPS_DAY, REVIEW_EXCLUSIONS, MODES,
    EDITION_HARDWARE_SPECS, UniversalMicroclimateSimulator, create_crop_model,
    repeat_known_day, reset_strict_grid, slot,
)

STRIDE = 360
SUMMER, WINTER = "agc3_exp2", "agc3_exp1"
VARIABLES = ("T_C", "RH_pp", "AH_g_m3")
MODELS = (*MODES, "B")
W_M2 = 350.0


def clamp(v, low, high):
    return max(low, min(v, high))


def wall(slot_value):
    return (datetime(1899, 12, 30) + timedelta(minutes=slot_value*5)).isoformat(
        sep=" ", timespec="minutes")


def load_campaign(key):
    hw, crop, loader = DATA[key]
    kwargs = {"causal": True} if key in ("agc2", SUMMER, WINTER) else {}
    if key.startswith("agc3"):
        kwargs.update(led_input="logged_command", align_clock=True)
    return hw, crop, loader(**kwargs)


def forecast(rows, hw, crop):
    """Keep all standard origins; apply campaign selection outside this function."""
    rows, duplicates = reset_strict_grid(rows)
    ticks = [slot(r.ts) for r in rows]
    origins = {
        i for i in range(STEPS_DAY-1, len(rows)-MAX)
        if (ticks[i] - ticks[0]) % STRIDE == (STEPS_DAY-1) % STRIDE
        and ticks[i+MAX] - ticks[i-STEPS_DAY+1] == MAX + STEPS_DAY-1
        and not rows[i].imputed
        and not any(rows[i+h*12].imputed or rows[i+h*12-288*((h+23)//24)].imputed for h in HOURS)
    }
    if not origins:
        raise ValueError("No contiguous observed origins matching standard protocol")
    snapshots = {}

    def simulator():
        return UniversalMicroclimateSimulator(EDITION_HARDWARE_SPECS[hw], create_crop_model(crop))

    def capture(i, plant, mass, adj):
        if i in origins:
            snapshots[i] = (deepcopy(plant), mass, adj)

    simulator().run(rows[:max(origins)+1], on_state=capture)
    points = []
    for i in sorted(origins):
        obs = rows[i]
        driver = list(repeat_known_day(rows[i-287:i+1], obs))
        realized, closed = [], []
        for mode, trace in ((False, realized), (True, closed)):
            simulator().run(driver, closed_loop=mode, initial=obs,
                            age_steps=ticks[i]-ticks[0]+1,
                            resume=deepcopy(snapshots[i]), trace=trace)
        for h in HOURS:
            j = h*12
            actual = rows[i+j]
            prev = rows[i+j-288*((h+23)//24)]
            persistence = (obs.t_air, obs.rh_air)
            yesterday = (prev.t_air, prev.rh_air)
            simple = tuple(.5*(x+y) for x,y in zip(persistence, yesterday))
            base = realized[j-1][:2]
            hybrid = tuple(.5*(x+y) for x,y in zip(simple, base))
            # Not actual future radiation: all twelve inputs are repeated history.
            rad = mean(r.rad for r in driver[j-12:j])
            points.append(dict(h=h, origin_slot=ticks[i], target_slot=ticks[i+j],
                               actual=(actual.t_air, actual.rh_air), actual_rad=actual.rad,
                               forecast_rad=rad, base=base,
                               pred=dict(zip(MODES, (persistence, yesterday, simple,
                                                     base, closed[j-1][:2], hybrid)))))
    return points, (ticks[0], ticks[-1]), duplicates


def science_basis(p):
    sun = clamp(p["forecast_rad"] / W_M2, 0.0, 1.0)
    ramp = -math.expm1(-p["h"] / 3.0)
    return ramp*sun, ramp*(1.0-.75*sun)


def fit(reference, cutoff):
    # Use only matured 24 h labels, from Reference alone. Each fit is one bounded
    # least-squares projection without an intercept/tuning/search.
    eligible = [p for p in reference if p["h"] == 24 and p["target_slot"] < cutoff]
    if not eligible:
        raise ValueError("No chronologically eligible training labels")
    numer = [0.0, 0.0]
    denom = [0.0, 0.0]
    for p in eligible:
        t, rh = p["actual"]
        bt, brh = p["base"]
        dy = (t - bt, ah(t, rh) - ah(bt, brh))
        for k, (weight, residual) in enumerate(zip(science_basis(p), dy)):
            numer[k] += weight*residual
            denom[k] += weight*weight
    raw = [n/d for n, d in zip(numer, denom)]
    return dict(n=len(eligible), beta_T=clamp(raw[0], -4.0, 4.0),
                beta_AH=clamp(raw[1], -3.0, 3.0), no_clip_betas=raw,
                first_origin_slot=eligible[0]["origin_slot"],
                last_target_slot=eligible[-1]["target_slot"])


def correct(p, coef):
    t, rh = p["base"]
    wt, wa = science_basis(p)
    new_t = t + wt*coef["beta_T"]
    new_ah = ah(t, rh) + wa*coef["beta_AH"]
    return (new_t, relative(new_t, new_ah))


def v3(t, rh):
    return t, rh, ah(t, rh)


def metrics(residual_list):
    return {m: {"rmse": math.sqrt(mean(x*x for x in z)),
                "bias": mean(z), "mae": mean(abs(x) for x in z)}
            for m,z in zip(VARIABLES, zip(*residual_list))}


def scores(points, selector=lambda p: True):
    by_h_team = defaultdict(lambda: defaultdict(list))
    for p in points:
        if selector(p):
            by_h_team[p["h"]][p["team"]].append(p)
    out = {}
    for h, teams in sorted(by_h_team.items()):
        team_scores = {}
        errors = defaultdict(list)
        for team, points in teams.items():
            e = defaultdict(list)
            for p in points:
                pred = dict(p["pred"], B=p["B"])
                for k in MODELS:
                    delta = [a-z for a,z in zip(v3(*pred[k]),v3(*p["actual"]))]
                    e[k].append(delta)
                    errors[k].append(delta)
            team_scores[team] = {"n":len(points), "stats":{k:metrics(v) for k,v in e.items()}}
        out[str(h)] = {
            "n":sum(t["n"] for t in team_scores.values()), "teams":team_scores,
            "pooled":{m:metrics(e) for m,e in errors.items()},
            "equal_team":{
                m:{v:{metric:mean(d["stats"][m][v][metric] for d in team_scores.values())
                      for metric in ("rmse","bias","mae")} for v in VARIABLES} for m in MODELS
            },
        }
    return out


def dump_points(points):
    return [dict(campaign=p["campaign"], team=p["team"], origin_slot=p["origin_slot"],
                 target_slot=p["target_slot"], actual=p["actual"], base=p["base"], B=p["B"],
                 simple=p["pred"]["simple_half_blend"], persistence=p["pred"]["persistence"],
                 yesterday=p["pred"]["yesterday_same_clock"], actual_rad=p["actual_rad"],
                 forecast_rad=p["forecast_rad"], split=p["split"], B_active=p["B_active"],
                 B_forced_winter=p.get("B_forced_winter"))
            for p in points if p["h"] == 24]


def validate_standard(edition, dataset, published):
    """All rows must reproduce signed metrics/pooled support of the original script."""
    report = published["editions"].get(edition, {}).get("teams", {})
    if not report:
        return None
    if set(report) != {p["team"] for p in dataset}:
        raise AssertionError((edition, set(report), {p["team"] for p in dataset}))
    full = scores([dict(p, B=p["base"]) for p in dataset])
    dmax = 0.0
    n_checked = 0
    for team, r in report.items():
        for hour, h in full.items():
            assert r["origins"] == h["teams"][team]["n"]
            m = h["teams"][team]["stats"]
            for mode in MODES:
                for v in ("T_C","RH_pp"):
                    for k in ("rmse","bias"):
                        delta = abs(m[mode][v][k] - r["scores"][hour][mode][v][k])
                        dmax = max(dmax, delta)
                        n_checked += 1
    if dmax > 1e-9:
        raise AssertionError((edition, "standard reproduction changed", dmax))
    return dict(n_metric_cells=n_checked, max_abs_metric_delta=dmax)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--all-campaigns", action="store_true",
                   help="Include base-disabled comparisons for other crops as well.")
    args = p.parse_args()
    if args.output.resolve().is_relative_to(ROOT):
        p.error("Research experiment is forbidden from writing within repository")
    hash_paths = [Path(__file__), ROOT/"tools/agc_four_physics_forecast.py",
                  ROOT/"tools/benchmark_four_editions.py",
                  ROOT/"greenhouse_digital_twin/physics/universal_microclimate.py"]
    hashes = {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in hash_paths}
    published_file = ROOT/"docs/reports/AGC_ALL_PHYSICS_FORECAST_20261217.json"
    published = json.loads(published_file.read_text(encoding="utf-8-sig")) if published_file.exists() else {}
    out = {"protocol": {
        "horizons_h": HOURS, "stride_hours": STRIDE//12,
        "primary_support": "standard 30h grid with contiguous past 24h and future 48h; "
                           "known repeated drivers, no future actual features. Summer Reference only fits "
                           "24h rows with target_slot<cutoff, cutoff at 2/3 Reference time-span; test "
                           "strict four summer teams only with origin_slot>=cutoff. Morning/evening windows are retained.",
        "model": "Two bound applied only to reported states, not heat/vapor fluxes: "
                 "R=clip(mean last hour repeated-driver solar/350,0,1); decay=1-exp(-h/3); "
                 "T += decay*R*beta_T (|beta|<=4C); AH += decay*(1-.75R)*beta_AH (|beta|<=3g/m3); "
                 "RH from revised T and AH, 0-100 percent clipping",
        "scope": "Primary scored support late Summer; B disabled and equals original mechanism in all "
                 "other campaigns. Summer early origins unscored by primary B (B=null). "
                 "Forced Winter is reverse-transfer stress only, not deployment.",
        "simple_baseline": "fixed 50/50 same-hour yesterday and persistence; no per-metric selection",
        "secondary_rolling": "diagnostic only; summer test teams never fit. Refit 2 coefficients from all "
                             "ended 24h Summer Reference labels at current origin, with >=8 matured labels. "
                             "Not an independent annual replication; train/test teams share external weather.",
        "strata": "24h actual exterior rad at endpoint: strong>=350 W/m2; dark<5; "
                  "these evaluation-only labels do not enter prediction",
        "slot_units": "integer 5min intervals since Excel 1899-12-30",
        "known_limit": "No historical forecast archives/issue timestamps or independent seasonal site. "
                       "Zero assumed telemetry delay. Reference hardware (lower LED cap) and controls differ; "
                       "no proof of causal or portable correction, no summer-only new physical law.",
        "sha256": hashes,
    }, "per_origin_24h": [], "reproduction": {}}
    keys = (SUMMER, WINTER, "agc1","agc2","agc4") if args.all_campaigns else (SUMMER, WINTER)
    for key in keys:
        hw, crop, all_rows = load_campaign(key)
        subset = []
        if key == SUMMER:
            refs = [name for name in all_rows if "reference" in name.casefold()]
            if len(refs) != 1:
                raise AssertionError(refs)
            reference, (first,last), _ = forecast(all_rows[refs[0]][0], hw, crop)
            cutoff = first + (last-first)*2//3
            frozen = fit(reference, cutoff)
            out["protocol"]["cutoff_slot"] = cutoff
            out["protocol"]["cutoff_wall_time"] = wall(cutoff)
            out["protocol"]["reference_bounds"] = [wall(first),wall(last)]
            out["protocol"]["training_team"] = refs[0]
            out["protocol"]["frozen_fit"] = frozen
            out["protocol"]["train_last_target_wall_time"] = wall(frozen["last_target_slot"])
            print("Locked Reference fit:", frozen, "cutoff", wall(cutoff), flush=True)
        for team, (rows, _) in all_rows.items():
            if "reference" in team.casefold() or team.casefold() in REVIEW_EXCLUSIONS.get(key,{}):
                continue
            points, _, _ = forecast(rows, hw, crop)
            for point in points:
                point.update(campaign=key,team=team)
            subset.extend(points)
        if not subset:
            raise ValueError(key)
        if published:
            out["reproduction"][key] = validate_standard(key, subset, published)
        if key == SUMMER:
            primary = []
            rolling = []
            for row in subset:
                after_cut = row["origin_slot"] >= cutoff
                row.update(B=correct(row, frozen) if after_cut else None, B_active=after_cut,
                           split="summer_primary_strict" if after_cut else "summer_early_not_primary")
                if after_cut:
                    primary.append(row)
                n_matured = sum(r["h"]==24 and r["target_slot"] < row["origin_slot"] for r in reference)
                if n_matured >= 8:
                    coef = fit(reference,row["origin_slot"])
                    rolling.append(dict(row,B=correct(row,coef)))
            out["primary_summer"] = scores(primary)
            out["primary_summer_strong_rad_24h"] = scores(primary, lambda r: r["h"]==24 and r["actual_rad"]>=W_M2)
            out["primary_summer_dark_24h"] = scores(primary, lambda r: r["h"]==24 and r["actual_rad"]<5.0)
            out["secondary_summer_rolling"] = scores(rolling)
            spans = {team:[wall(min(r["origin_slot"] for r in primary if r["team"] == team)),
                           wall(max(r["target_slot"] for r in primary if r["team"] == team and r["h"]==24))]
                     for team in sorted({r["team"] for r in primary})}
            out["primary_test_team_spans"] = spans
        else:
            for row in subset:
                row.update(B=row["base"], B_active=False, split="not_summer_disabled")
            out.setdefault("B_disabled",{})[key] = scores(subset)
            if key == WINTER:
                for row in subset:
                    row["B_forced_winter"] = correct(row, frozen)
                out["secondary_winter_forced"] = scores([dict(r, B=r["B_forced_winter"]) for r in subset])
        out["per_origin_24h"].extend(dump_points(subset))
        print(key, "full standard origins", len(subset)//len(HOURS), flush=True)
        args.output.write_text(json.dumps(out, indent=2, ensure_ascii=False, allow_nan=False)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()

