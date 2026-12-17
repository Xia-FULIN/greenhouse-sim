"""Conditional AGC3 replay ablation and device-input provenance; repository read only.

Run from repo root: python -B "$env:TEMP/agc3_actual_action_audit.py"
Output: %TEMP%/agc3_actual_action_audit.json
"""
from __future__ import annotations
from collections import Counter, defaultdict
from copy import deepcopy
from dataclasses import replace
from datetime import datetime
import json
import math
import os
from pathlib import Path
from statistics import mean, median
import sys

sys.path.insert(0,str(Path.cwd()))
from tools.agc_four_physics_forecast import (
  DATA, HOURS, MAX, STEPS_DAY, REVIEW_EXCLUSIONS, EDITION_HARDWARE_SPECS,
  UniversalMicroclimateSimulator, create_crop_model, repeat_known_day, reset_strict_grid, slot
)
from tools.agc_cross_edition_scorecard import ah
import tools.benchmark_four_editions as src
from tools.agc_rolling import LETTUCE

CUT=slot("2022-05-27 23:55")
WIN, SUM="agc3_exp1","agc3_exp2"
RADS=("t_out","rh_out","rad","par_out","wind","rain","heat_em")
AFIELDS={"vents":("vent_lee","vent_wind"),"screens":("en_scr","blk_scr"),"rail":("pipe_low",)}
MODES={"none":(), **AFIELDS, "all3":sum(AFIELDS.values(),())}
hs=(1,6,12,24)
SEEN=[]
WORKBOOKS={
 WIN:LETTUCE/"1st Experiment/1st Experiment/TimeSeries_1stExperiment",
 SUM:LETTUCE/"2nd Experiment/2nd Experiment/TimeSeries",
}
PATH=Path(os.environ["TEMP"])/"agc3_actual_action_audit.json"
def finite(x): return isinstance(x,(float,int)) and math.isfinite(x)
def guard(x): return src._f(x,None)
def to_h(x,row): return [x[0], x[1], ah(*x)]


def make_audit(clim, controls, weather, rows, key, team):
    # Only recorded aligned values at support in the replay, no manufactured rows.
    out={"n_raw_pairs":0,"all_status":Counter(),"led_cmd_missing":0,"led_cmd_valid":0,
         "led_status_missing":0,"led_cmd_vs_status":Counter(),"missing_in_or_out_of_range":Counter(),
         "co2_status":Counter(),"night_cmd_status_par":defaultdict(list),"day_cmd_status":Counter(),
         "screen_position_at_night":defaultdict(Counter),"par_eval_only":True,"status_header": sorted(clim[next(iter(clim))]),
         "control_header": sorted(controls[next(iter(controls))]),
         "weather_header": sorted(weather[next(iter(weather))])}
    for r in rows:
        if r.imputed or (key==SUM and ((team=="reference") != (slot(r.ts)<CUT))):
            continue
        c=clim[r.ts]
        o=controls.get(r.ts,{})
        weather_row=weather[r.ts]
        out["n_raw_pairs"]+=1
        status=guard(c.get("AssimLight"))
        cmd=src.agc3_logged_led_command(o)
        out["led_cmd_valid" if cmd is not None else "led_cmd_missing"]+=1
        if status is None:
            out["led_status_missing"]+=1
        else:
            out["all_status"][str(status)]+=1
        co2=guard(c.get("CO2reg"))
        if co2 is not None:
            out["co2_status"][str(co2)]+=1
        for name, lo, hi in (("VentLee",0,100),("VentWind",0,100),("EnScr",0,100),
                              ("BlckScr",0,100),("Tpipe",0,130)):
            v=guard(c.get(name))
            if v is None or not lo<=v<=hi:
                out["missing_in_or_out_of_range"][name]+=1
        for name in ("Winddir","AbsHumOut","Rain","Pyrgeo","Iglob","PARout","Tout","Rhout","Windsp"):
            if guard(weather_row.get(name)) is None:
                out["missing_in_or_out_of_range"]["weather."+name]+=1
        if cmd is not None and status is not None:
            out["led_cmd_vs_status"][f"cmd{int(cmd>0)}status{int(status>0)}"]+=1
        if r.rad>100 and cmd is not None and status is not None:
            out["day_cmd_status"][f"cmd{int(cmd>0)}status{int(status>0)}"]+=1
        par=guard(c.get("PARin"))
        sig=guard(c.get("PARin_sigrow"))
        if r.rad<1 and r.par_out<1:
            for name in ("EnScr","BlckScr"):
                x=guard(c.get(name))
                if x is not None:
                    out["screen_position_at_night"][name][str(round(x))]+=1
            if par is not None and par>=0:
                statuses=f"cmd{int(cmd>0) if cmd is not None else 'NULL'}status{int(status>0) if status is not None else 'NULL'}"
                out["night_cmd_status_par"][statuses].append((par,sig if sig is not None and sig>=0 else None))
    out["co2_status"]={str(k):v for k,v in out["co2_status"].most_common(12)} | {
        "n_unique":len(out["co2_status"]),"n_numeric":sum(out["co2_status"].values())}
    out["night_cmd_status_par"]={
        k:{"n":len(v),"median_primary_par":median(x for x,y in v),
           "primary_par_gt10":sum(x>10 for x,y in v),
           "n_sig":len(s:=[y for x,y in v if y is not None]),
           "median_sig":median(s) if s else None}
        for k,v in out["night_cmd_status_par"].items()}
    return out


def evaluate(data, hw, crop, key, team):
    data, _ = reset_strict_grid(data)
    ticks = [slot(r.ts) for r in data]
    selected = {
        i for i in range(STEPS_DAY-1, len(data)-MAX)
        if (ticks[i] - ticks[0]) % 360 == (STEPS_DAY-1) % 360
        and ticks[i+MAX] - ticks[i-STEPS_DAY+1] == MAX + STEPS_DAY-1
        and not data[i].imputed
        and not any(data[i+h*12].imputed or data[i+h*12-288*((h+23)//24)].imputed for h in HOURS)
        and (key!=SUM or (ticks[i+288]<CUT if team=="reference" else ticks[i]>=CUT))
    }
    if not selected:
        raise ValueError((key,team,"no positive origin"))
    hc=EDITION_HARDWARE_SPECS[hw]
    # ReadMe equipment metadata: 150 reference vs 270 teams. Command not feedback.
    if team=="reference":
        hc=replace(hc, lamp_max_par_umol=150.0, lamp_max_elec_w_m2=hc.lamp_max_elec_w_m2*150/270)
    def sim():
        return UniversalMicroclimateSimulator(hc,create_crop_model(crop))
    states={}
    def cap(i, plant, mass, adj):
        if i in selected:
            states[i] = (deepcopy(plant), mass, adj)
    sim().run(data[:max(selected)+1],on_state=cap)
    points=[]
    for i in sorted(selected):
        initial=data[i]
        actual=data[i+1:i+289]
        drivers=list(repeat_known_day(data[i-287:i+1], initial, steps=288))
        rawactual=[replace(r, t_air=initial.t_air,rh_air=initial.rh_air,par_in=None,
                            co2_air=None, density=initial.density, imputed=True) for r in actual]
        for h in hs:
            points.append(dict(h=h,slot=ticks[i],T=actual[h*12-1].t_air,RH=actual[h*12-1].rh_air,
                               solar=actual[h*12-1].rad, predictions={}))
        for mode, x in MODES.items():
            trace=[]
            drive=[replace(a, **{k:getattr(r,k) for k in RADS + x + ("led","led_sp","hd_sp","heat_sp","vent_lee_sp")})
                   for a,r in zip(drivers,rawactual)]
            # Fog remains simulated via actual humidity-deficit command. T_adj
            # uses actual logged heat/vent commands, same in every scenario.
            sim().run(drive, closed_loop=False, initial=initial, age_steps=ticks[i]-ticks[0]+1,
                      resume=deepcopy(states[i]), trace=trace)
            for p in points[-len(hs):]:
                p["predictions"][mode]=trace[p["h"]*12-1][:2]
    return points


def metrics(f):
    k=["T_C","RH_pp","AH_g_m3"]
    return {m:{"rmse":math.sqrt(mean(a*a for a in x)), "bias":mean(x)} for m,x in zip(k,zip(*f))}


def summarize(data,pred=lambda p:True):
    out={}
    for h in hs:
        rooms={name:[x for x in points if x["h"]==h and pred(x)] for name,points in data.items()}
        rooms={n:p for n,p in rooms.items() if p}
        if not rooms: continue
        teams={n:{"n":len(q)} for n,q in rooms.items()}
        pooled={}
        for mode in MODES:
            all_e=[]
            for tm, points in rooms.items():
                e=[]
                for p in points:
                    T,RH=p["predictions"][mode]
                    e.append([T-p["T"],RH-p["RH"],ah(T,RH)-ah(p["T"],p["RH"])])
                teams[tm][mode]=metrics(e)
                all_e.extend(e)
            pooled[mode]=metrics(all_e)
        eq={m:{v:{kind:mean(z[m][v][kind] for z in teams.values()) for kind in ("rmse","bias")}
                for v in ("T_C","RH_pp","AH_g_m3")} for m in MODES}
        out[h]={"n":sum(len(q) for q in rooms.values()),"pooled":pooled,"equal_team":eq,"teams":teams}
    return out


def main():
    selected = [SUM,WIN] if len(sys.argv)==1 else sys.argv[1:]
    j={"provenance": {}, "replay": {}, "protocol": {
        "separation": "Standard 30h / contiguous 24+48h origin grid, summer early Reference only "
                      "24h targets before cutoff, summer 4 strict teams late origins; Monday summer omitted; "
                      "winter nonreference entire standard grid. Start T/RH/CO2 observed at origin only. "
                      "Future indoor T/RH/PAR/CO2 excluded as drivers. No fitting.",
        "actual_groups": MODES,"measured_weather_in_all_arms": RADS,
        "held_constant": "Actual logged LED command (never lamp feedback; unknown defaults off), actual "
                         "humidity deficit and heat/vent setpoints, first-known density, same initial state. "
                         "Reference lamp capacity 150 vs teams 270 based on raw ReadMe.",
        "fog": "All arms use same modeled humidity deficit threshold and output cap, no measured output. "
               "CO2 dose missing is represented with unchanged model zero, not factual no dosing.",
        "none": "Replays previous known day values for all three device groups; weather actual. "
                "Other non-selected groups repeat same past day. This is a confirmation/diagnostic replay, not forecast.",
        "vent": "Recorded window position; not flow. Screen positions are both internal. "
                "Rail water temperature not heat flux.",
        "evaluation": "Strong solar raw measurement at score endpoint >=350 W/m², dark <5 W/m². "
                      "Rows selected by standard benchmark; all raw selected device slots should be audited.",
        "cutoff_slot": CUT}}
    if PATH.exists():
        prior=json.loads(PATH.read_text(encoding="utf-8"))
        j["replay"]=prior.get("replay",{})
        j["provenance"]=prior.get("provenance",{})
    def save():
        PATH.write_text(json.dumps(j,indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf-8")
    for key in selected:
        directory=WORKBOOKS[key]
        align=lambda p: dict(src.agc3_grid_rows(src._read_xlsx_dicts(p),align=True))
        # Cache raw workbook lists only while processing one campaign.
        read=src._read_xlsx_dicts
        cache={}
        def cached(path):
            if path not in cache:
                cache[path]=read(path)
            return cache[path]
        src._read_xlsx_dicts=cached
        hw,crop,load=DATA[key]
        data=load(causal=True,led_input="logged_command",align_clock=True)
        wfile=directory/"Weather.xlsx"
        if not wfile.exists(): wfile=directory.parent/"Weather.xlsx"
        weather=align(wfile)
        out={}
        for team,(rows,_) in data.items():
            if team in REVIEW_EXCLUSIONS.get(key,{}): continue
            d=directory/team
            q=make_audit(align(d/"GreenhouseClimate.xlsx"), align(d/"GreenhouseControls.xlsx"),
                         weather, rows,key,team)
            out[team]=q
            print(key,team,"raw",q["n_raw_pairs"],"status",q["all_status"],"cmd",q["led_cmd_missing"],
                  "night",q["night_cmd_status_par"],"device_missing",q["missing_in_or_out_of_range"],flush=True)
        src._read_xlsx_dicts=read
        cache.clear()
        j["provenance"][key]=out
        save()
        outputs={}
        for team,(rows,_) in data.items():
            if team in REVIEW_EXCLUSIONS.get(key,{}) or (key==WIN and team=="reference"): continue
            outputs[team]=evaluate(rows,hw,crop,key,team)
            print(key,team,"replay",len(outputs[team])//len(hs),flush=True)
        split={"late_four_teams":{k:v for k,v in outputs.items() if k!="reference"},
               "early_reference":{k:v for k,v in outputs.items() if k=="reference"}} if key==SUM else {"winter_five_teams":outputs}
        j["replay"][key]={
            group:{"all":summarize(r),"strong":summarize(r,lambda t:t["solar"]>=350),
                   "dark":summarize(r,lambda t:t["solar"]<5)}
            for group,r in split.items()
        }
        save()
        for group,r in j["replay"][key].items():
            q=r["all"][24]
            print(group,q["n"],{k:[round(v.get("rmse"),3) for v in m.values()]
                                for k,m in q["equal_team"].items()},flush=True)

if __name__=="__main__":
    main()

