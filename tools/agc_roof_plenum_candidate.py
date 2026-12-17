"""Frozen roof-plenum condensation replay candidate (research only).

GreenLight / KASPRO model a distinct upper vapor compartment. Here its vapor
balance is reduced to quasi-steady state; this is NOT the full GreenLight
screen model. We change only the condensation pathway and associated cover
latent heat. Dry air flows, crop parameters and lamps remain unchanged.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from copy import deepcopy
from dataclasses import replace
from datetime import timedelta
import hashlib
import inspect
import json
import math
from pathlib import Path
from statistics import fmean
import sys
from textwrap import dedent

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics.agc_time import slot
from greenhouse_digital_twin.physics import universal_microclimate as native
from tools.agc3_weather_calendar_replay import WEATHER_WORKBOOKS
from tools.agc3_weather_timing_gate import SUMMER, WINTER, RELEASE, SUMMER_V1_SHA256, load_agc3_weather
from tools.agc_four_physics_forecast import DATA, REVIEW_EXCLUSIONS, reset_strict_grid
from tools.agc_measured_forcing_replay import eligible, measured_forcing

LEAK=0.00050  # Current base dry-air flow floor, m³ m⁻² s⁻¹.
H=288
ARMS=("base","plenum")
METRICS=("T_C","RH_pp","AH_gm3_from_RH","CO2_ppm","AH_gm3_raw")
SOURCES={
    "GreenLight":"https://doi.org/10.1016/j.biosystemseng.2020.03.010",
    "Greenhouses OpenModelica vapor balances":"https://greenhouses-library.readthedocs.io/en/latest/greenhouse.html",
    "WUR KASPRO screen layer transport":"https://edepot.wur.nl/409298#page=33",
}


def vapor_split(a_lower,a_out,a_sat,g_roof,b,g_lewis):
    # Eliminate the roof air balance with Gscreen=Groof*b/(1-b).
    # Test the unconstrained solution (condensation may not create vapor).
    # Condensation induces equal extra inflow from each side relative to
    # the dry-network equilibrium, in fractions b and (1-b). Exterior
    # 'from_exterior' can be reduced net export; not molecular provenance.
    # Q_cov uses all latent heat, lower-zone moisture receives only b.
    a_mix=b*a_lower+(1.-b)*a_out
    active=g_lewis if a_mix>a_sat else 0.
    inv_tot=(1.-b)/g_roof
    m_cover=active*max(0.,a_mix-a_sat)/(1.+active*inv_tot)
    a_top=a_mix-inv_tot*m_cover
    return a_top,m_cover,b*m_cover,(1.-b)*m_cover


def cover_plenum(t_air,ah_air,t_out,rh_out,wind,heat_em,se,sb,u_cov_scale,g_roof,b):
    # Existing radiative exterior and effective sensible screen/cover closure.
    cloud=max(0.,min(1.,(rh_out-55.)/40.))
    t_sky=t_out-10.*(1.-.65*cloud)
    if heat_em is not None and abs(heat_em)>.5:
        t_sky=t_out+max(-22.,min(4.,heat_em/4.6))
    scr_th=(1.-.47*se)*(1.-.50*sb)
    h_out=(2.8+1.2*max(.1,wind))*u_cov_scale
    h_rad=4.6*u_cov_scale
    t_cov=.5*(t_air+t_out)
    a_out=native._abs_hum(t_out,rh_out)
    for _ in range(3):
        h_bare=max(1.,1.86*abs(t_air-t_cov)**(1./3.))*u_cov_scale
        h_in=h_bare*scr_th
        a_top,m_cover,m_lower,m_out=vapor_split(
            ah_air,a_out,native._abs_hum(t_cov,100.),g_roof,b,h_bare/1206.
        )
        t_cov=(h_in*t_air+h_out*t_out+h_rad*t_sky+2450.*m_cover)/max(1.,h_in+h_out+h_rad)
    return h_in*(t_air-t_cov),m_lower,t_cov,t_sky,(a_top,m_cover,m_lower,m_out,b)


def diagnosed_class(candidate):
    src=dedent(inspect.getsource(native.UniversalMicroclimateSimulator.run))
    sha=hashlib.sha256(src.encode()).hexdigest()
    def sub(a,b):
        nonlocal src
        if src.count(a)!=1: raise RuntimeError(f"Native source drift: {a}")
        src=src.replace(a,b)
    sub("    resume=None,\n","    resume=None,\n    diagnostic=None,\n")
    old="        q_cov, m_cond, t_cov, _t_sky = solve_cover_node(\n            T, ah, r.t_out, r.rh_out, r.wind, r.heat_em, se, sb, u_scale_eff\n        )"
    if candidate:
        sub(old,"""        _roof=LEAK+p.k_vent*(.65*vl+.35*vw)*(.45+.35*r.wind)
        # Stable near shut windows, recover the exact legacy screen factor
        # using hypothetical all-open banks, not indoor outcomes.
        if _roof-LEAK>1.e-10:
            _b=(g_vent-LEAK)/(_roof-LEAK)
        else:
            _fully=exchange_inputs(hw,p,r,day_elapsed,se,sb,led,1.,1.)[2]
            _b=(_fully-LEAK)/(p.k_vent*(.45+.35*r.wind))
        _b=min(1.,max(0.,_b))
        # G_direct+G_roof*b == legacy G_vent: do not alter total dry exchange.
        assert abs(LEAK*(1.-_b)+_roof*_b-g_vent)<1.e-9
        q_cov,m_cond,t_cov,_t_sky,_route=cover_plenum(
            T,ah,r.t_out,r.rh_out,r.wind,r.heat_em,se,sb,u_scale_eff,_roof,_b
        )""")
    else:
        sub(old,old+"\n        _route=(ah,m_cond,m_cond,0.,1.)")
    sub("        rh_sim = _rh_from_ah(T, ah)\n",
        "        rh_sim = _rh_from_ah(T, ah)\n"
        "        if diagnostic is not None:\n"
        "            diagnostic.append((ah,*_route))\n")
    env=vars(native).copy()
    env.update(cover_plenum=cover_plenum,LEAK=LEAK)
    exec(compile(src,"<in-memory roof-plenum ablation>","exec"),env)
    model=type("RoofPlenumSimulator" if candidate else "RoofPlenumBaseline",
               (native.UniversalMicroclimateSimulator,),{"run":env["run"]})
    return model,sha


def self_test():
    for b in (0.,.05,.25,.75,.999,1.):
        for a,b0,cap in ((18.,8.,11.),(7.,12.,9.),(5.,5.,7.),(25.,26.,1.)):
            g,k=.0035,.004
            top,c,lo,out=vapor_split(a,b0,cap,g,b,k)
            assert c>=0 and abs(c-lo-out)<1.e-12
            assert abs(max(0,top-cap)*k-c)<1.e-12
            if b<1.:
                gs=g*b/(1.-b)
                assert abs(gs*(a-top)+g*(b0-top)-c)<1.e-12
    for a in (5.,11.,14.,25.):
        arg=(20.,a,12.,80.,1.,-30.,0.,0.,1.28)
        base=native.solve_cover_node(*arg)
        cand=cover_plenum(*arg,.006,1.)
        assert max(abs(x-y) for x,y in zip(base,cand[:4]))<1.e-12
    diagnosed_class(False)
    diagnosed_class(True)
    return {"open_screen_cover_parity":True,"screen_and_cover_mass_closure":True,
            "no_condensate_source_below_saturation":True}


def run_pair(seq,histories,ticks,indices,hw,crop,age0,forcing,models,team):
    chosen=set(indices)
    warm={}
    def make(arm):
        return models[arm](native.EDITION_HARDWARE_SPECS[hw],create_crop_model(crop))
    for arm in ARMS:
        snapshots={}
        def capture(i,c,m,a):
            if i in chosen: snapshots[i]=(deepcopy(c),m,a)
        make(arm).run(histories[:max(indices)+1],age_steps=age0,on_state=capture)
        assert set(snapshots)==chosen
        warm[arm]=snapshots
    points=[]
    for i in indices:
        origin=seq[i]
        future=seq[i+1:i+H+1]
        target=future[-1]
        driver=forcing(origin,future)
        assert all(r.imputed and r.co2_air is None and r.par_in is None and
                   r.t_air==origin.t_air and r.rh_air==origin.rh_air for r in driver)
        rec=dict(team=team,origin=ticks[i],target=slot(target.ts),rad=driver[-1].rad,
            screens=max(target.en_scr,target.blk_scr),
            actual=[target.t_air,target.rh_air,target.co2_air])
        for arm in ARMS:
            trace=[];diag=[]
            make(arm).run(driver,initial=origin,age_steps=age0+ticks[i]-ticks[0]+1,
                          resume=deepcopy(warm[arm][i]),trace=trace,diagnostic=diag)
            assert len(trace)==len(diag)==H
            rec[arm]=trace[-1]
            rec[arm+"_ah_raw"]=diag[-1][0]
            rec[arm+"_routing_24h"]=[sum(x[k]*300. for x in diag) for k in (2,3,4)]
            rec[arm+"_b_mean"]=fmean(x[5] for x in diag)
        points.append(rec)
    return points


def metrics(points):
    out={"n":len(points)}
    for arm in ARMS:
        e=defaultdict(list)
        for x in points:
            t,r,c=x[arm];tt,rr,cc=x["actual"]
            ah=native._abs_hum(tt,rr)
            vals=(t-tt,r-rr,native._abs_hum(t,r)-ah,
                  c-cc if cc is not None and 250<=cc<=1800 else None,x[arm+"_ah_raw"]-ah)
            for name,y in zip(METRICS,vals):
                if y is not None:e[name].append(y)
        out[arm]={k:dict(n=len(v),rmse=math.sqrt(fmean(y*y for y in v)),bias=fmean(v)) for k,v in e.items()}
        if points:
            out[arm]["mean_condensate_g_m2_per24h"]={k:fmean(x[arm+"_routing_24h"][j] for x in points)
                for j,k in enumerate(("cover_total","from_lower","from_exterior"))}
    return out


def summarize(points,n):
    assert len(points)==n
    return {tag:metrics(rr) for tag,f in (
              ("all",lambda x:True),("dark",lambda x:x["rad"]<5),("bright",lambda x:x["rad"]>=350),
              ("any_screen_ge50",lambda x:x["screens"]>=.5),
              ("both_screen_lt50",lambda x:x["screens"]<.5))
            if (rr:=[p for p in points if f(p)])}


def lettuce(key,models):
    hw,crop,load=DATA[key]
    raw=load_agc3_weather(WEATHER_WORKBOOKS[key],campaign=key,release_doi=RELEASE if key==SUMMER else None)
    alt=raw.aligned(expected_sha256=SUMMER_V1_SHA256) if key==SUMMER else None
    datasets=load(causal=True,led_input="logged_command",align_clock=True)
    ref=next(rs for k,(rs,_) in datasets.items() if k.casefold()=="reference")
    cut=min(slot(x.ts) for x in ref)+(max(slot(x.ts) for x in ref)-min(slot(x.ts) for x in ref))*2//3
    points=[]
    for name,(rs,_) in datasets.items():
        if name.casefold()=="reference" or name.casefold() in REVIEW_EXCLUSIONS.get(key,{}):continue
        seq,_=reset_strict_grid(rs)
        ticks,idx=eligible(seq)
        if alt is not None:
            idx=[i for i in idx if ticks[i]>=cut and all(alt.get(ticks[i]+j) for j in range(1,H+1))]
        if not idx:continue
        for r in seq:
            snap=raw.get(r.ts)
            if not r.imputed and (snap is None or any(getattr(r,k)!=v for k,v in snap.fields().items())):
                raise ValueError(f"Non-aligned loader baseline at {r.ts}")
        history=seq
        if alt is not None:
            earliest=min(raw.raw_records)
            history=[]
            for r in seq[:max(idx)+1]:
                a=alt.get(r.ts)
                if a:history.append(replace(r,**a.fields()))
                elif slot(r.ts)+alt.shift_slots < earliest:history.append(r)
                else:raise ValueError(f"Unexpected aligned weather gap at {r.ts}")
        def driver(origin,rs):
            if alt is not None:rs=[replace(r,**alt.get(r.ts).fields()) for r in rs]
            return list(measured_forcing(origin,rs))
        points+=run_pair(seq,history,ticks,idx,hw,crop,0,driver,models,name)
        print(key,name,len(idx),flush=True)
    if key==SUMMER:
        audit=ROOT/"docs/reports/AGC3_WEATHER_CALENDAR_REPLAY_20261217.json"
        check=json.loads(audit.read_text(encoding="utf-8-sig"))
        expected={(x["team"],x["origin"]):x for x in check["per_origin"] if x["origin"]>=check["cut"]}
        assert len(expected)==len(points)==56
        for r in points:
            y=expected[(r["team"],r["origin"])]
            assert r["target"]==y["target"] and r["rad"]==y["aligned_rad"]
            assert max(abs(a-b) for a,b in zip(r["base"],y["shifted_with_warmup"]))<1.e-10
    return {"source":(alt or raw).provenance(),"summary":summarize(points,56 if key==SUMMER else 144),
            "per_origin":points}


def pretrial(path,models):
    from tools.agc4_pretrial_validation import climate,translate,D0,STEP
    raw,n=climate(path)
    cols=("tout","rhout","iglob","windsp","rain","parout","pyrgeo","t_air","rh","co2",
          "scr_enrg","scr_blck","ligth_on","vent_lee","vent_wind","t_rail","par1","par2","par3","par4")
    valid=lambda r:all(isinstance(r.get(k),(int,float)) and math.isfinite(r[k]) for k in cols)
    good=sorted(t for t,r in raw.items() if valid(r))
    times=[good[0]+i*STEP for i in range((good[-1]-good[0])//STEP+1)]
    seq=[]
    for t in times:
        r=raw.get(t,{})
        if valid(r):
            prior=r
            seq.append(translate(r))
        else:
            if t-prior["date"]>timedelta(minutes=75):raise ValueError("Extended pretrial gap")
            seq.append(replace(translate({**prior,"date":t}),imputed=True))
    idx=[i for i,t in enumerate(times) if 288<=i<len(seq)-288 and t.hour%6==0 and t.minute==0
         and not any(x.imputed for x in seq[i-288:i+289])]
    def driver(origin,rs):
        return [replace(x,density=y.density) for x,y in zip(measured_forcing(origin,rs),rs)]
    points=run_pair(seq,seq,[slot(x.ts) for x in seq],idx,"agc4_dwarf_tomato","dwarf_tomato",
                    (times[0]-D0)//STEP,driver,models,"2023_pretrial")
    return {"source":{"workbook":str(path),"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"rows":n},
            "summary":summarize(points,244),"per_origin":points}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--edition",action="append",choices=(SUMMER,WINTER,"agc4_2023"))
    p.add_argument("--pretrial-workbook",type=Path,default=ROOT/"challenge documents"/"ClimateTimeseries.xlsx")
    p.add_argument("--output",type=Path)
    p.add_argument("--self-test-only",action="store_true")
    cli=p.parse_args()
    proof=self_test()
    if cli.self_test_only:
        print(proof)
        return
    if cli.output is None or cli.output.suffix.lower()!=".json" or cli.output.resolve().is_relative_to(ROOT/"docs/site"):
        p.error("Use a research output path outside docs/site")
    models={}
    for arm in ARMS: models[arm],src_sha=diagnosed_class(arm=="plenum")
    doc={"policy":"frozen zero-fit roof-zone quasi-steady condensation only; same observed-driver input to both arms; no forecast",
         "references":SOURCES,"proof_checks":proof,"source_run_sha256":src_sha,
         "routing_notes":"from_lower and from_exterior are incremental exchange responses vs the same dry network, not measured source composition; exterior response may be reduced net export",
         "campaigns":{}}
    for key in cli.edition or (SUMMER,WINTER,"agc4_2023"):
        one=pretrial(cli.pretrial_workbook,models) if key=="agc4_2023" else lettuce(key,models)
        doc["campaigns"][key]=one
        cli.output.write_text(json.dumps(doc,indent=2,allow_nan=False)+"\n",encoding="utf-8")
        print(key,"RESULT",json.dumps(one["summary"]["all"]),flush=True)


if __name__=="__main__":main()
