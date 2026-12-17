"""AGC3 summer: paired density replay with SHA-verified outdoor weather; no fitting."""
from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import replace
import json
from math import sqrt
from pathlib import Path
from statistics import mean

from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics.agc_time import slot
from greenhouse_digital_twin.physics.universal_microclimate import (
    EDITION_HARDWARE_SPECS, UniversalMicroclimateSimulator,
)
from tools.agc3_weather_calendar_replay import WEATHER_WORKBOOKS
from tools.agc3_weather_timing_gate import RELEASE, SUMMER, SUMMER_V1_SHA256, load_agc3_weather, wall
from tools.agc_cross_edition_scorecard import REVIEW_EXCLUSIONS, ROOT
from tools.agc_four_physics_forecast import DATA, reset_strict_grid
from tools.agc_measured_forcing_replay import by_variable, eligible, measured_forcing, rollout

LABELS = ("T_C", "RH_pp", "AH_gm3")
HOURS = (1, 6, 24)
MODES = ("origin_held", "recorded_spacing", "constant_25", "yesterday")


def score(points):
    out = {}
    for mode in MODES:
        metrics = {}
        for j, label in enumerate(LABELS):
            errors = [by_variable(p[mode])[j] - by_variable(p["actual"])[j] for p in points]
            metrics[label] = dict(rmse=sqrt(mean(x*x for x in errors)), bias=mean(errors))
        out[mode] = metrics
    return dict(
        n=len(points),
        spacing_windows=sum(p["changed_steps"] > 0 for p in points),
        avg_diff_recorded_minus_held={
            k: mean(by_variable(p["recorded_spacing"])[j]-by_variable(p["origin_held"])[j] for p in points)
            for j,k in enumerate(LABELS)
        },
        scores=out,
    )


def team_records(rows, hw, crop, raw, aligned):
    rows, _ = reset_strict_grid(rows)
    ticks, ids = eligible(rows)
    ids = [i for i in ids if all(aligned.get(ticks[i]+j) is not None for j in range(1,289))]
    assert ids
    first = min(raw.raw_records)
    def corrected(r):
        match = aligned.get(r.ts)
        if match is None:
            if slot(r.ts)+aligned.shift_slots >= first:
                raise ValueError(f"No aligned weather inside coverage at {r.ts}")
            return r
        return replace(r, **match.fields())
    base = [corrected(r) for r in rows]
    const = [replace(r, density=25.) for r in base]
    make = lambda: UniversalMicroclimateSimulator(EDITION_HARDWARE_SPECS[hw], create_crop_model(crop))
    chosen=set(ids)
    def captures(series):
        snapshots={}
        def capture(i,plant,mass,adj):
            if i in chosen:
                snapshots[i]=(deepcopy(plant),mass,adj)
        make().run(series[:max(ids)+1], on_state=capture)
        return snapshots
    actual_snap = captures(base)
    constant_snap = captures(const)
    pts=[]
    for i in ids:
        origin=rows[i]
        fut=base[i+1:i+289]
        age=ticks[i]-ticks[0]+1
        held = rollout(make,list(measured_forcing(origin,fut)),origin,age,actual_snap[i])
        realized = rollout(make,list(measured_forcing(origin,fut,density_policy="recorded")),
                           origin,age,actual_snap[i])
        # Hold 25 throughout the warm-up and future in this counterfactual. Indoor
        # anchor and all non-density drivers are identical to the recorded arm.
        c_origin=replace(origin,density=25.)
        fixed=rollout(make,list(measured_forcing(c_origin,fut)),c_origin,age,constant_snap[i])
        for h in HOURS:
            n=h*12; y=fut[n-1]; yesterday=rows[i+n-288]
            changes=sum(r.density != origin.density for r in fut[:n])
            if not changes and held[n-1] != realized[n-1]:
                raise AssertionError("Stable-density arms must be bit-identical")
            pts.append(dict(h=h,origin=slot(origin.ts),target=slot(y.ts),
              rad=y.rad,density_at_origin=origin.density,density_at_end=y.density,changed_steps=changes,
              actual=[y.t_air,y.rh_air,y.co2_air],origin_held=held[n-1],recorded_spacing=realized[n-1],
              constant_25=fixed[n-1],yesterday=[yesterday.t_air,yesterday.rh_air,None]))
    events=[]
    for old,new in zip(base,base[1:]):
        if old.density!=new.density:
            events.append(dict(at=new.ts,old=old.density,new=new.density))
    return pts,events


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output",type=Path,required=True)
    opt=ap.parse_args()
    if opt.output.resolve().is_relative_to(ROOT/"docs/site"):
        ap.error("Audit output must not overwrite web artifacts")
    weather=load_agc3_weather(WEATHER_WORKBOOKS[SUMMER],campaign=SUMMER,release_doi=RELEASE)
    alt=weather.aligned(expected_sha256=SUMMER_V1_SHA256)
    hw,crop,load=DATA[SUMMER]
    teams=load(causal=True,led_input="logged_command",align_clock=True)
    ref=next(rows for k,(rows,_) in teams.items() if "reference" in k.casefold())
    cut=slot(ref[0].ts)+(slot(ref[-1].ts)-slot(ref[0].ts))*2//3
    points,events=[],{}
    for team,(rows,_) in teams.items():
        if "reference" in team.casefold() or team.casefold() in REVIEW_EXCLUSIONS[SUMMER]:
            continue
        p,events[team]=team_records(rows,hw,crop,weather,alt)
        points.extend(dict(q,team=team) for q in p)
        print(team,len(p)//len(HOURS),flush=True)
    views={}
    for h in HOURS:
        for k,fn in (
            ("all",lambda p:True),("late",lambda p:p["origin"]>=cut),
            ("spacing",lambda p:p["changed_steps"]>0),
            ("stable",lambda p:p["changed_steps"]==0),
            ("late_bright",lambda p:p["origin"]>=cut and p["rad"]>=350),
            *((f"late_{t}",lambda p,t=t:p["team"]==t and p["origin"]>=cut) for t in events),
        ):
            group=[p for p in points if p["h"]==h and fn(p)]
            if group:
                views[f"{h}h_{k}"]=score(group)
    assert views["24h_all"]["n"]==136 and views["24h_late"]["n"]==56
    rec=dict(campaign=SUMMER,cut=wall(cut),weather=alt.provenance(),density_events=events,
             protocol="Retrospective only. Same matched starts and known outdoor/action drivers. Recorded spacing uses day-level workbook, not future forecast input.",
             views=views,points=points)
    opt.output.write_text(json.dumps(rec,indent=2,allow_nan=False)+"\n",encoding="utf8")
    for k,q in views.items():
        if k.startswith("24h"):
            print(k,q["n"],q["spacing_windows"],
                  {m:[round(z[v]["rmse"],4) for v in LABELS] for m,z in q["scores"].items()},
                  "bias",{m:round(z["T_C"]["bias"],3) for m,z in q["scores"].items()})


if __name__=="__main__":
    main()

