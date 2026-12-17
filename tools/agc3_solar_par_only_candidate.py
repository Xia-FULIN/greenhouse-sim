"""Research: independent optical-channel fit, not a humidity/temperature fit."""
from collections import defaultdict
from dataclasses import replace
from pathlib import Path
from statistics import median,mean
from math import sqrt
import argparse
import json
from greenhouse_digital_twin.physics.agc_time import slot
from greenhouse_digital_twin.physics import universal_microclimate as core
from tools.agc3_weather_calendar_replay import load_agc3_weather, WEATHER_WORKBOOKS, eval_team, SUMMER, WINTER
from tools.agc_four_physics_forecast import DATA
from tools.agc_cross_edition_scorecard import ROOT, REVIEW_EXCLUSIONS

ORIGINAL_EXCHANGE=core.exchange_inputs
DOI="10.4121/21960932.v1"
SHA="7ee41e0f492ad7c5bc1d478e6015db44864a40dd25c37c4c4f0c8dca188b7451"

def fit_optics(ref, hw, corrected):
    ticks=[slot(r.ts) for r in ref]
    cut=min(ticks)+(max(ticks)-min(ticks))*2//3
    spec=core.EDITION_HARDWARE_SPECS[hw]
    params=core.MicroclimateParams()
    pairs=[]
    for q in ref:
        if q.imputed or slot(q.ts)>=cut or q.par_in is None or q.led!=0:
            continue
        w=corrected.get(q.ts)
        if w is None:continue
        r=replace(q,**w.fields())
        # Reduce obstruction and lamp uncertainty, not select residuals.
        if r.rad<250 or r.par_out<300 or r.en_scr>.10 or r.blk_scr>.10:
            continue
        sensor,*_=ORIGINAL_EXCHANGE(spec,params,r,(slot(q.ts)-min(ticks))/288,
                                    r.en_scr,r.blk_scr,0,r.vent_lee,r.vent_wind)
        if sensor>0 and r.par_in>=0:
            pairs.append((r.par_in,sensor))
    if len(pairs)<100: raise RuntimeError(f"Too few fit points: {len(pairs)}")
    scale=median(a/b for a,b in pairs)
    if not .1<=scale<=1.25: raise RuntimeError(f"Optical prior check failed: {scale}")
    return cut,scale,len(pairs),sqrt(mean((b-a)**2 for a,b in pairs)),sqrt(mean((scale*b-a)**2 for a,b in pairs))

def exchange_at_scale(scale):
    def f(hw,p,r,age,se,sb,led,vl,vw):
        a,b,c,d,e=ORIGINAL_EXCHANGE(hw,p,r,age,se,sb,led,vl,vw)
        lamp=led*hw.lamp_max_par_umol
        return lamp+scale*(a-lamp),lamp+scale*(b-lamp),c,d,e
    return f

def stat(points):
    answer={}
    for m in ("base","candidate","simple"):
        diff=[]
        for q in points:
            a,b=q["actual"][:2]; t,rh=q[m][:2]
            diff.append((t-a,rh-b,core._abs_hum(t,rh)-core._abs_hum(a,b)))
        answer[m]={"rmse":[sqrt(mean(x*x for x in z)) for z in zip(*diff)],
                   "bias":[mean(z) for z in zip(*diff)]}
    return dict(n=len(points),scores=answer)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--with-winter",action="store_true")
    a=p.parse_args()
    if a.output.resolve().is_relative_to(ROOT/"docs/site"):
        p.error("Only research outputs allowed")
    out={"note":"Scaled solar PAR only; actual solar heat term, equipment, hydraulic, and humidity parameters are unchanged. One summer early optical fit. No future indoor PAR inputs.", "campaigns":{}}
    for edition in (SUMMER,WINTER) if a.with_winter else (SUMMER,):
        hw,crop,load=DATA[edition]
        raw=load_agc3_weather(WEATHER_WORKBOOKS[edition],campaign=edition,release_doi=DOI)
        shifted=raw.aligned(expected_sha256=SHA) if edition==SUMMER else None
        teams=load(causal=True,led_input="logged_command",align_clock=True)
        if edition==SUMMER:
            ref=next(rows for k,(rows,_) in teams.items() if "reference" in k.casefold())
            cut,scale,n,prev,after=fit_optics(ref,hw,shifted)
            out["fit"]={"cut":cut,"scale":scale,"n":n,"PAR_RMSE_training":[prev,after]}
            print("fit",out["fit"],flush=True)
        metric="shifted_with_warmup" if shifted else "base"
        all_rows=[]
        for name,(rows,_) in teams.items():
            if "reference" in name.casefold() or name.casefold() in REVIEW_EXCLUSIONS.get(edition,{}):
                continue
            original=eval_team(rows,hw,crop,raw,shifted)
            core.exchange_inputs=exchange_at_scale(scale)
            try:
                modeled=eval_team(rows,hw,crop,raw,shifted)
            finally:
                core.exchange_inputs=ORIGINAL_EXCHANGE
            if len(original)!=len(modeled):raise RuntimeError("Support changed")
            for b,c in zip(original,modeled):
                if b["origin"]!=c["origin"] or b["actual"]!=c["actual"]:raise RuntimeError("Pairs don't align")
                if edition==SUMMER and b["origin"]<cut:continue
                all_rows.append(dict(campaign=edition,team=name,origin=b["origin"],target=b["target"],
                   aligned_rad=b.get("aligned_rad",b["target_rad"]),actual=b["actual"],base=b[metric],candidate=c[metric],simple=b["simple"]))
            print(edition,name,len(original),flush=True)
        bins={"all":all_rows,"bright":[q for q in all_rows if q["aligned_rad"]>=350],
              "dark":[q for q in all_rows if q["aligned_rad"]<5]}
        out["campaigns"][edition]={"cohorts":{k:stat(q) for k,q in bins.items() if q},"per_origin":all_rows}
        print(edition,out["campaigns"][edition]["cohorts"],flush=True)
        a.output.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__":
    main()
