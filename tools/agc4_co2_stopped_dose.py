"""Auditable AGC4 stopped-CO2-dose replay, not a physical leakage fit.

The atmospheric concentration and respiratory/adjacent fluxes are unobserved.
Reported "dilution" is a held-out indoor-response comparison using measured
forcings and the same dark crop uptake equation, not a tracer experiment.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
from datetime import date, datetime, timedelta
from hashlib import sha256
import json
from math import expm1, isfinite, sqrt
from pathlib import Path
from random import Random
from statistics import mean, median
from types import SimpleNamespace

from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics.universal_microclimate import (
    EDITION_HARDWARE_SPECS, MicroclimateParams, exchange_inputs,
)

P=MicroclimateParams()
HW=EDITION_HARDWARE_SPECS["agc4_dwarf_tomato"]
TEAMS=("reference","ideas","trigger","mugrow","agrifusion","tomatonuts")
STEPS=12
DT=300.
STEP=timedelta(seconds=DT)
START=date(2024,9,3)
TIME_TEST=date(2024,10,15)
BG=(400.,420.,440.)
HEIGHT=(P.h_mean,6.4)
METHODS=("persistence","native_fixed","native_fixed_no_co2_guard","wind_kassim_keep_co2_guard",
         "wind_kassim_no_co2_guard","wind_kassim_screen_path_no_co2_guard","wind_dezwart_no_co2_guard")
NATIVE_LEAK=.0005
CO2_GUARD=.00045
SOURCE_NAMES=(
    "compartment/co2_concentration",
    "compartment/co2_actuation_state",
    "compartment/co2_dosage_minutes_cumulative",
    "compartment/lamps_activation_percentage",
    "compartment/window_position_lee_side",
    "compartment/window_position_wind_side",
    "compartment/screen_energy/screen_position",
    "compartment/screen_blackout/screen_position",
    "dwarf_tomato/plant_density",
)
WEATHER_NAMES=("weather/radiation_global","weather/rain_state","weather/wind_speed","weather/par.outside")


def real(x):
    try:
        v=float(x)
        return v if isfinite(v) else None
    except (TypeError,ValueError):
        return None


def read(path, names):
    dup=set()
    table={}
    with path.open(newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f)
        if not reader.fieldnames or any(k not in reader.fieldnames for k in ("time",*names)):
            raise ValueError(f"Missing official source column in {path}")
        for r in reader:
            t=datetime.fromisoformat(r["time"].strip())
            if t.tzinfo is None:
                raise ValueError(f"Expected timestamp UTC offset in {path}")
            if t in table:
                dup.add(t)
            table[t]=tuple(real(r[k]) for k in names)
    for t in dup:
        table.pop(t)
    return table,len(dup)


def select(path,w):
    table,dups=read(path,SOURCE_NAMES)
    counts=Counter()
    for t,row in table.items():
        n=table.get(t+STEP)
        if n and row[1]==n[1]==2. and row[2] is not None and n[2] is not None and n[2]>row[2]:
            counts["counter_increment_despite_both_endpoint_states_2"]+=1
    density=42.
    for t,r in sorted(table.items()):
        if r[-1] is not None and r[-1]>0:
            density=r[-1]
        # Exclude midnight resets, repeated autumn time if origin offsets differ
        # from local target, and overlapping groups in the same compartment.
        if t.minute or t.second or t.hour==23:
            continue
        ticks=[t+j*STEP for j in range(STEPS+1)]
        if any(st not in table or st not in w for st in ticks):
            counts["missing_join_or_nonconsecutive"]+=1
            continue
        raw=[table[st][:-1] for st in ticks]
        weather=[w[st] for st in ticks]
        if any(None in seq for seq in (*raw,*weather)):
            counts["missing_selected_field"]+=1
            continue
        if any(rad>=5 or rain!=0 for rad,rain,_,_ in weather):
            counts["outside_not_dry_and_dark"]+=1
            continue
        if any(s!=2 or led>0 or max(vl,vw)>5. or min(vl,vw)<0.
               for _,s,_,led,vl,vw,_,_ in raw):
            counts["valve_lamp_or_windows_not_eligible"]+=1
            continue
        if len({row[2] for row in raw})!=1:
            counts["counter_changed"]+=1
            continue
        if any(max(q[i] for q in raw)-min(q[i] for q in raw)>5. for i in (6,7)):
            counts["screen_position_changed"]+=1
            continue
        co2=[q[0] for q in raw]
        if not 250.<=co2[0]<=1800.:
            counts["invalid_origin_sensor"]+=1
            continue
        yield {
            "origin":t.isoformat(),"local_day":str(t.date()),"time_test":t.date()>=TIME_TEST,
            "closed_exact":not any(max(q[4],q[5]) for q in raw),
            "screen_open":not any(max(q[6],q[7])>5. for q in raw),
            "screen_energy_any_ge90":any(q[6]>=90. for q in raw),
            "screen_blackout_any_ge90":any(q[7]>=90. for q in raw),
            "past_only_signal":co2[0]>=520.,
            "strong_signal":co2[0]>=520. and min(co2)>=460.,
            "co2_actual_ppm":co2,"screen_energy_pct":[q[6] for q in raw],
            "screen_blackout_pct":[q[7] for q in raw],"lee_pct":[q[4] for q in raw],
            "windward_pct":[q[5] for q in raw],"outside_wind_m_s":[q[2] for q in weather],
            "outside_par_umol_m2_s":[q[3] for q in weather],"outside_rad_W_m2":[q[0] for q in weather],
            "counter_minutes":raw[0][2],"origin_density_plants_per_m2":density,
            "mean_wind_m_s":mean(q[2] for q in weather),"age_days":(t.date()-START).days+t.hour/24.,
        }, None
    yield None, {"dup_timestamps":dups,"raw_unique":len(table),**counts}


def drivers(case):
    age=case["age_days"]
    plant=create_crop_model("dwarf_tomato")
    density=case["origin_density_plants_per_m2"]
    c0=case["co2_actual_ppm"][0]
    for j in range(1,STEPS+1):
        se=case["screen_energy_pct"][j]/100.
        sb=case["screen_blackout_pct"][j]/100.
        lee=case["lee_pct"][j]/100.
        windward=case["windward_pct"][j]/100.
        rad=case["outside_rad_W_m2"][j]
        wind=max(0.,case["outside_wind_m_s"][j])
        wx=SimpleNamespace(rad=rad,wind=wind,par_out=max(0.,case["outside_par_umol_m2_s"][j]),density=density)
        _,par,native,_,_=exchange_inputs(HW,P,wx,age+j/288.,se,sb,0.,lee,windward)
        # Dwarf-tomato native CO2 uptake is driven only by age/density/PAR;
        # do not pass future indoor T, RH, brightness or CO2. Constant placeholder
        # T/HD affects unrelated crop calculations, not the returned uptake.
        plant_out=plant.step(t_air_c=20.,hd_gm3=0.,co2_ppm=c0,par_canopy_umol=par,
                            density=density,growing_area_ratio=HW.growing_area_ratio,
                            day_elapsed=age+j/288.,dt_s=DT)
        uptake=545.*plant_out.co2_uptake_g_m2_s
        active=max(0.,native-NATIVE_LEAK)
        kassim_background=.30*max(1.,wind)/3600.
        dezwart_background=.45*wind/3600.
        screen_path=(1.-.72*se**3)*(1.-.78*sb**3)
        g_c={
            "native_fixed":max(CO2_GUARD,native*P.k_co2_v),
            "native_fixed_no_co2_guard":native*P.k_co2_v,
            "wind_kassim_keep_co2_guard":max(CO2_GUARD,(active+kassim_background)*P.k_co2_v),
            "wind_kassim_no_co2_guard":(active+kassim_background)*P.k_co2_v,
            "wind_kassim_screen_path_no_co2_guard":(active+screen_path*kassim_background)*P.k_co2_v,
            "wind_dezwart_no_co2_guard":(active+dezwart_background)*P.k_co2_v,
        }
        yield uptake,g_c


def step(c,bg,g,uptake,h):
    if g==0:
        return min(1500.,max(280.,c-uptake*DT/h))
    alpha=-expm1(-g*DT/h)
    return min(1500.,max(280.,c+(bg-c)*alpha-uptake*alpha/g))


def replay(case, forcing, bg, height):
    c0=case["co2_actual_ppm"][0]
    out={"persistence":[c0]*(1+STEPS)}
    for k in METHODS[1:]:
        out[k]=[c0]
        for sink,flows in forcing:
            out[k].append(step(out[k][-1],bg,flows[k],sink,height))
    return out


def fold_id(height,background):
    return f"H{height:g}_bg{background:g}"


def score(rows, key, horizons=(15,30,60)):
    out={}
    if not rows:
        return out
    for h in horizons:
        j=h//5
        actual=[r["co2_actual_ppm"][j] for r in rows]
        target_change=[actual[i]-r["co2_actual_ppm"][0] for i,r in enumerate(rows)]
        d={"n":len(rows),"days":len({r["local_day"] for r in rows}),
           "med_actual_change_ppm":median(target_change),
           "actual_drop_gt10":sum(x< -10. for x in target_change),"actual_rise_gt10":sum(x>10. for x in target_change),
           "models":{}}
        for m in METHODS:
            pred=[r["prediction_ppm"][key][m][j] for r in rows]
            err=[p-a for p,a in zip(pred,actual)]
            by_day=defaultdict(list)
            for r,e in zip(rows,err):
                by_day[r["local_day"]].append(e*e)
            dc=[mean(z) for z in by_day.values()]
            d["models"][m]={
                "rmse_ppm":sqrt(mean(e*e for e in err)),"mae_ppm":mean(abs(e) for e in err),
                "error_bias_ppm":mean(err),"equal_day_rmse_ppm":sqrt(mean(dc)),
                "median_predicted_change_ppm":median(p-r["co2_actual_ppm"][0] for p,r in zip(pred,rows)),
            }
        out[str(h)]=d
    return out


def day_block_rmse_delta(rows,key,method,h=60,draws=2000):
    grouped=defaultdict(lambda:[0.,0.,0])
    i=h//5
    for r in rows:
        a=r["co2_actual_ppm"][i]
        p=r["prediction_ppm"][key]
        agg=grouped[r["local_day"]]
        agg[0]+=(p["native_fixed"][i]-a)**2
        agg[1]+=(p[method][i]-a)**2
        agg[2]+=1
    vals=list(grouped.values())
    if len(vals)<5:
        return None
    rng=Random(261217)
    deltas=[]
    for _ in range(draws):
        take=rng.choices(vals,k=len(vals))
        n=sum(z[2] for z in take)
        deltas.append(sqrt(sum(z[1] for z in take)/n)-sqrt(sum(z[0] for z in take)/n))
    deltas.sort()
    return {"delta_rmse_percentile_95_ppm":[deltas[int(.025*draws)],deltas[int(.975*draws)-1]],
            "cluster":"workbook local day across compartments","days":len(vals),"draws":draws}


def self_test():
    from math import exp,isclose
    for g in (0.,1e-12,.0005):
        assert isclose(step(660.,420.,g,0.,4.2),420.+240.*exp(-g*DT/4.2),abs_tol=1.e-10)
    assert isclose(step(660.,420.,0.,.03,4.2),660.-.03*DT/4.2,abs_tol=1.e-10)
    assert 1.8/3600*.835<CO2_GUARD
    assert .30*max(1.,6.)/3600*.835<CO2_GUARD
    for bg in BG:
        for h in HEIGHT:
            g=.00045
            c0=810.
            c=c0
            for j in range(1,28*288+1):
                nxt=step(c,bg,g,0.,h)
                assert bg-1.e-12 <= nxt <= c+1.e-12
                c=nxt
                expected=bg+(c0-bg)*exp(-g*DT*j/h)
                assert isclose(c,expected,abs_tol=2.e-10)
            assert isclose(c,bg,abs_tol=2.e-10)
    from copy import deepcopy
    fixture=dict(co2_actual_ppm=[660.]+[610.]*STEPS,age_days=45.,
                 origin_density_plants_per_m2=42.,
                 screen_energy_pct=[85.]*13,screen_blackout_pct=[0.]*13,
                 lee_pct=[0.]*13,windward_pct=[0.]*13,outside_wind_m_s=[1.0]*13,
                 outside_rad_W_m2=[0.]*13,outside_par_umol_m2_s=[0.]*13)
    corrupted=deepcopy(fixture)
    corrupted["co2_actual_ppm"][1:]=[1900.]*STEPS
    assert list(drivers(fixture))==list(drivers(corrupted))
    assert replay(fixture,list(drivers(fixture)),420.,4.2)==replay(corrupted,list(drivers(corrupted)),420.,4.2)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input-dir",type=Path,default=Path("autonomous_greenhouse_challenge4_timeseries/timeseries"))
    ap.add_argument("--output",type=Path)
    ap.add_argument("--self-test-only",action="store_true")
    a=ap.parse_args()
    self_test()
    if a.self_test_only:
        print("Analytic step, zero-flow limit, source-free convergence at all backgrounds/heights, original CO2 guard and future indoor masking checks passed.")
        return
    if a.output is None:
        ap.error("--output required")
    wpath=a.input_dir/"weather.csv"
    w,dups=read(wpath,WEATHER_NAMES)
    inventory={"weather":{"raw_unique":len(w),"dup_timestamps":dups,"sha256":sha256(wpath.read_bytes()).hexdigest()}}
    all_cases=[]
    for team in TEAMS:
        path=a.input_dir/f"{team}.csv"
        for c,inv in select(path,w):
            if inv is not None:
                inventory[team]={"sha256":sha256(path.read_bytes()).hexdigest(),**inv}
                continue
            forc=list(drivers(c))
            c["team"]=team
            c["predicted_native_dark_uptake_total_ppm_if_zero_flow"]=sum(u for u,g in forc)*DT/P.h_mean
            c["mean_effective_conductances_m3_m2_h"]={k:3600.*mean(g[k] for _,g in forc) for k in METHODS[1:]}
            c["prediction_ppm"]={
                fold_id(h,bg):replay(c,forc,bg,h) for h in HEIGHT for bg in BG
            }
            all_cases.append(c)
        print(team, "eligible cases",sum(c["team"]==team for c in all_cases),flush=True)
    exact=[c for c in all_cases if c["closed_exact"]]
    strong=[c for c in exact if c["strong_signal"]]
    subsets={
        "all_exact_closed":exact,
        "strong_exact_closed":strong,
        "strong_exact_closed_non_ref":[c for c in strong if c["team"]!="reference"],
        "strong_exact_closed_forward_oct15":[c for c in strong if c["time_test"]],
        "strong_exact_closed_past_only_cut":[c for c in exact if c["past_only_signal"]],
        "strong_exact_closed_past_only_cut_non_ref":[c for c in exact if c["past_only_signal"] and c["team"]!="reference"],
        "strong_exact_closed_screens_open":[c for c in strong if c["screen_open"]],
        "strong_exact_closed_screen_in_path":[c for c in strong if not c["screen_open"]],
        "strong_exact_closed_wind_lt1":[c for c in strong if c["mean_wind_m_s"]<1.],
        "strong_exact_closed_wind_ge1":[c for c in strong if c["mean_wind_m_s"]>=1.],
        "strong_exact_closed_wind_ge3":[c for c in strong if c["mean_wind_m_s"]>=3.],
        "strong_near_closed_0to5pct":[c for c in all_cases if c["strong_signal"]],
    }
    subsets.update({f"strong_exact_closed_{t}":[c for c in strong if c["team"]==t] for t in TEAMS})
    print("strict closed total/strong/open screen, active max5:",len(exact),len(strong),
          len(subsets["strong_exact_closed_screens_open"]),len(all_cases),flush=True)
    result={
        "official_data":"https://doi.org/10.4121/fa102772-32db-4b30-bace-12f2016722ce.v1",
        "primary_model_readouts":"https://edepot.wur.nl/195238#page=131",
        "protocol":{
            "description":"Unfitted retrospective atmospheric-scalar replay; future recorded weather and actuator boundaries are known; no future indoor concentration drives the solver.",
            "start_to_target":"Consecutive 5-minute points for 1h starting on local clock hour. No 23:00-origin counter reset crossover. Solver uses raw timezone-aware timestamp joins to weather.",
            "inclusion":"all records: Rad<5, no rain, LED0, both actuators max<=5%, each screen span<=5pp, valve code=2 and flat cumulative dosage minutes. Primary exact both windows=0. Replicates documented 98/75/3 cohort; strong additionally needs initial>=520ppm and min over window>=460ppm. This latter threshold uses outcomes for cohort filtering; a sensitivity fixes sample using only initial>=520, and another uses all eligible.",
            "field_units":{"counter":"minute since reset","state":"1=on, 2=off (metadata typo 'out')","screens_and_vents":"percent","outside_background":"ppm, unobserved; fixed sensitivity values are not measurements"},
            "height_options_m":{"4.2":"native model effective height","6.4":"rough full-volume geometry sensitivity from Figure A1, not measured mixed air volume"},
            "saturation_guard":"The instantaneous native CO2 conductance is max(0.00045,g * 0.835) (m/s), not the nominal 1.8 m3/m2/h ventilation. It can mask the wind treatment if retained.",
            "matched_frozen_physics":"Native open window exchange is unchanged for small-open sensitivity; all arms use same native k_co2_v and negligible-but-explicit crop uptake with no respiration source. Dark weather PAR is logged; crop uptake is driven by age + issue density, never future CO2.",
            "uncertainty":"The two screen brackets are no effect on envelope leak vs native active-flow obstruction reused for all leakage; neither is a measured fabric leakage parameter. Inter-compartment mixing, doors, respiration, room sensor position, weather CO2 unmeasured. No fitted coefficients. Conditional replay, not forecasting or true tracer measurement.",
            "registered_reference_room":"Existing physics had historically been calibrated on Reference; non-Reference closed cohort is the main independent room split. Oct15+ is additional chronological sensitivity, not a tuned split.",
        },
        "models":{
            "native_fixed":"Fixed physical floor 1.8 m3/m2/h, preserved native CO2 min 1.62 equivalent; closed condition floor*g native factor is 1.503 < 1.62.",
            "native_fixed_no_co2_guard":"Isolate lower-conductance numerical floor removal; retain physical floor and CO2 factor.",
            "wind_kassim_keep_co2_guard":"Physical background .30*max(wind,1), retained native CO2 guard",
            "wind_kassim_no_co2_guard":"Same externally documented reference structure, remove min effective exchange in CO2 ODE (analytic integral stable at zero), native k_co2_v otherwise.",
            "wind_kassim_screen_path_no_co2_guard":"Sensitivity bracket applies existing AGC4 open-window screen obstruction to all infiltration and retains wind treatment parametrization.",
            "wind_dezwart_no_co2_guard":"Historical KASPRO linear wind .45*wind (zero wind can give zero), no guard or screen in leak path; literature alternate, not fitted locally."
        },
        "input_inventory":inventory,
        "scores":{label:{fold_id(h,b):score(c,fold_id(h,b)) for h in HEIGHT for b in BG}
                  for label,c in subsets.items()},
        "closed_independent_60min_rmse_day_bootstrap":{fold_id(h,b):{
            m:day_block_rmse_delta(subsets["strong_exact_closed_non_ref"],fold_id(h,b),m)
            for m in ("persistence","wind_kassim_no_co2_guard","wind_kassim_screen_path_no_co2_guard","wind_dezwart_no_co2_guard")
         } for h in HEIGHT for b in BG},
        "cases":all_cases,
    }
    a.output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for lab in ("all_exact_closed","strong_exact_closed","strong_exact_closed_non_ref","strong_exact_closed_forward_oct15",
                "strong_exact_closed_screens_open","strong_exact_closed_wind_ge3"):
        s=result["scores"][lab]["H4.2_bg420"].get("60")
        if s:
            print(lab,s["n"],"days",s["days"],{m:round(v["rmse_ppm"],3) for m,v in s["models"].items()},flush=True)


if __name__=="__main__":
    main()

