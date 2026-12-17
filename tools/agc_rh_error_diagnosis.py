"""Paired temperature and moisture decomposition for gated AGC3 replay.

Uses observed T only in a diagnostic RH recomputation; it is not a simulator
input or a forecast. Display T/RH reconstruct AH only for unclipped predictions.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import datetime, timedelta
import json
from math import isfinite, sqrt
from pathlib import Path
from statistics import mean, median

from greenhouse_digital_twin.physics.universal_microclimate import _abs_hum
from tools.agc_cross_edition_scorecard import ROOT


def state(archive_row):
    t, rh, *_ = archive_row
    if not all(isfinite(x) for x in (t, rh)) or not 0 <= rh <= 100:
        raise ValueError(f"Invalid T/RH: {archive_row!r}")
    return t, rh, _abs_hum(t, rh)


def diagnose(r, prediction="shifted_with_warmup"):
    t, rh, av = state(r["actual"])
    pt, prh, pv = state(r[prediction])
    true_pv=r.get(f"{prediction}_true_ah")
    if true_pv is not None:
        if not isfinite(true_pv) or true_pv < 0:
            raise ValueError(f"Invalid raw model AH: {true_pv}")
        pv=true_pv
    elif prh <= 5 or prh >= 100:
        raise ValueError("Clipped display RH cannot substitute for true model AH")
    rh_with_obs_t=100*pv/_abs_hum(t,100)
    rh_with_obs_ah=100*av/_abs_hum(pt,100)
    rh_model_unclipped=100*pv/_abs_hum(pt,100)
    return dict(rh_raw=prh-rh, temperature_only=rh_with_obs_ah-rh,
                water_only=rh_with_obs_t-rh,
                incremental_temperature=rh_model_unclipped-rh_with_obs_t,
                rh_simple=r["simple"][1]-rh,
                t=pt-t, ah=pv-av, raw_rh_valid=0<=rh_with_obs_t<=100)


def stats(pairs):
    errors=defaultdict(list)
    for _,x in pairs:
        for k,v in x.items():
            if k!="raw_rh_valid":
                errors[k].append(v)
    return {"n":len(pairs),"unclipped_oracle_range_count":sum(x["raw_rh_valid"] for _,x in pairs),
            "scores":{k:dict(rmse=sqrt(mean(x*x for x in v)),bias=mean(v),median=median(v),
                            n_positive=sum(d>0 for d in v),n_negative=sum(d<0 for d in v)) for k,v in errors.items()},
            "mse_cross_contribution":2*mean(x["water_only"]*x["incremental_temperature"] for _,x in pairs)}


def analyze(data):
    d0=datetime(1899,12,30)
    pts=[r for r in data["per_origin"] if r["origin"]>=data["cut"]]
    if len(pts)!=56 or len({(r["team"],r["origin"]) for r in pts})!=56:
        raise ValueError("Expected the same 56 previously designated, unique summer holdout origins.")
    pairs=[(r,diagnose(r)) for r in pts]
    def target_day(r):return (d0+timedelta(minutes=5*r["target"])).date().isoformat()
    filters={"all":lambda r:True, "bright_ge350":lambda r:r["aligned_rad"]>=350,
             "dark_lt5":lambda r:r["aligned_rad"]<5,
             "high_RH_ge90":lambda r:r["actual"][1]>=90,
             "all_except_2022_06_06":lambda r:target_day(r)!="2022-06-06",
             "bright_except_2022_06_06":lambda r:r["aligned_rad"]>=350 and target_day(r)!="2022-06-06"}
    out={k:stats(seq) for k,f in filters.items() if (seq:=[(r,x) for r,x in pairs if f(r)])}
    out["by_team"]={k:stats([(r,x) for r,x in pairs if r["team"]==k]) for k in sorted({r["team"] for r,_ in pairs})}
    out["by_bright_date"]={day:stats([(r,x) for r,x in pairs if r["aligned_rad"]>=350 and target_day(r)==day])
                          for day in sorted({target_day(r) for r,_ in pairs if r["aligned_rad"]>=350})}
    return out


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input",default=ROOT/"docs/reports/AGC3_WEATHER_CALENDAR_REPLAY_20261217.json",type=Path)
    ap.add_argument("--output",required=True,type=Path)
    a=ap.parse_args()
    if a.output.resolve().is_relative_to(ROOT/"docs/site"):
        ap.error("Only research outputs are allowed")
    j=analyze(json.loads(a.input.read_text(encoding="utf-8-sig")))
    a.output.write_text(json.dumps(j,indent=2)+"\n",encoding="utf-8")
    for label in ("all","bright_ge350","dark_lt5","high_RH_ge90"):
        d=j[label]
        print(label,d["n"],{v:(round(q["rmse"],3),round(q["bias"],3)) for v,q in d["scores"].items()})


if __name__=="__main__":
    main()
