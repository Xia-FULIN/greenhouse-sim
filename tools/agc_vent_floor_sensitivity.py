"""Closed-window leakage-floor sensitivity, not a fitted model or a Kassim clone.

Run from project root using Python:
python -B -m tools.agc_vent_floor_sensitivity --output docs/reports/AGC_VENT_FLOOR_SENSITIVITY_20261217.json

Only a private in-process solver clone is instrumented. The original source,
weather files, web app, and operational settings are never modified.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from copy import deepcopy
from dataclasses import replace
from hashlib import sha256
import inspect
import json
from math import sqrt
from pathlib import Path
from statistics import mean
import textwrap

from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics import universal_microclimate as micro
from greenhouse_digital_twin.physics.agc_time import slot
from tools.agc3_weather_calendar_replay import WEATHER_WORKBOOKS
from tools.agc3_weather_timing_gate import RELEASE, SUMMER, SUMMER_V1_SHA256, WINTER, load_agc3_weather
from tools.agc4_pretrial_steady import ACTUATOR_FIELDS, INDOOR_FIELDS, OUTDOOR_FIELDS, average, select
from tools.agc4_pretrial_trend import grid
from tools.agc4_pretrial_validation import D0, HW, STEP
from tools.agc_four_physics_forecast import DATA, REVIEW_EXCLUSIONS, reset_strict_grid
from tools.agc_measured_forcing_replay import eligible, measured_forcing

ROOT=Path(__file__).resolve().parents[1]
BASE="native_1p8"
LEGACY="floor_0p3_literal_native"
CONSERVE="floor_0p3_conserved"
MIDDLE="floor_1p05_conserved"
KASSIM="kassim_wind_floor_conserved"
WIND_RULE="0.30 * max(1, wind_m_s)"
MODES={BASE:(1.8,False),KASSIM:(WIND_RULE,True),LEGACY:(.3,False),CONSERVE:(.3,True),MIDDLE:(1.05,True)}
DYNAMIC_MODES=(BASE,KASSIM,LEGACY,CONSERVE)
REFERENCE_FLOOR_M_S=.0005
CUT=slot("2022-05-27 23:55")
DT=300.
HORIZONS=(1,6,24)


def _research_solver(flow_m3_m2_h, conserve):
    production_exchange=micro.exchange_inputs
    declared="g_vent = 0.00050 + params.k_vent * v_eff * (0.45 + 0.35 * r.wind) * screen_vent_block"
    if declared not in inspect.getsource(production_exchange):
        raise RuntimeError("Native ventilation formula changed since the experiment was declared")
    def custom_exchange(*args,**kwargs):
        raw=production_exchange(*args,**kwargs)
        if flow_m3_m2_h==1.8:
            return raw
        p1,p2,g,u,q=raw
        row=args[2] if len(args)>2 else kwargs["r"]
        background=.3*max(1.,row.wind) if flow_m3_m2_h==WIND_RULE else flow_m3_m2_h
        revised=(g-REFERENCE_FLOOR_M_S)+background/3600.
        if not revised>0:
            raise ArithmeticError("Nonpositive ventilation makes the research treatment invalid")
        return p1,p2,revised,u,q
    module=dict(vars(micro))
    module["exchange_inputs"]=custom_exchange
    code=textwrap.dedent(inspect.getsource(micro.UniversalMicroclimateSimulator.run))
    target="ah_eq = ah_out + (crop_out.transpiration_g_m2_s + m_fog - m_cond) / max(1e-4, g_vent)"
    if code.count(target)!=1:
        raise RuntimeError("Native humidity equation changed")
    if conserve:
        code=code.replace(target,target.replace("max(1e-4, g_vent)","g_vent"))
    inside="        rh_sim = _rh_from_ah(T, ah)"
    if code.count(inside)!=1:
        raise RuntimeError("Native reporting point changed")
    code=code.replace(inside,inside+"""
        ledger = getattr(self, "_research_flow_and_AH", None)
        if ledger is not None:
            ledger.append((g_vent, ah))
""")
    exec(compile(code,"<agc_leakage_floor_research>","exec"),module)
    return type("LeakageFloorResearchSimulator",(micro.UniversalMicroclimateSimulator,),{"run":module["run"]})


SIMULATORS={mode:_research_solver(*cfg) for mode,cfg in MODES.items()}


def factory(hardware,crop,mode):
    return SIMULATORS[mode](hardware,create_crop_model(crop))


def vec(trace,ah_internal=None):
    t,rh,c=trace
    return dict(T_C=t,RH_pp=rh,AH_g_m3=micro._abs_hum(t,rh),
                internal_AH_g_m3=ah_internal,CO2_ppm=c)


def equilibrium(hardware,crop,row,age,mode):
    results={}
    steps=7*288
    driver=replace(row,t_air=0,rh_air=0,co2_air=None,par_in=None,imputed=True)
    for name,t0,rh0 in (("ambient",row.t_out,row.rh_out),("warm_humid",row.t_out+10,90)):
        origin=replace(row,t_air=t0,rh_air=rh0,co2_air=420,par_in=None)
        model=factory(hardware,crop,mode)
        tr=[]
        model._research_flow_and_AH=[]
        # Static timestamp deliberately freezes crop age; only solver integrators evolve.
        model.run([driver]*steps,initial=origin,age_steps=age,trace=tr)
        g,ah=model._research_flow_and_AH[-1]
        results[name]=dict(**vec(tr[-1],ah_internal=ah), airflow_m3_m2_h=3600*g,
                           value_drift_last_hour_C=tr[-1][0]-tr[-13][0])
    g=results["ambient"]["airflow_m3_m2_h"]/3600
    results["net_source_applied_fraction"]=g/max(1e-4,g) if mode==LEGACY else 1.
    results["effective_CO2_conductance_m_s"]=max(.00045,g*micro.MicroclimateParams().k_co2_v)
    return results


def steady_cases(times,rows,reference_path):
    selected,inventory=select(times,rows)
    published=json.loads(reference_path.read_text(encoding="utf8"))
    indexed={(d["group"],d["start"]):d for d in published["cases"]}
    result=[]
    for group,t0,t1,seq in selected:
        r=replace(seq[len(seq)//2],**average(seq,OUTDOOR_FIELDS+INDOOR_FIELDS+ACTUATOR_FIELDS))
        age=(times[times.index(t0)+len(seq)//2]-D0)//STEP
        if (group,t0.isoformat()) not in indexed:
            raise RuntimeError("Steady sample support no longer matches saved cases")
        x={"group":group,"start":t0.isoformat(),"last_sample":t1.isoformat(),
           "inside_observed":average(seq,INDOOR_FIELDS),"outside":average(seq,OUTDOOR_FIELDS),
           "actuators":average(seq,ACTUATOR_FIELDS),"operating_modes":{}}
        for mode in MODES:
            x["operating_modes"][mode]=equilibrium(HW,"dwarf_tomato",r,age,mode)
        b=x["operating_modes"][BASE]["ambient"]
        ref=indexed[group,t0.isoformat()]["native_static_boundary"]["runs"]["ambient"]["final"]
        if max(abs(b["T_C"]-ref["temperature_C"]),abs(b["RH_pp"]-ref["rh_percent"]))>1e-10:
            raise AssertionError("Unchanged steady baseline did not reproduce")
        print(group,t0.isoformat(),
              {mode: tuple(round(x["operating_modes"][mode]["ambient"][y],3)
                           for y in ("T_C","RH_pp","AH_g_m3","airflow_m3_m2_h"))
               for mode in MODES},flush=True)
        result.append(x)
    return {"inventory":inventory,"cases":result}


def one_team(rows,indices,age_of,hardware,crop,driver_rows=None,retain_recorded_density=False):
    selected=set(indices)
    snaps={}
    def capture(i,plant,mass,adj):
        if i in selected:
            snaps[i]=(deepcopy(plant),mass,adj)
    corrected=driver_rows if driver_rows is not None else rows
    # The same original-physics, weather-corrected warmup snapshot initializes
    # every candidate at each origin; no variant can alter its initialization.
    factory(hardware,crop,BASE).run(corrected[:max(selected)+1],age_steps=age_of(0),on_state=capture)
    points=[]
    for i in indices:
        origin=rows[i]
        driv=corrected[i+1:i+289]
        given=list(measured_forcing(origin,driv))
        if retain_recorded_density:
            given=[replace(q,density=f.density) for q,f in zip(given,driv)]
        output={}
        for mode in DYNAMIC_MODES: # fixed nonfitted midpoint for steady only
            s=factory(hardware,crop,mode)
            tr=[]
            s._research_flow_and_AH=[]
            s.run(given,initial=origin,age_steps=age_of(i+1),resume=deepcopy(snaps[i]),trace=tr)
            output[mode]=tr,s._research_flow_and_AH
        for h in HORIZONS:
            j=12*h-1
            actual=rows[i+j+1]
            ref=driv[j]
            point={"h":h,"origin":slot(origin.ts),"target":slot(actual.ts), "aligned_rad":ref.rad,
                   "measured_lee_open":ref.vent_lee,"measured_wind_open":ref.vent_wind,
                   "actual":vec((actual.t_air,actual.rh_air,actual.co2_air)),
                   "predictions":{}}
            for mode,(trace,flow) in output.items():
                g,ah=flow[j]
                point["predictions"][mode]=dict(
                    **vec(trace[j],ah_internal=ah), end_airflow_m3_m2_h=3600*g,
                    n_below_native_water_guard=sum(val[0]<1e-4 for val in flow[:j+1]))
            points.append(point)
    return points


def pretrial(times,rows):
    origins=[i for i,t in enumerate(times) if 288<=i<len(rows)-288 and t.hour%6==0 and t.minute==0
             and not any(q.imputed for q in rows[i-288:i+289])]
    points=one_team(rows,origins,lambda i:(times[i]-D0)//STEP,HW,"dwarf_tomato",retain_recorded_density=True)
    for q in points:q.update(campaign="agc4_pretrial",team="pretrial")
    return points


def agc3(key):
    spec,crop,loader=DATA[key]
    raw=load_agc3_weather(WEATHER_WORKBOOKS[key],campaign=key,release_doi=RELEASE)
    corrected=raw.aligned(expected_sha256=SUMMER_V1_SHA256) if key==SUMMER else None
    teams=loader(causal=True,led_input="logged_command",align_clock=True)
    points=[]
    for team,(source,_) in teams.items():
        if "reference" in team.casefold() or team.casefold() in REVIEW_EXCLUSIONS.get(key,{}):
            continue
        rows,_=reset_strict_grid(source)
        ticks,idx=eligible(rows)
        idx=[i for i in idx if key!=SUMMER or (ticks[i]>=CUT and all(corrected.get(ticks[i]+j) is not None
                                                                        for j in range(1,289)))]
        history=None
        if corrected is not None:
            first=min(raw.raw_records)
            history=[]
            for r in rows[:max(idx)+289]:
                w=corrected.get(r.ts)
                if w is None and slot(r.ts)+corrected.shift_slots>=first:
                    raise ValueError(f"Unexpected internal weather gap: {r.ts}")
                history.append(replace(r,**w.fields()) if w else r)
        # Original calendar scorer's forecasts use issue-state age + 1 slot,
        # while warmup starts at age zero. For i+1, ticks[i+1]-ticks[0] is that.
        result=one_team(rows,idx,lambda i:ticks[i]-ticks[0],micro.EDITION_HARDWARE_SPECS[spec],crop,
                        driver_rows=history)
        points.extend(dict(q,team=team,campaign=key) for q in result)
        print(key,team,len(idx),flush=True)
    keep=corrected if corrected is not None else raw
    return points,keep.provenance()


def metrics(points):
    out={}
    for mode in DYNAMIC_MODES:
        row={}
        for target in ("T_C","RH_pp","AH_g_m3"):
            d=[p["predictions"][mode][target]-p["actual"][target] for p in points]
            row[target]={"rmse":sqrt(mean(x*x for x in d)),"bias":mean(d)}
        row["mean_airflow_m3_m2_h"]=mean(p["predictions"][mode]["end_airflow_m3_m2_h"] for p in points)
        row["n_any_5min_under_original_AH_guard"]=sum(p["predictions"][mode]["n_below_native_water_guard"]>0 for p in points)
        row["n_total_5min_under_original_AH_guard"]=sum(p["predictions"][mode]["n_below_native_water_guard"] for p in points)
        row["mean_internal_AH_minus_reported_AH_g_m3"]=mean(p["predictions"][mode]["internal_AH_g_m3"]-p["predictions"][mode]["AH_g_m3"] for p in points)
        out[mode]=row
    return {"n":len(points),"scores":out}


def meta(points):
    strata={"all":lambda p:True,
            "night_closed":lambda p:p["aligned_rad"]<5 and max(p["measured_lee_open"],p["measured_wind_open"])<=.02,
            "night_full_open":lambda p:p["aligned_rad"]<5 and min(p["measured_lee_open"],p["measured_wind_open"])>=.95,
            "bright":lambda p:p["aligned_rad"]>=350,
            "dark":lambda p:p["aligned_rad"]<5,
            "wet_observed_RH_ge_90":lambda p:p["h"]==24 and p["actual"]["RH_pp"]>=90}
    by_h={str(h):{label:metrics(s) for label,f in strata.items()
                  if (s:=[p for p in points if p["h"]==h and f(p)])} for h in HORIZONS}
    for h,s in by_h.items():
        q=s["all"]
        print(h,q["n"],{m:[round(d["rmse"],3) for d in list(vals.values())[:3]]
                        for m,vals in q["scores"].items()},flush=True)
    return by_h


def compare_summer_truth(points,path):
    published=json.loads(path.read_text(encoding="utf8"))["per_origin"]
    e={(p["team"],p["origin"]):p for p in published if p["origin"]>=CUT}
    p={(q["team"],q["origin"]):q["predictions"][BASE] for q in points if q["h"]==24}
    if p.keys()!=e.keys():
        raise RuntimeError("Summer paired support diverges")
    error=max(abs(p[k][f]-y) for k in p for f,y in zip(("T_C","RH_pp","CO2_ppm"),e[k]["shifted_with_warmup"]))
    if error>1e-9:
        raise AssertionError(f"Summer baseline differs by {error}")
    return {"n":len(p),"max_temperature_RH_CO2_delta":error,"source_result":path.name}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output",type=Path,required=True)
    ap.add_argument("--pretrial-climate",type=Path,default=ROOT/"challenge documents/ClimateTimeseries.xlsx")
    ap.add_argument("--only", choices=("steady","pretrial",SUMMER,WINTER),action="append")
    a=ap.parse_args()
    if a.output.suffix.lower()!=".json" or a.output.resolve().is_relative_to(ROOT/"docs/site") or a.output.resolve().is_relative_to(ROOT/"agc_editions_1_2_3"):
        ap.error("Write only research JSON, never to production or raw data directories")
    selectors=a.only or ["steady","pretrial",SUMMER,WINTER]
    doc={"protocol":{
        "background_flow_m3_m2_h":{k:v[0] for k,v in MODES.items()},
        "g_m_s":"g = background_m3_m2_h / 3600 + k_vent * (.65*lee + .35*windward) * (.45+.35*outside_wind) * screen_airflow_multiplier; opening, wind and screen sensitivity unchanged.",
        "humidity_numerics":"Native ah_eq source denominator max(1e-4,g) paired with dynamic exp(-g*dt/h). At exact .3 closed g=8.333e-5 so native only applies 5/6 of net vapor source or sink; conservative .3 and Kassim wind cancel this artifact with actual positive g. 1.05 and 1.8 lie above guard. Heat uses 1200*g; CO2 retains independent original 0.00045 guard, not used to validate leakage.",
        "conservation":"Advective heat and water use same revised flow, original crop transpiration, fog and latent energy/condensation and all other parameters retained. Simulated gas/water flows are not measured.",
        "dynamic":"Known outdoor weather and achieved actuators used in historical replay, not a weather forecast. Same native warm-up snapshot at every origin and no tuning. Confirm corrected official summer via explicit gate; winter and pretrial keep original calendars. Fixed midday/dark outcomes stratify at target only.",
        "steady":"Two initial T/RH seeds converge under seven fixed model days. Field quasi-steady 1h is not an equilibrium measurement. A low Kassim scenario input is not assumed the real greenhouse leak rate; no download or Kassim execution in this script.",
        "flow_guard_source":"Kassim browser commissioning observations supplied by parent: closed-window W=0,.5,1,2,4,6,8,12 m/s give .3,.3,.3,.6,1.2,1.8,2.4,3.6 m³/m² floor/h. Name denotes the same functional background branch only; open-window response stays native. No true leak rate or production adoption is inferred.",
        "native_source_sha256":sha256(Path(inspect.getsourcefile(micro)).read_bytes()).hexdigest()
    },"campaigns":{}}
    def save():
        a.output.write_text(json.dumps(doc,indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf8")
    for s in selectors:
        if s in ("steady","pretrial"):
            if not "pre_data" in locals():
                pre_data=grid(a.pretrial_climate)
            if s=="steady":
                doc[s]=steady_cases(*pre_data,ROOT/"docs/reports/AGC4_PRETRIAL_STEADY_INPUT_20261217.json")
                save();continue
            points=pretrial(*pre_data)
            provenance={"climate_sha256":sha256(a.pretrial_climate.read_bytes()).hexdigest()}
        else:
            points,provenance=agc3(s)
        dataset={"metrics":meta(points),"weather_provenance":provenance,
                 "per_origin_24h":[q for q in points if q["h"]==24]}
        if s==SUMMER:
            dataset["verified_baseline"]=compare_summer_truth(points,ROOT/"docs/reports/AGC3_WEATHER_CALENDAR_REPLAY_20261217.json")
        doc["campaigns"][s]=dataset
        save()


if __name__=="__main__":
    main()

