"""Unified shortwave routing and a paired floor→cover longwave exchange, research only.

Run from checkout with official AGC data:
  python -B "$env:TEMP/agc-unified-A.py" --edition agc3_exp2 --edition agc3_exp1
Set PYTHONPATH to the checkout if script runs from TEMP. This code never edits it.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from copy import deepcopy
import hashlib
import json
import math
import os
from pathlib import Path
from statistics import mean
import sys
from types import ModuleType

from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics.agc_time import slot
from greenhouse_digital_twin.physics import universal_microclimate as base
from tools.agc_cross_edition_scorecard import REVIEW_EXCLUSIONS
from tools.agc_four_physics_forecast import DATA, HOURS as EVALUATION_HOURS, MAX, STEPS_DAY, repeat_known_day, reset_strict_grid

H=(1,6,12,24)
STD=30*12
MAX_H=max(H)*12
SPECTRAL_K=.68 # Fixed, inherited canopy extinction scale; absolute broadband reality not asserted.
SIGMA=5.670374419e-8
EPS_GLASS=.84 # Generic engineering prior, held fixed for this existing Venlo facility.
EPS_MASS=.94 # Generic high emissivity solid surface prior, held fixed; NOT fitted or measured here.
EPS_PAIR=1/(1/EPS_GLASS+1/EPS_MASS-1)
MODES=("base","A","persistence","yesterday","half")

def interception(lai, planted_fraction):
    # Crop outputs LAI over its cultivation bed, not over the greenhouse.
    return min(1.0,max(0.0,planted_fraction)) * -math.expm1(-SPECTRAL_K*max(0.0,lai))

def budget(solar, lai, planted_fraction, crop_vapor, fog_vapor):
    ic=interception(lai,planted_fraction)
    # Shortwave to crop then convective residual after existing evaporative sink, and shortwave to solids.
    # The empirical crop vapor term can include NFT evaporation. It stays coupled to the same net sensible/latent exchange.
    q_can=solar*ic
    return q_can - 2450.0*(crop_vapor+fog_vapor), solar-q_can, ic

def mass_cover_g(T_mass,T_cov,fraction,se,sb):
    # Stefan–Boltzmann secant conductance at two current surface temperatures.
    # Remaining visible floor applies a canopy-obstruction proxy, not a measured view factor.
    tm,tc=T_mass+273.15,T_cov+273.15
    screen_longwave_proxy=(1-.47*se)*(1-.50*sb)
    return SIGMA * EPS_PAIR * (1-fraction) * screen_longwave_proxy * (tm+tc)*(tm**2+tc**2)

def make():
    original=Path(base.__file__).read_text(encoding="utf-8")
    src=original
    changes=(
        ("    u_cov_scale: float = 1.28,\n)", "    u_cov_scale: float = 1.28,\n    *, T_mass: float, interception: float,\n)"),
        ("    for _ in range(3):", "    for _ in range(7):"),
        ("        t_cov = (h_in * t_air + h_out * t_out + h_rad * t_sky + 2450.0 * m_cond) / max(1.0, h_in + h_out + h_rad)",
         "        g_floor_rad = mass_cover_g(T_mass,t_cov,interception,se,sb)\n"
         "        t_cov = (h_in*t_air + h_out*t_out + h_rad*t_sky + g_floor_rad*T_mass + 2450.0*m_cond) / max(1.0, h_in+h_out+h_rad+g_floor_rad)"),
        ("    return h_in * (t_air - t_cov), m_cond, t_cov, t_sky",
         "    q_mass_to_cover = mass_cover_g(T_mass,t_cov,interception,se,sb)*(T_mass-t_cov)\n"
         "    return h_in * (t_air - t_cov), m_cond, t_cov, t_sky, q_mass_to_cover"),
        ("            q_cov, m_cond, t_cov, _t_sky = solve_cover_node(\n                T, ah, r.t_out, r.rh_out, r.wind, r.heat_em, se, sb, u_scale_eff\n            )",
         "            transmissive_canopy_share = interception(crop_out.lai,hw.growing_area_ratio)\n"
         "            q_cov, m_cond, t_cov, _t_sky, q_mass_to_cover = solve_cover_node(\n"
         "                T, ah, r.t_out, r.rh_out, r.wind, r.heat_em, se, sb, u_scale_eff,\n"
         "                T_mass=T_mass, interception=transmissive_canopy_share,\n"
         "            )"),
        ("            q_lat = 2450.0 * (crop_out.transpiration_g_m2_s + m_fog)",
         "            q_from_canopy, q_absorbed_in_mass, _ = budget(q_sol,crop_out.lai,hw.growing_area_ratio,crop_out.transpiration_g_m2_s,m_fog)"),
        ("            q_in = q_sol * 0.72 + q_pipe + q_led - q_lat",
         "            q_in = q_from_canopy + q_pipe + q_led"),
        ("            q_mass = q_sol * 0.28 + p.h_mass * (T - T_mass) + 0.45 * (t_adj - T_mass)",
         "            q_mass = q_absorbed_in_mass - q_mass_to_cover + p.h_mass * (T - T_mass) + 0.45 * (t_adj - T_mass)"),
    )
    for old,new in changes:
        if src.count(old)!=1:
            raise RuntimeError(f"Source drift or ambiguous anchor: {old}")
        src=src.replace(old,new)
    candidate=ModuleType("greenhouse_digital_twin.physics._experimental_solar_A")
    candidate.__package__=base.__package__
    sys.modules[candidate.__name__]=candidate
    candidate.__dict__.update(interception=interception, mass_cover_g=mass_cover_g, budget=budget)
    exec(compile(src,str(Path(__file__).resolve())+"::candidate","exec"),candidate.__dict__)
    return candidate, hashlib.sha256(original.encode()).hexdigest(), hashlib.sha256(src.encode()).hexdigest()

def self_test(candidate):
    # Direct check of energy routing, provenance, signs, and closed-curtain attenuation.
    for rad in (0,1,300,1000):
        for lai in (0,.03,1,6):
            for area in (0,.16,.65,1):
                for et,fog in ((0,0),(.03,0),(.02,.05)):
                    q_can,q_mass,coverage=budget(rad,lai,area,et,fog)
                    assert 0<=coverage<=area and 0<=q_mass<=rad
                    assert abs(q_can+q_mass+2450*(et+fog)-rad)<1e-9
    G=mass_cover_g(35,20,0,0,0)
    assert G>0 and abs(G-mass_cover_g(20,35,0,0,0))<1e-12
    assert mass_cover_g(35,20,.5,0,0)<G
    assert mass_cover_g(35,20,0,1,1)<G
    cov=lambda T: candidate.solve_cover_node(23,10,18,85,2,-25,0,0,T_mass=T,interception=0)
    assert cov(35)[2]>cov(20)[2]
    assert cov(35)[4]>0 and cov(3)[4]<0
    # This checks paired flux in instantaneous cover balance, not a numerical integral guarantee.
    a=cov(35)
    sky_h=4.6*1.28
    outside_h=(2.8+1.2*2)*1.28
    assert abs(a[0]+a[4]+2450*a[1] - outside_h*(a[2]-18) - sky_h*(a[2]-a[3]))<1e-6

def extract(T,RH,AH=None):
    return [T,RH,base._abs_hum(T,RH) if AH is None else AH]

def forecast(mod, build, driver, initial, age, saved):
    # Tap actual gas-state humidity before RH's diagnostic saturation clamp.
    original=mod._rh_from_ah
    seen=[]; trace=[]
    def rh(t, ah):
        seen.append(ah)
        return original(t,ah)
    mod._rh_from_ah=rh
    try:
        build(mod).run(driver,initial=initial,age_steps=age,resume=deepcopy(saved),trace=trace)
    finally:
        mod._rh_from_ah=original
    assert len(seen)==2*len(trace)==2*len(driver)
    return [extract(t,rh,ah) for (t,rh,_),ah in zip(trace,seen[1::2])]

def history_markers(rows, ticks):
    # Verbatim spacing, extent and imputation conditions from active benchmark. Keep its 48h eligibility
    # rule even though only 24h is required to compute the primary endpoint.
    return {i for i in range(STEPS_DAY-1,len(rows)-MAX)
            if (ticks[i]-ticks[0])%STD==(STEPS_DAY-1)%STD
            and ticks[i+MAX]-ticks[i-STEPS_DAY+1]==MAX+STEPS_DAY-1 and not rows[i].imputed
            and not any(rows[i+h*12].imputed or rows[i+h*12-288*((h+23)//24)].imputed for h in EVALUATION_HOURS)}

def pred_loop(camp,team,rows,hw,crop,candidate):
    rows,dupes=reset_strict_grid(rows)
    ticks=[slot(r.ts) for r in rows]
    origins=history_markers(rows,ticks)
    if not origins:
        raise ValueError(f'No strict origins for {camp}:{team}')
    def build(mod):
        return mod.UniversalMicroclimateSimulator(mod.EDITION_HARDWARE_SPECS[hw],create_crop_model(crop))
    modules={"base":base,"A":candidate}
    states={}
    diagnostics={}
    for name,mod in modules.items():
        marks={}; masses=[]
        def capture(i,plant,mass,adj):
            masses.append(mass)
            if i in origins:
                marks[i]=(deepcopy(plant),mass,adj)
        build(mod).run(rows[:max(origins)+1],on_state=capture)
        states[name]=marks
        diagnostics[name]={"warmup_mass_min_mean_max_C":[min(masses),mean(masses),max(masses)],
                           "max_abs_masses_at_origins":max(abs(x[1]) for x in marks.values())}
    for i in sorted(origins):
        init=rows[i]; hist=rows[i-287:i+1]
        drive=list(repeat_known_day(hist,init,MAX_H))
        # Future module receives ONLY the audited repeated history, never actual future weather/actions.
        actual_ids=[i+h*12 for h in H]
        paths={name:forecast(mod,build,drive,init,ticks[i]-ticks[0]+1,states[name][i])
               for name,mod in modules.items()}
        for h,j in zip(H,actual_ids):
            r=rows[j]
            p=rows[j-288*((h+23)//24)]
            last=extract(init.t_air,init.rh_air); prev=extract(p.t_air,p.rh_air)
            vals={name:path[h*12-1] for name,path in paths.items()}
            yield (h,{"campaign":camp,"team":team,"origin_slot":ticks[i],"target_rad":r.rad,
                     "actual":extract(r.t_air,r.rh_air),
                     "persistence":last,"yesterday":prev,"half":[(a+b)/2 for a,b in zip(last,prev)],
                     **vals})
    yield (0,{"origins":len(origins),"duplicates":dupes,"thermal_mass":diagnostics})

def summary(rows):
    def measure(points):
        if not points:
            return None
        q={name:{"rmse":[math.sqrt(mean((r[name][k]-r["actual"][k])**2 for r in points)) for k in range(3)],
                 "bias":[mean(r[name][k]-r["actual"][k] for r in points) for k in range(3)]}
           for name in MODES}
        return {"n":len(points),"metrics":q}
    teams=sorted({r["team"] for r in rows})
    def group(which):
        if not which:
            return None
        ps={t:measure([r for r in which if r["team"]==t]) for t in teams}
        eligible=[v["metrics"] for v in ps.values() if v is not None]
        macro={name:{m:[mean(q[name][m][k] for q in eligible) for k in range(3)] for m in ("rmse","bias")} for name in MODES}
        return {"n":len(which),"per_team":ps,"equal_team":macro,"pooled":measure(which)["metrics"]}
    return {"all":group(rows),"rad_ge_350_Wm2":group([r for r in rows if r["target_rad"]>=350]),
            "rad_lt_5_Wm2":group([r for r in rows if r["target_rad"]<5])}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--edition",action="append",choices=tuple(DATA))
    p.add_argument("--self-test-only",action="store_true")
    args=p.parse_args()
    mod,base_hash,A_hash=make()
    self_test(mod)
    print("Analytic tests passed",flush=True)
    if args.self_test_only:
        return
    requested=args.edition or list(DATA)
    dest=Path(os.environ["TEMP"])
    for edition in requested:
        h,crop,loader=DATA[edition]
        kw={"causal":True} if edition in ("agc2","agc3_exp1","agc3_exp2") else {}
        if edition.startswith("agc3"):
            kw.update(led_input="logged_command",align_clock=True)
        print("Loading",edition,flush=True)
        loaded=loader(**kw)
        records=defaultdict(list); compact=defaultdict(list); audit={}
        for name,(team_rows,_) in loaded.items():
            if "ref" in name.casefold() or name.casefold() in REVIEW_EXCLUSIONS.get(edition,{}):
                continue
            temp=defaultdict(list)
            for j,val in pred_loop(edition,name,team_rows,h,crop,mod):
                if j==0:
                    audit[name]=val
                else:
                    records[j].append(val);temp[j].append(val)
            sm=summary(temp[24])
            print(edition,name,sm['all']['n'],
                  {k:[round(a,3) for a in v['rmse']] for k,v in sm['all']['equal_team'].items()},
                  [round(a,2) for a in audit[name]['thermal_mass']['A']['warmup_mass_min_mean_max_C']],flush=True)
        j={"edition":edition,"source_sha256":base_hash,"candidate_sha256":A_hash,
           "protocol":{"stride_h":30,"horizons_h":H,"time":"integer 5 minute Excel-origin slot (same official benchmark)",
                       "schema_metrics":["T_C","RH_pp","AH_gm3"],"assumed_data_latency":"0",
                       "future_input":"past 24h repeated weather/actions only; target radiation used for outcome slicing only",
                       "reinitialization":"own pre-origin thermal mass, crop, neighbor state plus observed starting indoor T/RH",
                       "radiation_threshold_Wm2":350.0,"calibration":"none; one set of fixed material/geometry rules",
                       "scoring":"team equal weight RMSE and pooled separately"},
           "coefficients":{"canopy_k":SPECTRAL_K,"mass_emissivity":EPS_MASS,"cover_emissivity":EPS_GLASS,
                           "stefan_boltzmann":SIGMA},
           "audit":audit,"scores":{str(h):summary(vals) for h,vals in records.items()}}
        (dest/f"agc-A-{edition}.json").write_text(json.dumps(j,indent=2),encoding="utf-8")
        # Parent can join with B on campaign, team, origin_slot. Retain AH separately.
        for r in records[24]:
            compact[24].append({k:(v[:2] if k in {"actual",*MODES} else v) for k,v in r.items()} |
                              {"AH":{k:r[k][2] for k in ("actual",*MODES)}})
        (dest/f"agc-A-{edition}-24h.json").write_text(json.dumps(compact[24]),encoding="utf-8")
        print(edition, "MACRO", {g:{k:[round(z,3) for z in v["rmse"]] for k,v in block["equal_team"].items()}
                                for g,block in j["scores"]["24"].items() if block is not None},flush=True)

if __name__=="__main__":
    main()

