"""Leakage-checked historical replay with recorded outdoor weather and actions.

This is not a forecast: future outdoor weather and logged device outputs are
deliberately revealed. Future indoor observations are never passed to the
solver, and targets are scored only after propagation. Logged LED commands,
fog setpoints, modeled latent flow, and derived CO2 dosing remain proxies.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from copy import deepcopy
from dataclasses import replace
import json
from math import isfinite, sqrt
from pathlib import Path
from statistics import mean

from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics.agc_time import slot
from greenhouse_digital_twin.physics.universal_microclimate import (
    EDITION_HARDWARE_SPECS, UniversalMicroclimateSimulator, _abs_hum,
)
from tools.agc_cross_edition_scorecard import REVIEW_EXCLUSIONS, ROOT
from tools.agc_four_physics_forecast import DATA, HOURS, MAX, repeat_known_day, reset_strict_grid

OUTSIDE = ("t_out", "rh_out", "rad", "par_out", "wind", "rain", "heat_em")
DEVICE_FEEDBACK = ("pipe_low", "pipe_grow", "en_scr", "blk_scr", "vent_lee", "vent_wind")
RECORDED_PROXIES = ("led", "hd_sp", "co2_dose", "heat_sp", "vent_lee_sp")
SIM_INPUTS = (*OUTSIDE, *DEVICE_FEEDBACK, *RECORDED_PROXIES)
STRIDE = 360
SUMMER = "agc3_exp2"
WINTER = "agc3_exp1"


def measured_forcing(origin, future, *, density_policy="origin-held"):
    """Allowlist replay drivers and distinguish density from target states.

    origin-held preserves the earlier protocol. recorded uses the crop
    management trace for retrospective replay only. Both exclude future
    indoor measurements.
    """
    if density_policy not in ("origin-held", "recorded"):
        raise ValueError("Unknown replay density policy")
    t0 = slot(origin.ts)
    for step, row in enumerate(future, 1):
        if slot(row.ts) != t0 + step:
            raise ValueError("Measured replay requires consecutive five-minute input")
        density = row.density if density_policy == "recorded" else origin.density
        if density_policy == "recorded" and (density is None or not isfinite(density) or density <= 0):
            raise ValueError(f"Invalid recorded density at {row.ts}")
        yield replace(
            origin, ts=row.ts, imputed=True, par_in=None, co2_air=None, density=density,
            **{f: getattr(row, f) for f in SIM_INPUTS},
        )


def eligible(rows):
    ticks = [slot(r.ts) for r in rows]
    if len(set(ticks)) != len(ticks) or ticks != sorted(ticks):
        raise ValueError("Use the strict deduplicated chronological grid")
    return ticks, [
        i for i in range(287, len(ticks) - MAX)
        if (ticks[i] - ticks[0]) % STRIDE == 287
        and ticks[i + MAX] - ticks[i - 287] == MAX + 287
        and not rows[i].imputed
        and not any(rows[i + h*12].imputed or rows[i+h*12-288*((h+23)//24)].imputed for h in HOURS)
    ]


def rollout(simulator, inputs, origin, age, snap):
    trace=[]
    simulator().run(inputs, initial=origin, age_steps=age, resume=deepcopy(snap), trace=trace)
    if len(trace) != len(inputs):
        raise RuntimeError("The solver did not emit one state per replay row")
    return trace


def team_replay(rows, hw, crop, simulator_factory=None, *, density_policy="origin-held"):
    rows, duplicates = reset_strict_grid(rows)
    ticks, origins = eligible(rows)
    if not origins:
        return []
    if simulator_factory is None:
        simulator_factory = lambda: UniversalMicroclimateSimulator(
            EDITION_HARDWARE_SPECS[hw], create_crop_model(crop))
    snapshots = {}
    indices = set(origins)
    def capture(i, plant, mass, adjacent):
        if i in indices:
            snapshots[i]=(deepcopy(plant), mass, adjacent)
    simulator_factory().run(rows[:max(origins)+1], on_state=capture)
    points=[]
    for i in origins:
        origin=rows[i]
        future=rows[i+1:i+MAX+1]
        age=ticks[i]-ticks[0]+1
        measured=list(measured_forcing(origin, future, density_policy=density_policy))
        repeated=list(repeat_known_day(rows[i-287:i+1], origin))
        observed=rollout(simulator_factory, measured, origin, age, snapshots[i])
        repeated=rollout(simulator_factory, repeated, origin, age, snapshots[i])
        for h in HOURS:
            j=h*12-1
            r=future[j]
            previous=rows[i+h*12-288*((h+23)//24)]
            simple=((origin.t_air+previous.t_air)/2, (origin.rh_air+previous.rh_air)/2, None)
            points.append(dict(
                origin_slot=ticks[i], target_slot=slot(r.ts), h=h,
                target_rad=r.rad, n_flagged=sum(q.imputed for q in future[:j+1]),
                max_vent=max(r.vent_lee,r.vent_wind), duplicates_in_team=duplicates,
                actual=[r.t_air,r.rh_air,r.co2_air],
                measured=observed[j], repeat=repeated[j], simple=simple,
            ))
    return points


def by_variable(r):
    t,rh,co2=r
    return t,rh,_abs_hum(t,rh),co2


def scores(points):
    result={}
    for m in ("measured", "repeat", "simple"):
        errors=defaultdict(list)
        for p in points:
            for name, p0, actual in zip(("T_C","RH_pp","AH_g_m3","CO2_ppm"), by_variable(p[m]), by_variable(p["actual"])):
                if actual is None or p0 is None or (name=="CO2_ppm" and not 250<=actual<=1800):
                    continue
                errors[name].append(p0-actual)
        result[m]={k:dict(n=len(vals), rmse=sqrt(mean(x*x for x in vals)), bias=mean(vals)) for k,vals in errors.items()}
    return result


def cohort(points):
    return {
        str(h): {tag:dict(n=len(part),scores=scores(part))
                 for tag,f in (("all",lambda p:True),("clear_inputs",lambda p:p["n_flagged"]==0),
                               ("sun_ge_350",lambda p:p["target_rad"]>=350),
                               ("dark_lt_5",lambda p:p["target_rad"]<5))
                 if (part:=[p for p in points if p["h"]==h and f(p)])}
        for h in HOURS
    }


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--edition", choices=tuple(DATA), action="append")
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--points", type=Path, help="Optional JSON of per-origin results")
    ap.add_argument("--density-policy", choices=("origin-held","recorded"), default="origin-held",
                    help="Use recorded crop spacing only for hindsight replay, never for forecasts")
    args=ap.parse_args()
    for path in (args.output,args.points):
        if path and path.resolve().is_relative_to(ROOT/"docs/site"):
            ap.error("Research replay cannot write production files")
    result={"protocol":{"mode":"observed-driver replay, not an operational forecast",
                       "outputs":"future indoor T/RH/CO2/PAR stripped from input",
                       "density_policy_measured":args.density_policy,
                       "density_policy_repeat":"origin-held",
                       "outdoor":OUTSIDE,"device_feedback":DEVICE_FEEDBACK,
                       "recorded_proxies":RECORDED_PROXIES,
                       "input_quality":"clear_inputs means no unified imputation flag, not independent verification of every raw field"},
            "campaigns":{}}
    records=[]
    for key in args.edition or (SUMMER,WINTER):
        hw,crop,loader=DATA[key]
        kw={"causal":True} if key in ("agc2",SUMMER,WINTER) else {}
        if key.startswith("agc3"):
            kw.update(led_input="logged_command",align_clock=True)
        blocks=loader(**kw)
        teams={}
        ref=next((rows for name,(rows,_) in blocks.items() if "reference" in name.casefold()), None)
        ref_ticks=[slot(r.ts) for r in ref] if ref else []
        cut=(min(ref_ticks)+(max(ref_ticks)-min(ref_ticks))*2//3) if ref_ticks else None
        for name,(rows,_) in blocks.items():
            if "reference" in name.casefold() or name.casefold() in REVIEW_EXCLUSIONS.get(key,{}):
                continue
            teams[name]=[dict(p,campaign=key,team=name) for p in team_replay(rows,hw,crop,density_policy=args.density_policy)]
            print(key,name,len(teams[name])//len(HOURS),flush=True)
        pool=[p for pts in teams.values() for p in pts]
        records.extend(pool)
        data={"all":cohort(pool),"teams":{n:cohort(pts) for n,pts in teams.items()}}
        if key==SUMMER and cut is not None:
            data["late_holdout_cut_slot"]=cut
            data["late_holdout"]=cohort([p for p in pool if p["origin_slot"]>=cut])
        result["campaigns"][key]=data
        args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
        if args.points:
            args.points.write_text(json.dumps(records,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
