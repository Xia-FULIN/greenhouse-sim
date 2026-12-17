"""Current mechanistic model vs same-origin forecast baselines in all AGC campaigns.

No future measured climate, weather or actions are fed to the rollout. The
model is frozen as of this audit; its priors are historical-vintage unverified,
so this is a modern retrospective replay, not an as-issued weather forecast.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from copy import deepcopy
from dataclasses import replace
import json
import math
from pathlib import Path
from statistics import mean

from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics.agc_time import slot
from greenhouse_digital_twin.physics.universal_microclimate import EDITION_HARDWARE_SPECS, UniversalMicroclimateSimulator
from tools.agc_cross_edition_scorecard import ROOT, REVIEW_EXCLUSIONS
from tools.agc_rolling import DATA

HOURS = (1, 6, 12, 24, 48)
STEPS_DAY = 288
MAX = max(HOURS) * 12
MODES = ("persistence", "yesterday_same_clock", "simple_half_blend",
         "repeated_realized_actions", "repeated_setpoints_IISI", "fixed_half_physics_blend")
VARIABLES = ("T_C", "RH_pp")


def repeat_known_day(history, initial, steps=MAX):
    """Future driver rows copy only earlier known weather/action history."""
    origin = slot(initial.ts)
    if len(history) != STEPS_DAY or [slot(r.ts) for r in history] != list(range(origin-287, origin+1)):
        raise ValueError("Forecast needs an aligned, contiguous past 24 h")
    for j in range(steps):
        r = history[j % STEPS_DAY]
        yield replace(r, ts=f"d{(origin + j + 1) / 288:.9f}", t_air=initial.t_air,
                      rh_air=initial.rh_air, par_in=None, co2_air=None, imputed=True,
                      density=initial.density)


def reset_strict_grid(rows):
    """Discard ambiguous duplicate time slots; never invent scored rows."""
    counts = Counter(slot(r.ts) for r in rows)
    return sorted((r for r in rows if counts[slot(r.ts)] == 1), key=lambda r: slot(r.ts)), sum(n-1 for n in counts.values())


def evaluate(rows, hw, crop, stride):
    rows, duplicates = reset_strict_grid(rows)
    ticks = [slot(r.ts) for r in rows]
    origins = {
        i for i in range(STEPS_DAY-1, len(rows)-MAX)
        if (ticks[i] - ticks[0]) % stride == (STEPS_DAY-1) % stride
        and ticks[i+MAX] - ticks[i-STEPS_DAY+1] == MAX + STEPS_DAY-1
        and not rows[i].imputed
        and not any(rows[i+h*12].imputed or rows[i+h*12-288*((h+23)//24)].imputed for h in HOURS)
    }
    if not origins:
        raise ValueError("No contiguous observed origins matching protocol")
    snapshots = {}

    def simulator():
        return UniversalMicroclimateSimulator(EDITION_HARDWARE_SPECS[hw], create_crop_model(crop))

    def capture(i, plant, mass, adj):
        if i in origins:
            snapshots[i] = (deepcopy(plant), mass, adj)

    # Resulting snapshots contain only state propagated through earlier recorded
    # decisions. At each forecast origin we re-anchor air to observed T/RH.
    simulator().run(rows[:max(origins)+1], on_state=capture)
    errors = defaultdict(lambda: defaultdict(list))
    for i in sorted(origins):
        observed = rows[i]
        driver = list(repeat_known_day(rows[i-287:i+1], observed))
        t_realized, t_control = [], []
        for mode, buf in ((False,t_realized),(True,t_control)):
            simulator().run(driver, closed_loop=mode, initial=observed,
                            age_steps=ticks[i]-ticks[0]+1, resume=deepcopy(snapshots[i]), trace=buf)
        for h in HOURS:
            j = h*12
            actual = rows[i+j]
            prev = rows[i+j-288*((h+23)//24)]
            pers = (observed.t_air, observed.rh_air)
            day = (prev.t_air, prev.rh_air)
            naive = tuple(.5*(x+y) for x,y in zip(pers,day))
            physics = t_realized[j-1][:2]
            iisi = t_control[j-1][:2]
            blend = tuple(.5*(a+b) for a,b in zip(naive,physics))
            for model,x in zip(MODES,(pers,day,naive,physics,iisi,blend)):
                errors[h][model].append((x[0]-actual.t_air,x[1]-actual.rh_air))
    return {"origins":len(origins), "conflicting_or_duplicate_rows":duplicates,
            "scores": {str(h): {k:{v:{"rmse": math.sqrt(mean(d*d for d in q)), "bias":mean(q)}
                                   for v,q in zip(VARIABLES,zip(*samples))}
                                for k,samples in m.items()} for h,m in errors.items()}}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--edition", choices=tuple(DATA), action="append")
    ap.add_argument("--output", type=Path)
    ap.add_argument("--stride-hours", type=int, default=30)
    args = ap.parse_args()
    if args.stride_hours < 6:
        ap.error("Use stride >=6 hours; neighboring outcomes are highly dependent")
    if args.output and args.output.resolve().is_relative_to(ROOT/"docs"/"site"):
        ap.error("Cannot overwrite production artifacts")
    j = {"protocol": {"horizons_h":HOURS,"stride_h":args.stride_hours,
                      "availability":"zero assumed local workbook logging delay; no future actual weather/actions observed",
                      "priors":"frozen current physical constants, historic-vintage unverified; no local fitting in this benchmark",
                      "support":"same 24h historical / 48h run windows; scored observations not imputed at origins or at baselines"},
         "editions":{}}
    for key in args.edition or DATA:
        hw,crop,load = DATA[key]
        kw = {"causal":True} if key in ("agc2","agc3_exp1","agc3_exp2") else {}
        if key.startswith("agc3"):
            kw.update(led_input="logged_command",align_clock=True)
        print(f"Loading {key} ...",flush=True)
        rows = load(**kw)
        selected = {team: evaluate(seq,hw,crop,args.stride_hours*12) for team,(seq,_) in rows.items()
                    if "reference" not in team.casefold() and team.casefold() not in REVIEW_EXCLUSIONS.get(key,{})}
        aggregate = {str(h): {m:{v:mean(q["scores"][str(h)][m][v]["rmse"] for q in selected.values())
                             for v in VARIABLES} for m in MODES} for h in HOURS}
        j["editions"][key] = {"teams":selected,"equal_team_rmse":aggregate}
        print(key,"origins",sum(q["origins"] for q in selected.values()), {h:{m:round(v["T_C"],2) for m,v in sc.items()} for h,sc in aggregate.items()},flush=True)
        if args.output:
            args.output.write_text(json.dumps(j,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()
