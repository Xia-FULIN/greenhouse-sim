"""Read-only paired indoor-sensor sensitivity for corrected AGC3 summer."""
from __future__ import annotations

from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
import json
from math import isfinite, sqrt
from pathlib import Path
from statistics import mean

from greenhouse_digital_twin.physics.agc_time import slot
from greenhouse_digital_twin.physics.universal_microclimate import _abs_hum
from tools.agc3_weather_timing_gate import (
    RELEASE, SUMMER_V1_SHA256, load_agc3_weather, wall,
)
from tools.benchmark_four_editions import _f, _read_xlsx_dicts, agc3_grid_rows

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"agc_editions_1_2_3/agc3_2022/2nd Experiment/2nd Experiment"
REPORT=ROOT/"docs/reports"
CAMPAIGN="agc3_exp2"
BASE="native_1p8"
GEOM="venlo_active_geometry"
COMBO="open_geometry_plus_condensate_routing"
SIMPLE="prior_day_same_clock"
CHANNELS=("T_C", "RH_pp", "AH_g_m3")


def json_read(p):
    return json.loads(p.read_text(encoding="utf-8-sig"))


def sensor(climate,suffix):
    t=_f(climate.get("Tair"+suffix))
    h=_f(climate.get("Rhair"+suffix))
    if t is None or h is None or not (isfinite(t) and isfinite(h) and -20 < t < 60 and 0 < h <= 100.000001):
        return None
    h=min(h,100.)
    return [t,h,_abs_hum(t,h)]


def stats(e):
    b=mean(e)
    z=sorted(map(abs,e))
    return dict(mean=b,rmse=sqrt(mean(x*x for x in e)),centered_rmse=sqrt(mean((x-b)**2 for x in e)),
                mae=mean(z),max_abs=z[-1])


def compare(rows,left,right):
    return {name:stats([left(p)[i]-right(p)[i] for p in rows]) for i,name in enumerate(CHANNELS)}


def pred(p,mode):
    return [p["predictions"][mode][c] for c in CHANNELS]


def summary(rows,modes=()):
    paired=[p for p in rows if p["primary"] and p["sigrow"]]
    out={"n_total":len(rows),"n_paired":len(paired),
         "n_dates_paired":len({wall(p["target"])[:10] for p in paired})}
    if not paired: return out
    out["sigrow_minus_primary"]=compare(paired,lambda p:p["sigrow"],lambda p:p["primary"])
    out["dual_target_joint_RMSE_mathematical_min"]={
        c: out["sigrow_minus_primary"][c]["rmse"]/2 for c in CHANNELS}
    out["target_sensitivity"]={}
    for m in modes:
        fit={s:compare(paired,lambda p:pred(p,m),lambda p:p[s]) for s in ("primary","sigrow")}
        fit["sigrow_minus_primary_RMSE"]={c:fit["sigrow"][c]["rmse"]-fit["primary"][c]["rmse"] for c in CHANNELS}
        out["target_sensitivity"][m]=fit
    return out


def cohorts(rows,modes=()):
    tags={"all":rows,"bright350":[p for p in rows if p["aligned_rad"]>=350],
          "dark5":[p for p in rows if p["aligned_rad"]<5],
          "mid":[p for p in rows if 5<=p["aligned_rad"]<350]}
    return {tag:summary(p,modes) for tag,p in tags.items()}


def block_deletion(points):
    """Report range of combo-minus-native deltas with an entire date/team removed."""
    if not points or COMBO not in points[0]["predictions"]:
        return {}
    cohorts={"all":points,"bright350":[p for p in points if p["aligned_rad"]>=350],
             "dark5":[p for p in points if p["aligned_rad"]<5]}
    out={}
    for tag,rows in cohorts.items():
        q=[p for p in rows if p["primary"] and p["sigrow"]]
        group=lambda p,x: p["target_time"][:10] if x=="date" else p["team"]
        out[tag]={}
        for axis in ("date","team"):
            groups=sorted({group(p,axis) for p in q})
            result={}
            for g in groups:
                data=[p for p in q if group(p,axis)!=g]
                if not data:continue
                result[g]={"n":len(data),"targets":{}}
                for label in ("primary","sigrow"):
                    a=compare(data,lambda p:pred(p,BASE),lambda p:p[label])
                    b=compare(data,lambda p:pred(p,COMBO),lambda p:p[label])
                    result[g]["targets"][label]={c:b[c]["rmse"]-a[c]["rmse"] for c in CHANNELS}
            out[tag][axis]=result
    return out


def read_sensors(teams):
    series={}; footprints={}
    for team in teams:
        path=SRC/"TimeSeries"/team/"GreenhouseClimate.xlsx"
        audit={}
        raw=agc3_grid_rows(_read_xlsx_dicts(path),align=True,audit=audit)
        series[team]={slot(d): (sensor(q,""),sensor(q,"_sigrow")) for d,q in raw}
        footprints[team]={"sha256":sha256(path.read_bytes()).hexdigest(),"grid":audit}
    return series,footprints


def lag_check(series,lo,hi):
    lags=(-12,-6,-3,-1,0,1,3,6,12)
    out={}
    for t,s in series.items():
        # Compare the same primary slots for every offset; never apply any inferred offset.
        fixed=[k for k,(p,_) in s.items() if lo<=k<=hi and p is not None
               and all(k+j in s and s[k+j][1] is not None for j in lags)]
        out[t]={"n_equal_support":len(fixed),"sigrow_minus_primary_by_sigrow_offset_minutes":{}}
        if fixed:
            for j in lags:
                v=[(s[k][0],s[k+j][1]) for k in fixed]
                out[t]["sigrow_minus_primary_by_sigrow_offset_minutes"][str(j*5)]=compare(
                    v,lambda x:x[1],lambda x:x[0])
    return out


def validate_anchor(a,b):
    if a is None or max(abs(x-b[k]) for x,k in zip(a,CHANNELS))>2e-6:
        raise ValueError("Bench primary outcome failed exact/raw tolerance check")


def indexed(rows):
    a={(p["team"].casefold(),p["origin"],p["target"]):p for p in rows}
    if len(a)!=len(rows): raise ValueError("Duplicate simulation anchor")
    return a


def provenance_flags(points,cal,weather):
    q=[cal[(p["team"],p["origin"],p["target"])] for p in points]
    times=set()
    for p in points: times.update(range(p["origin"]+1,p["target"]+1))
    counts=Counter(); lag_n=0
    for i in times:
        x=weather.get(i)
        if x is not None:
            lag_n+=1
            counts.update("imputed:"+k for k in x.imputed_fields)
            counts.update("clamped:"+k for k in x.clamped_fields)
    return {"n_unique_rollout_grid_slots":len(times),"n_corrected_weather_covered":lag_n,
            "n_records_imputed_or_clamped_by_field":dict(counts),
            "n_anchors_with_prior_indoor_gap_reconstruction":sum(x["n_prior_indoor_nonraw"]>0 for x in q),
            "n_anchors_with_any_alternate_weather_fill":sum(x["n_alternate_filled"]>0 for x in q),
            "n_anchors_with_pre_alignment_warmup_records":sum(x["n_warmup_records_before_corrected_coverage"]>0 for x in q),
            "not_measured":["co-located traceable indoor reference", "sensor heights and response-time/averaging metadata",
              "net under-cover shortwave or local vent-plane wind","actual ventilation flow",
              "metered fog flow","metered CO2 mass","independent per-compartment LED power for stuck feedback"]}


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--combined",type=Path)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    if a.output.suffix.lower()!=".json" or a.output.resolve().is_relative_to(ROOT/"docs/site"):
        p.error("research JSON only")
    calendar_path=REPORT/"AGC3_WEATHER_CALENDAR_REPLAY_20261217.json"
    geometry_path=REPORT/"AGC_VENLO_ACTIVE_GEOMETRY_CANDIDATE_20261217.json"
    calendar=json_read(calendar_path)
    geom=indexed(json_read(geometry_path)["campaigns"][CAMPAIGN]["per_origin_24h"])
    teams=sorted({k[0] for k in geom})
    if teams!=["cva","digital-cucumbers","koala","veggie-might"] or len(geom)!=56:
        raise ValueError("Incorrect benchmark cohort")
    cal=indexed([p for p in calendar["per_origin"] if p["team"] in teams and p["origin"]>=calendar["cut"]])
    if cal.keys()!=geom.keys(): raise ValueError("Calendar/geometry anchor mismatch")
    w=load_agc3_weather(SRC/"Weather.xlsx",campaign=CAMPAIGN,release_doi=RELEASE).aligned(
        expected_sha256=SUMMER_V1_SHA256)
    series,raw=read_sensors(teams)
    modes=[BASE,GEOM,SIMPLE]
    combined=None
    if a.combined:
        combined=indexed(json_read(a.combined)["per_origin_24h"][CAMPAIGN])
        if combined.keys()!=geom.keys(): raise ValueError("Combined/geometry anchor mismatch")
        modes.append(COMBO)
    pts=[]
    for k,g in sorted(geom.items()):
        t,i,j=k
        pri,sig=series[t].get(j,(None,None))
        validate_anchor(pri,g["actual"])
        rad=w.get(j).fields()["rad"]
        if abs(rad-g["aligned_rad"])>1e-8:
            raise ValueError("Target radiation does not match the fingerprinted weather clock")
        base={m:g["predictions"][m] for m in (BASE,GEOM)}
        naive=cal[k]["simple"]
        base[SIMPLE]=dict(zip(CHANNELS,[naive[0],naive[1],_abs_hum(*naive[:2])]))
        if combined:
            c=combined[k]
            validate_anchor(pri,c["actual"])
            if max(abs(g["predictions"][BASE][metric]-c["predictions"][BASE][metric]) for metric in CHANNELS)>2e-6:
                raise ValueError("Matched combined audit is not using the same baseline")
            base[COMBO]=c["predictions"][COMBO]
        pts.append(dict(team=t,origin=i,target=j,target_time=wall(j),aligned_rad=rad,primary=pri,sigrow=sig,predictions=base))
    scores=cohorts(pts,modes)
    if [scores[s]["n_total"] for s in ("all","bright350","dark5")]!=[56,17,16]:
        raise ValueError("Incorrect endpoint brightness grouping")
    t0=min(p["target"] for p in pts);t1=max(p["target"] for p in pts)
    fine=[]
    for t,s in series.items():
        for j,(pri,sig) in s.items():
            if t0<=j<=t1 and (z:=w.get(j)) is not None and pri:
                fine.append(dict(team=t,target=j,aligned_rad=z.fields()["rad"],primary=pri,sigrow=sig))
    input_files=(geometry_path,calendar_path)+((a.combined,) if a.combined else ())
    out={"protocol":{
      "primary":"Raw Tair/Rhair in WUR GreenhouseClimate.xlsx; matches benchmark outcomes. Alternate Tair_sigrow/Rhair_sigrow never appears as a forcing, fit target, or timestamp correction.",
      "sampling":"Same benchmark 56 targets and same model predictions; alternate-target comparison only on matched finite T+RH. Bright corrected external solar >=350 W/m², dark <5 W/m².",
      "ah":"T/RH-derived absolute humidity: both sensor readings must come from the same instrument stream and matched timestamp. RH percentage points; AH g/m³.",
      "timing":"Both channels share the Excel row timestamp. Sub-2-s export jitter snapped by existing reader; no temporal interpolation or rematching. Lag sensitivity +/-60min on identical comparable raw samples, diagnostic only.",
      "interpretation":"Difference contains location gradients, shielding/ventilation, calibration, representativeness and timing. No grounds to call either truth or to identify iid sensor variance. The joint two-target mathematical bound is one-half their difference RMSE, not a physical or irreducible model error floor. Both sensors may share bias.",
      "known_future_forcing":"Conditional replay uses the realized outside/actuator histories; not issuance-time forecast. No net crop energy, metered fog or physically measured airflow from window positions.",
      "instrument_scope":"WUR experiment describes 5-minute recorded climate and actuators, but publication does not establish co-location or traceable calibration for these two exported channels.",
      "sources":{"release":"https://doi.org/10.4121/21960932.v1","paper":"https://www.mdpi.com/1424-8220/23/6/2929"}},
      "sha256_inputs":{x.name:sha256(x.read_bytes()).hexdigest() for x in input_files},
      "weather":w.provenance(),"indoor":raw,"forcing_evidence":provenance_flags(pts,cal,w),
      "benchmark_24h":scores,
      "block_deletion_combo_minus_native_24h":block_deletion(pts),
      "benchmark_24h_by_team":{t:cohorts([p for p in pts if p["team"]==t],modes) for t in teams},
      "all_raw_5_min_same_target_date_span":dict(first=wall(t0),last=wall(t1),pooled=cohorts(fine),
         by_team={t:cohorts([p for p in fine if p["team"]==t]) for t in teams}),
      "clock_sensitivity_raw_late":lag_check(series,t0,t1),
      "per_origin_24h":pts}
    a.output.write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=2)+"\n",encoding="utf8")
    for n,s in scores.items():
        print(n,s["n_total"],s["n_paired"], {k:[round(v["mean"],3),round(v["rmse"],3)] for k,v in s["sigrow_minus_primary"].items()},flush=True)
        for m,ms in s["target_sensitivity"].items():
            print(" ",m,[[round(ms[x][c]["rmse"],3) for c in CHANNELS] for x in ("primary","sigrow")],flush=True)


if __name__=="__main__":
    main()
