"""Exact RH reconstruction and paired temperature/water error decomposition."""
from __future__ import annotations
import argparse
from collections import defaultdict
from datetime import datetime,timedelta
import json
import math
from pathlib import Path
from random import Random
from statistics import mean

from greenhouse_digital_twin.physics.universal_microclimate import _abs_hum

BASE="native_1p8"
GEOM="venlo_active_geometry"
JOINT="open_geometry_plus_condensate_routing"
VARS=("T_C","RH_pp","AH_g_m3")

def F(t,a):
    # Intentionally unbounded for counterfactuals; real-vs-real RH reconstruction separately guards closure.
    return 100*a/_abs_hum(t,100.)

def split(act,pred):
    tr,ar=act["T_C"],act["AH_g_m3"]
    tm,am=pred["T_C"],pred["AH_g_m3"]
    rr=F(tr,ar); mm=F(tm,am); t_only=F(tm,ar); a_only=F(tr,am)
    eT=.5*((t_only-rr)+(mm-a_only))
    eA=.5*((a_only-rr)+(mm-t_only))
    err=pred["RH_pp"]-act["RH_pp"]
    assert abs(err-(eT+eA))<1e-8 and abs(rr-act["RH_pp"])<1e-8 and abs(mm-pred["RH_pp"])<1e-8
    return dict(T_error=tm-tr,AH_error=am-ar,RH_error=err,T_component=eT,water_component=eA,
        RH_actual_T_model_water=a_only-rr,RH_model_T_actual_water=t_only-rr,
        interaction=2*eT*eA,nonlinear_order_interaction=mm-t_only-a_only+rr)

def rms(vals):
    return math.sqrt(mean(x*x for x in vals))

def summary(rows):
    result={k:dict(bias=mean(r[k] for r in rows),rms=rms([r[k] for r in rows])) for k in rows[0]}
    result["joint_error_mse_identity"]={k:v for k,v in zip(("thermal","water","joint","total"),(
          mean(r["T_component"]**2 for r in rows),mean(r["water_component"]**2 for r in rows),
          mean(r["interaction"] for r in rows),mean(r["RH_error"]**2 for r in rows)))}
    assert abs(sum(list(result["joint_error_mse_identity"].values())[:3])-result["joint_error_mse_identity"]["total"])<1e-8
    result["n_opposite_sign"]=sum(r["T_component"]*r["water_component"]<0 for r in rows)
    return result

def day_of(k):
    return (datetime(1899,12,30)+timedelta(minutes=5*k)).date().isoformat()

def paired_ci(groups,key,arm,draws=4000):
    rng=Random(7210); p=list(groups)
    if len(p)<5:return None
    deltas=[]
    for i in range(draws):
        x=[z for g in rng.choices(p,k=len(p)) for z in groups[g]]
        deltas.append(rms([r[arm][key] for r in x])-rms([r[BASE][key] for r in x]))
    deltas.sort()
    return [deltas[int(fr*(len(deltas)-1))] for fr in (.025,.975)]

def compose(geom_points,joint_points):
    key=lambda r:(r["team"],r["origin"],r["target"])
    geom={key(r):r for r in geom_points}; joint={key(r):r for r in joint_points}
    assert len(geom)==len(geom_points) and len(joint)==len(joint_points) and geom.keys()==joint.keys()
    out=[]
    for k,a in sorted(geom.items()):
        b=joint[k]
        assert a["actual"]==b["actual"] and a["aligned_rad"]==b["aligned_rad"]
        for v in VARS:
            assert abs(a["predictions"][BASE][v]-b["predictions"][BASE][v])<1e-8
        result={m:split(a["actual"],p) for m,p in ((BASE,a["predictions"][BASE]),(GEOM,a["predictions"][GEOM]),(JOINT,b["predictions"][JOINT]))}
        out.append(dict(team=k[0],origin=k[1],target=k[2],day=day_of(k[2]),rad=a["aligned_rad"],**result))
    return out

def aggregate(rows):
    tag={"all":lambda r:True,"dark":lambda r:r["rad"]<5,"bright":lambda r:r["rad"]>=350}
    out={}
    for k,f in tag.items():
        pts=list(filter(f,rows))
        by=defaultdict(list)
        for x in pts:by[x["day"]].append(x)
        out[k]=dict(n=len(pts),days=len(by),
            arms={m:summary([p[m] for p in pts]) for m in (BASE,GEOM,JOINT)},
            exploratory_paired_day_block_rmse_delta_95={m:{key:paired_ci(by,key,m) for key in ("T_error","AH_error","RH_error")} for m in (GEOM,JOINT)})
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--geometry",type=Path,required=True)
    p.add_argument("--joint",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    read=lambda h:json.loads(h.read_text(encoding="utf-8-sig"))
    q=compose(read(a.geometry)["campaigns"]["agc3_exp2"]["per_origin_24h"],
              read(a.joint)["per_origin_24h"]["agc3_exp2"])
    d=dict(method="Symmetric exact decomposition, two orders averaged; 2*E[T_component*water_component] is a raw cross term, not centered covariance. No target used to choose models. Paired bootstrap clusters on target date; exploratory after screening and only one site/season.",regimes=aggregate(q),points=q)
    a.output.write_text(json.dumps(d,indent=2,allow_nan=False)+"\n",encoding="utf8")
    for k,a in d["regimes"].items():
        print(k,a["n"],a["days"])
        for m,b in a["arms"].items():
            print(m,{v:round(s["rms"],3) for v,s in b.items() if isinstance(s,dict) and "rms" in s},
                {i:round(o,3) for i,o in b["joint_error_mse_identity"].items()},b["n_opposite_sign"])
        print(a["exploratory_paired_day_block_rmse_delta_95"])
if __name__=="__main__":
    main()

