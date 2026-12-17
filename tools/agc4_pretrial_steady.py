"""Select passive AGC4 pretrial windows and compare two fixed-weather equilibria.

These are observed nearly-steady case inputs, not an assertion that real indoor
states converged. No fitting, source edits, or future indoor-state forcing.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import datetime as dt
from dataclasses import replace
import hashlib
import json
from pathlib import Path
from statistics import mean

from greenhouse_digital_twin.physics.universal_microclimate import _abs_hum, exchange_inputs
from tools.agc4_pretrial_trend import grid
from tools.agc4_pretrial_validation import D0, HW, STEP, simulator

N_WINDOW = 12
WINDOW_RANGE = {"t_out": 1., "rh_out": 5., "rad": 100., "wind": 3., "t_air": .7,
                "rh_air": 5., "vent_lee": .1, "vent_wind": .1}
OUTDOOR_FIELDS = ("t_out", "rh_out", "wind", "rad", "par_out", "heat_em")
INDOOR_FIELDS = ("t_air", "rh_air", "co2_air", "par_in")
ACTUATOR_FIELDS = ("vent_lee", "vent_wind", "en_scr", "blk_scr", "pipe_low", "led", "rain", "density")


def portable_limits(case):
    """Screen bands include up to 2% residual reported position; no optical tuning."""
    return (
        not case.imputed and case.led == 0 and case.rain <= 0
        and case.pipe_low <= 15 and 0 <= case.en_scr <= .02 and 0 <= case.blk_scr <= .02
    )


def span(data, key):
    values = [getattr(q, key) for q in data]
    return max(values)-min(values)


def classify(data):
    if not all(map(portable_limits, data)):
        return None
    if any(span(data, k) > lim + 1e-8 for k, lim in WINDOW_RANGE.items()):
        return None
    night=all(r.rad < 5 for r in data)
    if night and all(min(r.vent_lee, r.vent_wind) >= .95 for r in data):
        return "night_open"
    if night and all(max(r.vent_lee, r.vent_wind) <= .02 for r in data):
        return "night_closed"
    if mean(r.rad for r in data) >= 120 and all(max(r.vent_lee, r.vent_wind) <= .15 for r in data):
        return "day_low_vent"
    return None


def select(times, rows):
    dates=defaultdict(set)
    accepted_dates=defaultdict(set)
    windows=Counter()
    selected=[]
    for i in range(len(rows)-N_WINDOW+1):
        j=i+N_WINDOW
        seq=rows[i:j]
        label=classify(seq)
        if label is None:
            continue
        date=times[i].date()
        dates[label].add(date)
        windows[label]+=1
        if date in accepted_dates[label] or len(accepted_dates[label])>=3:
            continue
        accepted_dates[label].add(date)
        selected.append((label, times[i], times[j-1], seq))
    inventory={
        k: {"qualifying_windows_before_date_dedup":windows[k], "qualifying_distinct_start_dates":len(dates[k]),
            "selected_dates": len(accepted_dates[k])}
        for k in ("night_open","night_closed","day_low_vent")
    }
    return selected,inventory


def average(seq, fields):
    return {k:mean(getattr(q,k) for q in seq) for k in fields}


def vector(x):
    t,rh,co2=x
    return {"temperature_C":t,"rh_percent":rh,"absolute_humidity_g_m3":_abs_hum(t,rh),"co2_ppm":co2}


def fixed_native(row, n_days=7):
    """Numerically approach steady state with constant boundary and frozen crop age."""
    t=dt.datetime.fromisoformat(row.ts)
    age_steps=(t-D0)//STEP
    driver=replace(row, t_air=0, rh_air=0, par_in=None, co2_air=None,
                   hd_sp=0.,co2_dose=0.,imputed=True)
    inputs=[driver]*(n_days*288)
    runs={}
    for name,t0,rh0 in (("ambient",row.t_out,row.rh_out),("warm_humid",row.t_out+10.,90.)):
        x=replace(row,t_air=t0,rh_air=rh0,par_in=None,co2_air=420.0)
        tr=[]
        case=simulator()
        case.run(inputs,initial=x,age_steps=age_steps,trace=tr)
        if len(tr)!=len(inputs):
            raise AssertionError("Native solver did not return each steady diagnostic step")
        final=vector(tr[-1])
        runs[name]={"indoor_seed":vector((t0,rh0,420.0)),
                    "final":final,"drift_last_hour_t_C":tr[-1][0]-tr[-13][0],
                    "drift_last_hour_rh_pp":tr[-1][1]-tr[-13][1]}
    out1,out2=(runs[k]["final"] for k in ("ambient","warm_humid"))
    neutral=simulator()
    _,_,g,_,_=exchange_inputs(HW,neutral.p,driver,age_steps/288,driver.en_scr,driver.blk_scr,
                             driver.led,driver.vent_lee,driver.vent_wind)
    return {"days_of_fixed_boundary":n_days,"age_days_fixed":age_steps/288,
            "runs":runs,"final_spread":{k:abs(out1[k]-out2[k]) for k in out1},
            "model_airflow_m3_per_m2_floor_per_h":3600*g,
            "model_air_changes_per_h":3600*g/neutral.p.h_mean}


def payload(label,start,end,seq):
    outside=average(seq,OUTDOOR_FIELDS)
    inside=average(seq,INDOOR_FIELDS)
    actuators=average(seq,ACTUATOR_FIELDS)
    representative=replace(seq[len(seq)//2],**(outside|inside|actuators))
    case=fixed_native(representative)
    error=case["runs"]["ambient"]["final"]
    return {
        "group":label, "date":str(start.date()), "start":start.isoformat(), "last_sample":end.isoformat(),
        "n_5min_samples":len(seq),"outside":outside, "inside_observed":inside,
        "window_observed_AH_g_m3":mean(_abs_hum(r.t_air,r.rh_air) for r in seq),
        "window_outdoor_AH_g_m3":mean(_abs_hum(r.t_out,r.rh_out) for r in seq),
        "actuators":actuators, "roof_lee_percent":100*actuators["vent_lee"], "roof_wind_percent":100*actuators["vent_wind"],
        "max_minus_min":{k:span(seq,k) for k in WINDOW_RANGE},
        "native_static_boundary":case,
        "native_minus_observed": {"temperature_C":error["temperature_C"]-inside["t_air"],
                                  "rh_pp":error["rh_percent"]-inside["rh_air"],
                                  "absolute_humidity_g_m3":error["absolute_humidity_g_m3"]-mean(_abs_hum(r.t_air,r.rh_air) for r in seq)},
    }


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--climate", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    a=ap.parse_args()
    production=(Path(__file__).resolve().parents[1]/"docs/site").resolve()
    if a.output.suffix.lower()!=".json" or a.output.resolve().is_relative_to(production) or a.output.resolve()==a.climate.resolve():
        ap.error("Research JSON output only")
    times,rows=grid(a.climate)
    selected,inventory=select(times,rows)
    report={
        "provenance": {"file_name":a.climate.name,"climate_workbook_sha256":hashlib.sha256(a.climate.read_bytes()).hexdigest(),
                       "raw_grid_source":"tools.agc4_pretrial_trend.grid / weather_climate sheet"},
        "protocol": {
            "sampling":"Earliest eligible window per start date per group; max 3 dates/group. 12 successive five-minute real-valued, non-imputed samples, 55 minutes between first and last sample time.",
            "passive":"LED status 0, rain status 0, pipe <=15 C; thermal and blackout screens up to 2% residual opening-percentage record accepted, not retuned.",
            "ranges":WINDOW_RANGE, "vent_and_screen_in_raw_load":"fractions [0,1], corresponding percent labels separately in output",
            "groups":{"night_open":"each rad<5 W/m² and both roof positions >=95%",
                      "night_closed":"each rad<5 W/m² and both roof positions <=2%",
                      "day_low_vent":"average rad>=120 W/m² and both roof positions <=15% throughout"},
            "other_flow_assumptions":"Controller proxies from pretrial translation: no metered fog/CO2 entered; zero modeled fog and added CO2, outdoor/initial CO2 420 ppm. Window positions are measured signals, not actual airflow. Unmodified native model supplies minimum infiltration, wind-speed relation, cover condensation, adjacent buffer default 20.075 C, no independent wind-direction effect. Reported Pyrgeo is the weather sensor's signed heat-emission signal (W/m²), not an absolute sky temperature.",
            "equilibrium":"Two different synthetic indoor temperature/humidity seeds, neither using measured indoor targets. Apply mean weather, density, and recorded actuators indefinitely (seven model days); freeze crop age via constant timestamp and its original age_steps. End-of-run steady candidate used only as asymptotic diagnostic; natural measured conditions need not have converged and no greenhouse flow rate is directly validated.",
        },
        "inventory":inventory,
        "cases":[payload(*record) for record in selected],
    }
    a.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf8")
    for p in report["cases"]:
        n=p["native_static_boundary"]
        print(p["group"],p["start"],"T,RH observed",
              p["inside_observed"]["t_air"],p["inside_observed"]["rh_air"],
              "final native ambient",n["runs"]["ambient"]["final"],"final spread",n["final_spread"],flush=True)
    print(inventory,flush=True)


if __name__ == "__main__":
    main()

