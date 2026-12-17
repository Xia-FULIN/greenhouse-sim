"""Unfitted active-window geometry candidate; private physics clone only.

De Zwart 1996 §5 (pp. 87-89), geometry priors §6.3.2 and fully open orientation
from §6.2.1. WUR Tsafaras 2022 Eq. 3–5 for aggregating thermal sides.
This changes only active ventilation, not background leakage or CO2 guards.
"""
from __future__ import annotations
import argparse
import inspect
import json
from math import exp, expm1, hypot, radians, sin, sqrt
from pathlib import Path
import textwrap
from types import FunctionType

from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics import universal_microclimate as micro
from tools import agc_vent_floor_sensitivity as protocol

BASE=protocol.BASE
CANDIDATE="venlo_active_geometry"
ROOT=protocol.ROOT
ROOF_DEG=25.
SASH_DEG=30.
WIDTH_M=.9
LENGTH_M=2.
WINDOWS_PER_M2=1./12.8
NATIVE_LEAK=.0005

def active_flow(lee,windward,u,delta_T):
    ae=SASH_DEG*min(1.,max(0.,lee))
    be=SASH_DEG*min(1.,max(0.,windward))
    aperture=lambda a: WIDTH_M*max(0.,sin(radians(ROOF_DEG))-sin(radians(ROOF_DEG-a)))
    thermal=lambda a: .6*LENGTH_M/3.*sqrt(9.81/283.*abs(delta_T))*aperture(a)**1.5
    gw=.0012*be*exp(be/211.)
    gl=.0229*(-expm1(-ae/21.1))
    wind_flux=(gw+gl)*WIDTH_M*LENGTH_M*max(0.,u)
    return .5*WINDOWS_PER_M2*hypot(wind_flux,thermal(ae)+thermal(be))

def exchange(hw,p,r,age,se,sb,led,vl,vw,indoor):
    a,b,_,uc,s=micro.exchange_inputs(hw,p,r,age,se,sb,led,vl,vw)
    if hw.edition=="agc3_lettuce":
        block=(1.-.80*se**1.6)*(1.-.82*sb**1.6)
    else:
        block=(1.-.72*se**3)*(1.-.78*sb**3)
    return a,b,NATIVE_LEAK+active_flow(vl,vw,r.wind,indoor-r.t_out)*block,uc,s

def clone_factory():
    code=textwrap.dedent(inspect.getsource(micro.UniversalMicroclimateSimulator.run))
    call="exchange_inputs(hw, p, r, day_elapsed, se, sb, led, vl, vw)"
    trace_hook="        rh_sim = _rh_from_ah(T, ah)"
    if code.count(call)!=1 or code.count(trace_hook)!=1:
        raise RuntimeError("Production solver anchors changed")
    ns=dict(vars(micro),exchange_inputs=exchange)
    code=code.replace(call,call[:-1]+", T)")
    code=code.replace(trace_hook,trace_hook+"""
        ledger = getattr(self, "_research_flow_and_AH", None)
        if ledger is not None:
            ledger.append((g_vent, ah))
""")
    exec(compile(code,"<research_active_geometry>", "exec"),ns)
    return type("ResearchVentGeometry",(micro.UniversalMicroclimateSimulator,),{"run":ns["run"]})

def rebind(src,ns):
    return FunctionType(src.__code__,ns,src.__name__,src.__defaults__,src.__closure__)

def build_protocol():
    engine=clone_factory()
    def factory(hw,crop,mode):
        if mode==BASE:
            return protocol.factory(hw,crop,mode)
        if mode!=CANDIDATE:
            raise ValueError(mode)
        return engine(hw,create_crop_model(crop))
    ns=dict(vars(protocol),factory=factory,DYNAMIC_MODES=(BASE,CANDIDATE))
    for f in ("one_team","pretrial","agc3","metrics","meta"):
        ns[f]=rebind(getattr(protocol,f),ns)
    return ns

def official(ns,edition):
    hw,crop,loader=protocol.DATA[edition]
    kw={"causal":True} if edition=="agc2" else {}
    data=[]
    for team,(source,_) in loader(**kw).items():
        if "reference" in team.casefold() or team.casefold() in protocol.REVIEW_EXCLUSIONS.get(edition,{}):
            continue
        r,_=protocol.reset_strict_grid(source)
        ticks,idx=protocol.eligible(r)
        if not idx:
            continue
        result=ns["one_team"](r,idx,lambda i:ticks[i]-ticks[0],micro.EDITION_HARDWARE_SPECS[hw],crop)
        data.extend(dict(q,team=team,campaign=edition) for q in result)
        print(edition,team,len(idx),flush=True)
    return data

def tests():
    assert active_flow(0,0,20,20)==0.
    assert active_flow(.3,.3,0,0)==0.
    assert active_flow(.3,.3,0,5)>0.
    assert active_flow(0,.3,2,0)>active_flow(.3,0,2,0)>0.
    assert active_flow(.3,.3,4,5)>active_flow(.3,.3,2,5)>0.

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output",type=Path,required=True)
    ap.add_argument("--only",choices=("pretrial",protocol.SUMMER,protocol.WINTER,"agc4","agc1","agc2"),action="append")
    o=ap.parse_args()
    tests()
    ns=build_protocol()
    doc={"protocol":{
        "sources":["https://edepot.wur.nl/195238#page=98","https://edepot.wur.nl/195238#page=131",
                   "https://edepot.wur.nl/574800#page=4"],
        "assumptions":"One commercial Venlo prior: 25deg roof, sash 2m x .9m, 1 per 12.8m2 both sides, controls linearly map 0-100% to 0-30deg using a historical 5deg above-roof extreme. Geometry is NOT measured per edition. Vent area after insect net, wind reference height/boundary pressure, wind direction and two-sided opening assumptions are unknown. No parameter fitting. Report as candidate, not replacement.",
        "terms":"Separate thermal aperture and asymmetric wind function, combine as vector norm. Calculated with MODEL air temperature, never future measured indoor temperature. Retain fixed 1.8 m3/m2/h envelope leak, native closed screen attenuation for active ventilation, thermal/CO2/latent balances and all other parameters.",
        "evaluation":"Strict paired 24h warm measured weather/actions. Phase-corrected AGC3 summer and non-reference rooms, original others. Same prior-state seed and future forcing reusing leakage audit protocol. Includes weak and bright slices; no measured exchange truth and not forecast."
    },"campaigns":{}}
    for cohort in o.only or (protocol.SUMMER,protocol.WINTER,"pretrial","agc4"):
        if cohort=="pretrial":
            points=ns["pretrial"](*protocol.grid(ROOT/"challenge documents/ClimateTimeseries.xlsx"))
            p={}
        elif cohort in (protocol.SUMMER,protocol.WINTER):
            points,p=ns["agc3"](cohort)
        else:
            points=official(ns,cohort)
            p={}
        write={"weather_provenance":p,"metrics":ns["meta"](points),
               "24h_open_ge20":ns["metrics"](sel) if (sel:=[q for q in points if q["h"]==24 and
                   max(q["measured_lee_open"],q["measured_wind_open"])>=.2]) else None,
               "per_origin_24h":[q for q in points if q["h"]==24]}
        if cohort==protocol.SUMMER:
            write["original_baseline_parity"]=protocol.compare_summer_truth(points,ROOT/"docs/reports/AGC3_WEATHER_CALENDAR_REPLAY_20261217.json")
        doc["campaigns"][cohort]=write
        o.output.write_text(json.dumps(doc,indent=2,allow_nan=False)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()

