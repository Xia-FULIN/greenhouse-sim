"""Causal thermal-store initialization diagnostic. No future indoor readings, no parameter fitting."""
from __future__ import annotations
import argparse
from collections import Counter
from copy import deepcopy
from dataclasses import replace
import json
from math import sqrt
from pathlib import Path
from statistics import mean
import textwrap, inspect

from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics import universal_microclimate as core
from greenhouse_digital_twin.physics.agc_time import slot
from tools.agc4_pretrial_trend import grid
from tools.agc4_pretrial_validation import D0, STEP
from tools.agc_four_physics_forecast import repeat_known_day
from tools.agc_measured_forcing_replay import measured_forcing
from tools import agc_vent_floor_sensitivity as gate

def build_engine():
    src=textwrap.dedent(inspect.getsource(core.UniversalMicroclimateSimulator.run))
    a="    resume=None,"
    b="        q_mass = q_sol * 0.28 + p.h_mass * (T - T_mass) + 0.45 * (t_adj - T_mass)"
    assert src.count(a)==1 and src.count(b)==1
    src=src.replace(a,a+"\n    observed_mass_warmup=False,")
    src=src.replace(b,"        t_mass_driver = r.t_air if observed_mass_warmup and not r.imputed else T\n"+b.replace("(T - T_mass)","(t_mass_driver - T_mass)"))
    scope=dict(vars(core))
    exec(compile(src,"<agc_thermal_observed_initialization>","exec"),scope)
    return type("ObservedMassInit", (core.UniversalMicroclimateSimulator,), {"run":scope["run"]})
Engine=build_engine()

def values(r):
    t,h,c=r
    return [t,h,core._abs_hum(t,h)]

def metrics(p):
    return {label:{name:round(sqrt(mean((p0[label][i]-p0["actual"][i])**2 for p0 in p)),6)
                   for i,name in enumerate(("T","RH","AH"))}
            for label in ("replay","replay_warmup","forecast_repeated","forecast_warmup","persistence","yesterday")}

def one_team(rows,indices,age_of,hardware,crop,*,driver_rows=None,retain_recorded_density=False):
    corrected=driver_rows if driver_rows is not None else rows
    # Earlier observations only influence the thermal storage estimate at captured time i.
    snaps={False:{},True:{}}
    ii=set(indices)
    def factory():
        return Engine(hardware,create_crop_model(crop))
    for state in snaps:
        def capture(i,plant,mass,adj):
            if i in ii:snaps[state][i]=(deepcopy(plant),mass,adj)
        factory().run(corrected[:max(ii)+1],age_steps=age_of(0),on_state=capture,observed_mass_warmup=state)
    out=[]
    for i in indices:
        ori=rows[i]
        past=corrected[i-287:i+1]
        future=corrected[i+1:i+289]
        given=list(measured_forcing(ori,future))
        if retain_recorded_density:
            given=[replace(x,density=y.density) for x,y in zip(given,future)]
        historical=list(repeat_known_day(past,ori,288))
        traces={}
        for flag in snaps:
            for m,inp in (("replay",given),("forecast",historical)):
                tr=[]
                factory().run(inp,initial=ori,resume=deepcopy(snaps[flag][i]),age_steps=age_of(i+1),trace=tr)
                traces[m,flag]=tr
        for h in (1,6,24):
            j=h*12
            act=rows[i+j]; yy=rows[i+j-288]
            s=lambda r:values((r.t_air,r.rh_air,r.co2_air))
            out.append(dict(h=h,origin=slot(ori.ts),target=slot(act.ts),aligned_rad=future[j-1].rad,
                            actual=s(act),persistence=s(ori),yesterday=s(yy),
                            replay=values(traces["replay",False][j-1]),
                            replay_warmup=values(traces["replay",True][j-1]),
                            forecast_repeated=values(traces["forecast",False][j-1]),
                            forecast_warmup=values(traces["forecast",True][j-1]),mass_delta=snaps[True][i][1]-snaps[False][i][1]))
    return out

def write(out,doc):
    out.write_text(json.dumps(doc,indent=2,allow_nan=False)+"\n",encoding="utf8")

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output",type=Path,required=True)
    ap.add_argument("--only",action="append",choices=("pretrial","agc3_exp2","agc3_exp1","agc4"))
    arg=ap.parse_args()
    gate.one_team=one_team
    r={"method":"past observed air temperature drives only air-to-floor term in mass state reconstruction, no future observations, same unchanged physical rollout equations; repeated prior day = no future drivers, not weather forecast","campaigns":{}}
    for name in arg.only or ("pretrial","agc3_exp2","agc3_exp1"):
        if name=="pretrial":
            pts=gate.pretrial(*grid(Path("challenge documents/ClimateTimeseries.xlsx")))
        elif name=="agc4":
            from tools.agc_four_physics_forecast import DATA, reset_strict_grid
            from tools.agc_measured_forcing_replay import eligible
            from tools.agc_cross_edition_scorecard import REVIEW_EXCLUSIONS
            hw,crop,loader=DATA[name]
            pts=[]
            for team,(raw,_) in loader().items():
                if "reference" in team.casefold() or team.casefold() in REVIEW_EXCLUSIONS.get(name,{}):
                    continue
                rows,_=reset_strict_grid(raw)
                ticks,idx=eligible(rows)
                if not idx:
                    continue
                res=one_team(rows,idx,lambda i:ticks[i]-ticks[0],core.EDITION_HARDWARE_SPECS[hw],crop)
                pts.extend(dict(p,team=team) for p in res)
                print(name,team,len(idx),flush=True)
        else:
            pts,_=gate.agc3(name)
        r["campaigns"][name]={str(h):{tag:{"n":len(p),"metrics":metrics(p)} for tag,f in 
                                        (("all",lambda x:True),("dark",lambda x:x["aligned_rad"]<5),("bright",lambda x:x["aligned_rad"]>=350))
                                        if (p:=[q for q in pts if q["h"]==h and f(q)])} for h in (1,6,24)}
        print(name,json.dumps(r["campaigns"][name]["24"]["all"]),flush=True)
        write(arg.output,r)
if __name__=="__main__":
    main()

