"""AGC3 supplemental fog-off lower-bound replay, not an actual device or deployment policy.

Run from repository root:
  python -B "$env:TEMP/agc3_moisture_budget.py" 

The candidate removes only modeled spray evaporation and its coupled latent
cooling after the same corrected origin state; no fitted threshold or actual metering assumed.
The original physics is instrumented, not copied or numerically approximated.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from copy import deepcopy
from dataclasses import replace
import inspect
import json
import math
import os
from pathlib import Path
from statistics import mean, median
import sys
ROOT=Path.cwd()
sys.path.insert(0,str(ROOT))

from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics.agc_time import slot
from greenhouse_digital_twin.physics.universal_microclimate import (
    EDITION_HARDWARE_SPECS, UniversalMicroclimateSimulator, MicroclimateParams, _abs_hum,
)
from tools.agc3_weather_calendar_replay import WEATHER_WORKBOOKS
from tools.agc3_weather_timing_gate import load_agc3_weather, SUMMER_V1_SHA256, RELEASE, SUMMER, WINTER
from tools.agc_four_physics_forecast import DATA, REVIEW_EXCLUSIONS, reset_strict_grid
from tools.agc_measured_forcing_replay import eligible, rollout, measured_forcing

CUT=slot("2022-05-27 23:55")
H=288
CANDIDATE="no_fog_commanded_mass_lower_bound"
SOURCE_FIELDS=("crop", "nft", "fog", "condensation", "ventilation", "net_storage", "floor_clamp")
OUT=Path(os.environ["TEMP"])/"agc3_no_fog_limit.json"


def line_match(source,start,text):
    hits=[i+start for i,r in enumerate(source) if r.strip()==text]
    if len(hits)!=1:
        raise RuntimeError(f"Instrumented solver changed near {text}")
    return hits[0]


SOURCE,START=inspect.getsourcelines(UniversalMicroclimateSimulator.run)
before_step=line_match(SOURCE,START,"rh_cur = _rh_from_ah(T, ah)")
after_water=line_match(SOURCE,START,"rh_sim = _rh_from_ah(T, ah)")
CODE=UniversalMicroclimateSimulator.run.__code__


def exact_step(d, before):
    # One-dimensional relaxation model with fixed per-step fluxes exactly as in
    # run(); measured outcomes do not enter this instrumentation.
    t0, a0=before
    g=d["g_vent"]
    h=d["p"].h_mean
    dt=d["dt_s"]
    r=d["r"]
    a_out=d["ah_out"]
    a1=d["ah"]
    eq=d["ah_eq"]
    alpha=d["alpha_h"]
    a_mean=eq+(a0-eq)*alpha*h/(g*dt)
    ventilation=(a_out-a_mean)*g*dt
    evap=d["crop"].k_water_evap if "crop" in d else d["self"].crop.k_water_evap
    nft_flux=evap*max(.25,1-.6*(-math.expm1(-.68*d["crop_out"].lai)))*d["hd"]
    total_et=d["crop_out"].transpiration_g_m2_s
    crop=(total_et-nft_flux)*dt
    nft=nft_flux*dt
    fog=d["m_fog"]*dt
    cond=-d["m_cond"]*dt
    free=a0+alpha*(eq-a0)
    clamp=(a1-free)*h
    storage=(a1-a0)*h
    residual=sum((ventilation,crop,nft,fog,cond,clamp))-storage
    if abs(residual)>1e-9:
        raise AssertionError(f"Budget no longer matches recurrence: {residual}")
    return dict(crop=crop,nft=nft,fog=fog,condensation=cond,ventilation=ventilation,
                net_storage=storage,floor_clamp=clamp,absolute_residual=abs(residual),
                t0=t0,t1=d["T"],a0=a0,a1=a1,out_t=r.t_out,out_a=a_out,g=g,rad=r.rad,
                frost_or_fog_ctl=r.hd_sp,vent=max(r.vent_lee,r.vent_wind),
                instantaneous_transp=total_et,
                rh_clipped=not 5 < 100*a1/_abs_hum(d["T"],100) < 100,
                cover_t=d["t_cov"],q_solar=d["q_sol"],q_latent=d["q_lat"])


def inspect_rollout(factory,driving,origin,age,snap):
    local=[]
    old={}
    def trace_lines(frame,event,arg):
        if event=="line" and frame.f_lineno==before_step:
            xy=frame.f_locals
            old["before"]=(xy["T"],xy["ah"])
        elif event=="line" and frame.f_lineno==after_water:
            local.append(exact_step(frame.f_locals,old["before"]))
        return trace_lines
    def trace_calls(frame,event,arg):
        return trace_lines if event=="call" and frame.f_code is CODE else None
    previous=sys.gettrace()
    try:
        sys.settrace(trace_calls)
        tr=rollout(factory,driving,origin,age,snap)
    finally:
        sys.settrace(previous)
    assert len(local)==len(tr)==len(driving)
    return tr,local


def one_hour_budget(modeled, observations, h_air):
    rows=modeled[-12:]
    actual_water=[_abs_hum(q.t_air,q.rh_air) for q in observations[-13:]]
    assert len(actual_water)==13
    # Outcome-only diagnostic. Approximate observed wind exchange with measured
    # indoor vapour from two endpoints and *simulated* conductance, no fitting.
    v_obs=sum(r["g"]*(r["out_a"]-.5*(old+new))*300 for r,old,new
              in zip(rows, actual_water[:-1],actual_water[1:]))
    obs_storage=h_air*(actual_water[-1]-actual_water[0])
    modeled_source=sum(sum(r[k] for k in ("crop","nft","fog","condensation")) for r in rows)
    net={k:sum(r[k] for r in rows) for k in SOURCE_FIELDS}
    net.update(
        observed_storage=obs_storage, ventilation_with_observed_AH_at_modeled_g=v_obs,
        closure_residual_obs_using_modeled_sources=obs_storage-v_obs-modeled_source,
        observations_all_real=not any(q.imputed for q in observations[-13:]),
        vent_temperature_cooling_steps=sum(r["out_t"]<r["t0"] for r in rows),
        vent_AH_drying_steps=sum(r["out_a"]<r["a0"] for r in rows),
        vent_cooling_drying_steps=sum(r["out_t"]<r["t0"] and r["out_a"]<r["a0"] for r in rows),
        fog_active_steps=sum(r["fog"]>0 for r in rows), cond_active_steps=sum(r["condensation"]<0 for r in rows),
        no_fog_proxy_steps=sum((r["frost_or_fog_ctl"] or 0.0)<=.5 for r in rows),
        mean_vent_conductance_mm_s=1000*mean(r["g"] for r in rows),
        mean_T_air_minus_out=mean(r["t0"]-r["out_t"] for r in rows),
        mean_AH_air_minus_out=mean(r["a0"]-r["out_a"] for r in rows),
        q_solar_W_m2=mean(r["q_solar"] for r in rows),
        latent_evap_W_m2=mean(r["q_latent"] for r in rows),
        max_mass_balance_error=max(r["absolute_residual"] for r in rows))
    return net


def evaluate(case,key):
    hw,crop,loader=DATA[key]
    original=load_agc3_weather(WEATHER_WORKBOOKS[key],campaign=key,release_doi=RELEASE)
    weather=original.aligned(expected_sha256=SUMMER_V1_SHA256) if key==SUMMER else original
    teams=loader(causal=True,led_input="logged_command",align_clock=True)
    result=[]
    for team,(source,_) in teams.items():
        if "reference" in team.casefold() or team.casefold() in REVIEW_EXCLUSIONS.get(key,{}):
            continue
        rows,_=reset_strict_grid(source)
        ticks,base_origins=eligible(rows)
        idx=[i for i in base_origins if key!=SUMMER or ticks[i]>=CUT]
        if not idx:
            continue
        chosen=set(idx)
        first=min(original.raw_records)
        pool=EDITION_HARDWARE_SPECS[hw]
        def factory(no_fog=False):
            def sim():
                p=MicroclimateParams(k_fog=0.0) if no_fog else None
                return UniversalMicroclimateSimulator(pool,create_crop_model(crop),params=p)
            return sim
        def force(r,allow_preamble=False):
            rec=weather.get(r.ts)
            if rec is not None:
                return replace(r,**rec.fields())
            if key==WINTER and r.imputed:
                return r   # original benchmark's grouped short-gap hold
            if allow_preamble and slot(r.ts)+weather.shift_slots<first:
                return r   # identical explicit boundary policy to calendar replay
            raise RuntimeError((team,r.ts,"no verified weather"))
        hist=[force(r,True) for r in rows[:max(idx)+1]] if key==SUMMER else rows[:max(idx)+1]
        snaps={}
        for mode in (False,):
            snapshots={}
            def capture(i,plant,mass,adj):
                if i in chosen:
                    snapshots[i]=(deepcopy(plant),mass,adj)
            factory(mode)().run(hist,on_state=capture)
            snaps[mode]=snapshots
        for i in idx:
            origin=rows[i]
            original_seq=rows[i+1:i+H+1]
            corrected=[force(r) for r in original_seq] if key==SUMMER else original_seq
            drivers=list(measured_forcing(origin,corrected))
            age=ticks[i]-ticks[0]+1
            endpoint=original_seq[-1]
            p={"campaign":key,"team":team,"origin":ticks[i],"target":slot(endpoint.ts),
               "aligned_rad":corrected[-1].rad,"actual":[endpoint.t_air,endpoint.rh_air,endpoint.co2_air]}
            for mode in (False,True):
                pred="candidate" if mode else "base"
                trace,budget=inspect_rollout(factory(mode),drivers,origin,age,snaps[False][i])
                p[pred]=trace[-1]
                p[pred+"_ah"]=budget[-1]["a1"]
                p[pred+"_reported_ah"]=_abs_hum(*trace[-1][:2])
                p[pred+"_endpoint_rh_clipped"]=budget[-1]["rh_clipped"]
                p[pred+"_any_rh_clipped_steps"]=sum(q["rh_clipped"] for q in budget)
                p[pred+"_budget_last_hour"]=one_hour_budget(budget,[origin]+original_seq,factory(mode)().p.h_mean)
                p[pred+"_budget_24h"]={k:sum(q[k] for q in budget) for k in SOURCE_FIELDS}
            result.append(p)
        print(key,team,len(idx),flush=True)
    return result,weather.provenance()


def summary(points):
    if not points:
        raise RuntimeError("empty cohort")
    z={"n":len(points)}
    for pred in ("base","candidate"):
        xs=[(r[pred][0]-r["actual"][0],r[pred][1]-r["actual"][1],
             r[pred+"_reported_ah"]-_abs_hum(*r["actual"][:2]),
             r[pred+"_ah"]-_abs_hum(*r["actual"][:2]),
             r[pred][1]-100*r[pred+"_reported_ah"]/_abs_hum(r["actual"][0],100),
           ) for r in points]
        z[pred]={name:{"rmse":math.sqrt(mean(d*d for d in xx)), "bias":mean(xx)}
                 for name,xx in zip(("T_C","RH_pp","AH_scored_g_m3","AH_internal_g_m3","RH_temperature_effect_pp"),
                                    zip(*xs))}
        z[pred]["rh_at_true_temperature"]={
            "rmse":math.sqrt(mean((100*r[pred+"_reported_ah"]/_abs_hum(r["actual"][0],100)-r["actual"][1])**2
                                  for r in points))}
        z[pred]["n_endpoint_rh_clipped"]=sum(p[pred+"_endpoint_rh_clipped"] for p in points)
        z[pred]["n_rh_clipped_5min"]=sum(p[pred+"_any_rh_clipped_steps"] for p in points)
        b=[r[pred+"_budget_last_hour"] for r in points]
        valid=[q for q in b if q["observations_all_real"]]
        z[pred]["last_hour_means"]={k:mean(q[k] for q in b)
                                    for k in b[0] if k!="observations_all_real" and not k.startswith("observed")
                                    and not k.endswith("observed_AH_at_modeled_g") and not k.startswith("closure_residual_obs")}
        z[pred]["last_hour_observation_diagnostic_n"]=len(valid)
        z[pred]["last_hour_observation_means"]={k:mean(q[k] for q in valid) if valid else None
                       for k in ("observed_storage","ventilation_with_observed_AH_at_modeled_g","closure_residual_obs_using_modeled_sources")}
        z[pred]["last_hour_medians"]={k:median(q[k] for q in b) for k in SOURCE_FIELDS}
        z[pred]["last_hour_percent_total_latent_from_NFT"]=100 * sum(q["nft"] for q in b)/sum(
            q["crop"]+q["nft"]+q["fog"] for q in b)
        z[pred]["full_24h_means"]={k:mean(r[pred+"_budget_24h"][k] for r in points) for k in SOURCE_FIELDS}
    return z


def base_reproduction(points):
    p=Path(os.environ["TEMP"])/"agc3_calendar_gate_summer.json"
    if not p.exists():
        p=ROOT/"docs/reports/AGC3_WEATHER_CALENDAR_REPLAY_20261217.json"
    d=json.loads(p.read_text(encoding="utf8"))
    dst={(r["team"],r["origin"]):r for r in d["per_origin"] if r["origin"]>=CUT}
    self_keys={(r["team"],r["origin"]) for r in points}
    if self_keys!=set(dst):
        raise AssertionError("Changed primary summer support")
    err=max(max(abs(x-y) for x,y in zip(r["base"],dst[r["team"],r["origin"]]["shifted_with_warmup"]))
            for r in points)
    if err>1e-9:
        raise AssertionError(f"Changed original solver states ({err})")
    return {"origins":len(dst),"comparison":p.name,"max_abs_state_delta":err}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--winter",action="store_true")
    args=ap.parse_args()
    result={"protocol":{
        "baseline":"repository UniversalMicroclimateSimulator and frozen parameters; no measured future indoor input",
        "candidate":"MicroclimateParams.k_fog=0 in rollout only; retain identical corrected origin-state snapshot and all ambient/outdoor/weather, plant & NFT evaporation, and condensation inputs. Removes both spray mass and its paired latent cooling. This is a zero-spray lower bound, not a claim about observed flow or a production proposal.",
        "source_ledger":"All masses g/m2 floor area per hour or per 24h; ventilation exchange is exact integral of original exponential, signs positive add vapour; observations-only closure merges all omitted/incorrect processes, not a fitted flux.",
        "summer":"Exact late 56 origins, N17 corrected external solar>=350 W/m2, N16 solar<5; SHA-gated t−24h, identical corrected pre-origin warmup and snapshots for both arms. Only open-loop simulated spray is zeroed.",
        "winter":"Original weather time labels, 144 standard nonreference origins; no seasonal rule for candidate.",
        "source":"WUR lettuce challenge Methods 2.1/2.2 and Appendix A2 https://www.mdpi.com/1424-8220/23/6/2929 (recirculating sloped troughs with plant apertures, no area/temperature/flux of thermodynamically exposed nutrient solution)."
    },"campaigns":{},"per_origin":[]}
    for key in (SUMMER,):
        pts,provenance=evaluate(result,key)
        c={"weather":provenance,"all":summary(pts)}
        selectors={
            "strong":lambda r:r["aligned_rad"]>=350,
            "dark":lambda r:r["aligned_rad"]<5,
            "intermediate":lambda r:5<=r["aligned_rad"]<350
        }
        for label,pred in selectors.items():
            if (subset:=[p for p in pts if pred(p)]):
                c[label]=summary(subset)
        if key==SUMMER:
            assert [len(pts),c["strong"]["n"],c["dark"]["n"]]==[56,17,16]
            c["baseline_reproduction"]=base_reproduction(pts)
        result["campaigns"][key]=c; result["per_origin"].extend(pts)
        OUT.write_text(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf8")
        for sym in ("all","strong","dark"):
            d=c[sym]; print(sym,d["n"],
                {m:[round(d[m][v]["rmse"],3) for v in ("T_C","RH_pp","AH_scored_g_m3")] for m in ("base","candidate")},
                {m:{k:round(v,3) for k,v in d[m]["last_hour_means"].items()} for m in ("base","candidate")},flush=True)

if __name__=="__main__":
    main()

