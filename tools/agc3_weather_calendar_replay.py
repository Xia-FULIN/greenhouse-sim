"""Audit only: fixed-physics AGC3 summer replay with alternate calendar alignment.

Koala public weather at t nearly equals official summer weather labeled t-24h.
This test does not change official data, fit physics or run a forecast. The
paired arm requires an explicit version, policy and reviewed raw SHA-256.
"""
from collections import defaultdict
from copy import deepcopy
from dataclasses import replace
from datetime import datetime, timedelta
import argparse
import json
from math import sqrt
from pathlib import Path
from statistics import mean

from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics.agc_time import slot
from greenhouse_digital_twin.physics.universal_microclimate import EDITION_HARDWARE_SPECS, UniversalMicroclimateSimulator
from tools.agc_cross_edition_scorecard import REVIEW_EXCLUSIONS, ROOT
from tools.agc_four_physics_forecast import DATA, reset_strict_grid
from tools.agc_measured_forcing_replay import eligible, rollout, measured_forcing, by_variable
from tools.agc_rolling import LETTUCE
from tools.agc3_weather_timing_gate import (
    ALIGNED, ORIGINAL, SUMMER, WINTER, WeatherSeries, WeatherTimingError,
    load_agc3_weather, wall,
)

WEATHER_WORKBOOKS = {
    WINTER: LETTUCE / "1st Experiment/1st Experiment/TimeSeries_1stExperiment/Weather.xlsx",
    SUMMER: LETTUCE / "2nd Experiment/2nd Experiment/Weather.xlsx",
}


def eval_team(rows, hw, crop, raw_weather: WeatherSeries, shifted_weather: WeatherSeries | None = None):
    if raw_weather.policy != ORIGINAL:
        raise WeatherTimingError("Replay baseline must use as-exported weather")
    if shifted_weather is not None and (
        shifted_weather.policy != ALIGNED
        or (raw_weather.campaign,raw_weather.release_doi,raw_weather.workbook_sha256)
           != (shifted_weather.campaign,shifted_weather.release_doi,shifted_weather.workbook_sha256)
    ):
        raise WeatherTimingError("A shifted arm must derive from the exact baseline workbook")
    rows,_=reset_strict_grid(rows)
    ticks, idx=eligible(rows)
    by_slot=dict(zip(ticks,rows))
    for q in rows:
        if q.imputed:
            continue
        reference=raw_weather.get(q.ts)
        if reference is None or any(getattr(q,k) != v for k,v in reference.fields().items()):
            raise WeatherTimingError(f"Standardized rows do not match verified raw weather at {q.ts}")
    if shifted_weather is not None:
        idx=[i for i in idx if all(shifted_weather.get(ticks[i]+j) is not None for j in range(1,289))]
    chosen=set(idx)
    if not idx:
        return []
    make=lambda:UniversalMicroclimateSimulator(EDITION_HARDWARE_SPECS[hw],create_crop_model(crop))
    base_snap={}
    adjusted_snap={}
    def base_capture(i,plant,mass,adj):
        if i in chosen:
            base_snap[i]=(deepcopy(plant),mass,adj)
    history=rows[:max(idx)+1]
    make().run(history,on_state=base_capture)
    warmup_precoverage=0
    if shifted_weather is not None:
        corrected=[]
        first=min(raw_weather.raw_records)
        for w in history:
            at=shifted_weather.get(w.ts)
            if at is None:
                if slot(w.ts)+shifted_weather.shift_slots >= first:
                    raise WeatherTimingError(f"Missing internal corrected weather during warm-up at {w.ts}")
                # Declare the start edge explicitly; those times have no prior workbook data.
                corrected.append(w)
                warmup_precoverage+=1
            else:
                corrected.append(replace(w,**at.fields()))
        def adjusted_capture(i,plant,mass,adj):
            if i in chosen:
                adjusted_snap[i]=(deepcopy(plant),mass,adj)
        make().run(corrected,on_state=adjusted_capture)
    out=[]
    for i in idx:
        origin=rows[i]
        target=rows[i+288]
        future=rows[i+1:i+289]
        base=list(measured_forcing(origin,future))
        age=ticks[i]-ticks[0]+1
        b=rollout(make,base,origin,age,base_snap[i])[-1]
        point=dict(origin=ticks[i],target=slot(target.ts),target_rad=target.rad,
                   raw_outside_T=target.t_out,
                   actual=(target.t_air,target.rh_air,target.co2_air),
                   base=b,simple=(origin.t_air,origin.rh_air,None))
        if shifted_weather is not None:
            alternate=[shifted_weather.get(q.ts) for q in future]
            alt_raw=[replace(q,**p.fields()) for q,p in zip(future,alternate)]
            shifted=list(measured_forcing(origin,alt_raw))
            a=rollout(make,shifted,origin,age,base_snap[i])[-1]
            full=rollout(make,shifted,origin,age,adjusted_snap[i])[-1]
            point.update(shifted=a,shifted_with_warmup=full,
                         aligned_rad=alt_raw[-1].rad,aligned_outside_T=alt_raw[-1].t_out,
                         aligned_weather_source_slot=alternate[-1].source_slot,
                         aligned_weather_source_workbook_time=alternate[-1].source_workbook_time,
                         n_alternate_filled=sum(bool(p.imputed_fields) for p in alternate),
                         n_prior_indoor_nonraw=sum(1 for p in alternate
                                                   if (s:=by_slot.get(p.source_slot)) is None or s.imputed),
                         n_warmup_records_before_corrected_coverage=warmup_precoverage)
        out.append(point)
    return out


def scores(rows):
    res={}
    for m in ("base","shifted","shifted_with_warmup","simple"):
        if not rows or m not in rows[0]:
            continue
        errs=defaultdict(list)
        for r in rows:
            for label,p,y in zip(("T_C","RH_pp","AH_g_m3","CO2_ppm"),by_variable(r[m]),by_variable(r["actual"])):
                if p is None or y is None or (label=="CO2_ppm" and not 250<=y<=1800):
                    continue
                errs[label].append(p-y)
        res[m]={k:dict(rmse=sqrt(mean(x*x for x in e)),bias=mean(e)) for k,e in errs.items()}
    return {"n":len(rows),"scores":res}


def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("--output",type=Path,required=True)
    a.add_argument("--campaign",choices=(SUMMER,WINTER),default=SUMMER)
    a.add_argument("--weather-policy",choices=(ORIGINAL,ALIGNED),default=ORIGINAL)
    a.add_argument("--release-doi")
    a.add_argument("--expected-weather-sha256")
    opt=a.parse_args()
    if (opt.output.suffix.lower()!=".json" or opt.output.resolve().is_relative_to((ROOT/"docs/site").resolve())
            or opt.output.resolve().is_relative_to(LETTUCE.resolve())):
        a.error("Research JSON output only, outside production and raw-data directories")
    edition=opt.campaign
    try:
        raw_weather=load_agc3_weather(WEATHER_WORKBOOKS[edition],campaign=edition,release_doi=opt.release_doi)
        shifted_weather=None
        if opt.weather_policy == ALIGNED:
            shifted_weather=raw_weather.aligned(expected_sha256=opt.expected_weather_sha256)
        elif opt.expected_weather_sha256:
            a.error("--expected-weather-sha256 requires explicitly selecting the alignment policy")
    except WeatherTimingError as exc:
        a.error(str(exc))
    hw,crop,load=DATA[edition]
    teams=load(causal=True,led_input="logged_command",align_clock=True)
    ref=next(rows for k,(rows,_) in teams.items() if "reference" in k.casefold())
    t0=min(slot(q.ts) for q in ref)
    t1=max(slot(q.ts) for q in ref)
    cut=t0+(t1-t0)*2//3 if edition==SUMMER else None
    rows=[]
    for team,(seq,_) in teams.items():
        if "reference" in team.casefold() or team.casefold() in REVIEW_EXCLUSIONS[edition]:
            continue
        points=[dict(r,team=team) for r in eval_team(seq,hw,crop,raw_weather,shifted_weather)]
        rows+=points
        print(team,len(points),flush=True)
    summer=[q for q in rows if cut is not None and q["origin"]>=cut]
    same_clock=datetime(2022,6,6,17,55)
    groups={
        "all":rows,"late":summer,"late_raw_bright":[q for q in summer if q["target_rad"]>=350],
        "late_no_June_6":[q for q in summer if (datetime(1899,12,30)+timedelta(minutes=q["target"]*5)).date()!=same_clock.date()],
    }
    if shifted_weather is not None:
        groups.update(late_aligned_bright=[q for q in summer if q["aligned_rad"]>=350],
                      late_no_flagged_alt_inputs=[q for q in summer if q["n_alternate_filled"]==0])
    views={name:scores(vals) for name,vals in groups.items() if vals}
    event=[q for q in summer if datetime(1899,12,30)+timedelta(minutes=q["target"]*5)==same_clock]
    result=dict(protocol="Observed-driver replay, not a forecast; alignment applies only to outdoor drivers under the explicit gate",
                campaign=edition,weather_baseline=raw_weather.provenance(),
                weather_alignment=shifted_weather.provenance() if shifted_weather else None,
                warmup_boundary="shifted warm-up retains original forcing only before corrected source coverage; no internal fallback",
                cut=cut,cut_display=wall(cut) if cut is not None else None,
                cohorts=views,event=event,per_origin=rows)
    opt.output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf8")
    for key,v in views.items():
        print(key,v["n"], {m:[round(x["rmse"],3) for x in z.values()] for m,z in v["scores"].items()})
    for q in event:
        print(q["team"],q["actual"][:2],q["base"][:2],q.get("shifted",())[:2],q.get("shifted_with_warmup",())[:2])


if __name__=="__main__":
    main()
