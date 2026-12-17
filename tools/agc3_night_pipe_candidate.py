"""AGC research probe: do idle pipes create net heat during the nighttime replay?

The original microclimate solver is imported with diagnostics in memory. Its
paired arm only changes how heat transferred from an inactive hot/cold pipe is
booked. Production sources, parameters, data and control thresholds are unchanged.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from copy import deepcopy
from dataclasses import replace
from datetime import datetime,timedelta
import hashlib
import json
from math import exp,expm1,isfinite,sqrt
from pathlib import Path
from statistics import mean
import sys
from types import ModuleType

from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics.agc_time import slot
from greenhouse_digital_twin.physics import universal_microclimate as native
from tools.agc3_weather_calendar_replay import WEATHER_WORKBOOKS
from tools.agc3_weather_timing_gate import ALIGNED, ORIGINAL, SUMMER, WINTER, WeatherTimingError, load_agc3_weather, wall
from tools.agc_cross_edition_scorecard import REVIEW_EXCLUSIONS, ROOT
from tools.agc_four_physics_forecast import DATA, reset_strict_grid
from tools.agc_measured_forcing_replay import eligible, measured_forcing

NAMES=("base","candidate","simple")
FLUXES=("solar","pipe","lights","latent","vent","cover","adjacent","mass")
LABELS=("T_C","RH_pp","AH_gm3_derived","CO2_ppm","AH_gm3_raw")
DT=300
MIN_DIFF=1.e-10
SIGMA=5.670374419e-8
FLOOR_EPS=.89  # de Zwart (1996) assumption for greenhouse tiles, not measured for AGC.
GLASS_EPS=.84  # de Zwart (1996) ordinary glass longwave emissivity assumption.
CANOPY_EXTINCTION=.68  # Existing lettuce canopy exponential scale, just an obstruction proxy here.

def floor_exchange_g(floor, cover, view):
    # Grey two-surface secant coefficient. The same signed power goes to both accounts.
    f,c=floor+273.15,cover+273.15
    eps=1/(1/FLOOR_EPS+1/GLASS_EPS-1)
    return SIGMA*eps*view*(f+c)*(f*f+c*c)

def pipe_exchange(temperature, air, k, tau_s, dt_s):
    """A passive store with effective C=k*tau; same exponential and signed mean transfer."""
    transfer_frac=-expm1(-dt_s/tau_s)
    temperature_change=(air-temperature)*transfer_frac
    return temperature+temperature_change, -k*tau_s*temperature_change/dt_s

def self_test():
    # Start cold, then an exogenous warm pulse, and finally return to the baseline:
    # a one-way air clamp pays the release without paying the prior charging.
    series=[20.0]*4+[28.0]*12+[20.0]*48
    old=20.; new=20.; a=0.; b=0.; k=1.83; tau=1500.; cap=k*tau
    for t in series:
        old=t+(old-t)*exp(-DT/tau)
        a+=k*max(0.,old-t)*DT
        last=new
        new,q=pipe_exchange(new,t,k,tau,DT)
        b+=q*DT
        assert abs(q*DT+cap*(new-last))<1.e-10
    assert a>1.e4 and abs(b+cap*(new-20.))<1.e-9 and abs(b)<2.
    return dict(old_air_net_J_m2=a,candidate_air_net_J_m2=b,
                candidate_pipe_stored_delta_J_m2=cap*(new-20.),input_air_C=[20,28,20])

def clone(candidate, radiation=False):
    raw=Path(native.__file__).read_text(encoding="utf8")
    src=raw
    def one(a,b):
        nonlocal src
        if src.count(a)!=1:
            raise RuntimeError("Source anchor drift: "+a)
        src=src.replace(a,b)
    if radiation:
        one("    u_cov_scale: float = 1.28,\n)", "    u_cov_scale: float = 1.28,\n    *, floor_T=None, floor_view=0.0,\n)")
        one("    for _ in range(3):", "    for _ in range(7 if floor_view>0.0 and floor_T is not None else 3):")
        one("        t_cov = (h_in * t_air + h_out * t_out + h_rad * t_sky + 2450.0 * m_cond) / max(1.0, h_in + h_out + h_rad)",
            "        gf = floor_exchange_g(floor_T,t_cov,floor_view) if floor_view>0.0 and floor_T is not None else 0.0\n"
            "        t_cov = (h_in*t_air+h_out*t_out+h_rad*t_sky+2450.0*m_cond+gf*(floor_T or 0.0))/max(1.,h_in+h_out+h_rad+gf)")
        one("            q_cov, m_cond, t_cov, _t_sky = solve_cover_node(\n"
            "                T, ah, r.t_out, r.rh_out, r.wind, r.heat_em, se, sb, u_scale_eff\n"
            "            )",
            "            canopy_view = hw.growing_area_ratio * -math.expm1(-CANOPY_EXTINCTION * max(0.0,crop_out.lai))\n"
            "            floor_view = max(0.,1.-canopy_view)*(1.-se)*(1.-sb)\n"
            "            q_cov, m_cond, t_cov, _t_sky = solve_cover_node(\n"
            "                T,ah,r.t_out,r.rh_out,r.wind,r.heat_em,se,sb,u_scale_eff, floor_T=T_mass,floor_view=floor_view\n"
            "            )\n"
            "            q_floor_to_cover = floor_exchange_g(T_mass,t_cov,floor_view)*(T_mass-t_cov)")
        one("            q_mass = q_sol * 0.28 + p.h_mass * (T - T_mass) + 0.45 * (t_adj - T_mass)",
            "            q_mass = q_sol * 0.28 + p.h_mass * (T - T_mass) + 0.45 * (t_adj - T_mass) - q_floor_to_cover")
    else:
        one("            # Fogging (official", "            q_floor_to_cover = floor_view = 0.0\n\n            # Fogging (official")
    one("        on_state=None,\n        resume=None,",
        "        on_state=None,\n        resume=None,\n        diagnostic=None,")
    anchor="""            if tp > 15.0:
                T_pipe_eff = tp
            else:
                T_pipe_eff = T + (T_pipe_eff - T) * math.exp(-dt_s / 1500.0)
            q_pipe = p.k_pipe_low * max(0.0, T_pipe_eff - T)

            if hw.has_grow_pipe:
                if tpg > 15.0:
                    T_grow_eff = tpg
                else:
                    T_grow_eff = T + (T_grow_eff - T) * math.exp(-dt_s / 1200.0)
                q_pipe += p.k_pipe_grow * max(0.0, T_grow_eff - T)"""
    if candidate:
        block="""            if tp > 15.0:
                T_pipe_eff = tp
                q_low = p.k_pipe_low * max(0.0, T_pipe_eff - T)
            else:
                T_pipe_eff, q_low = pipe_exchange(T_pipe_eff, T, p.k_pipe_low, 1500.0, dt_s)
            q_grow = 0.0
            if hw.has_grow_pipe:
                if tpg > 15.0:
                    T_grow_eff = tpg
                    q_grow = p.k_pipe_grow * max(0.0, T_grow_eff - T)
                else:
                    T_grow_eff, q_grow = pipe_exchange(T_grow_eff, T, p.k_pipe_grow, 1200.0, dt_s)
            q_pipe = q_low + q_grow"""
    else:
        block=anchor.replace("            if hw.has_grow_pipe:",
                             "            q_low = q_pipe\n            if hw.has_grow_pipe:")
        block+="\n            q_grow = q_pipe - q_low"
    one(anchor,block)
    one("            T = T + alpha_t * (T_eq - T)\n",
        "            T_before = T\n"
        "            T = T + alpha_t * (T_eq - T)\n"
        "            if diagnostic is not None:\n"
        "                _w = dict(solar=q_sol*.72, pipe=q_pipe, lights=q_led, latent=-q_lat,\n"
        "                          vent=1200.*g_vent*(r.t_out-T_before),cover=u_lin*(t_cov-T_before),\n"
        "                          adjacent=p.u_adj*(t_adj-T_before),mass=p.h_mass*(T_mass-T_before))\n"
        "                assert abs((T-T_before)-alpha_t*sum(_w.values())/g_th) < 1.e-9\n"
        "                diagnostic.append(dict(flux=_w,T_pre=T_before,T_after=T,AH_pre=ah,dT_gain=alpha_t/g_th,\n"
        "                     out_T=r.t_out,solar=r.rad,flow_m3_m2_s=g_vent,cond_g_m2_s=m_cond,\n"
        "                     fog_g_m2_s=m_fog,crop_water_g_m2_s=crop_out.transpiration_g_m2_s,\n"
        "                     rail_T=tp,grow_T=tpg,rail_active_proxy=tp>15.0,rail_q=q_low,grow_q=q_grow,\n"
        "                     rail_state_C=T_pipe_eff,mass_C=T_mass,adj_C=t_adj,\n"
        "                     floor_view=floor_view,floor_loss_to_cover_W_m2=q_floor_to_cover,\n"
        "                     adj_setpoint_midpoint_C=.5*(r.heat_sp+r.vent_lee_sp),\n"
        "                     adj_target_clipped=(10<=r.heat_sp<=28 and 12<=r.vent_lee_sp<=32 and not 14.5<=.5*(r.heat_sp+r.vent_lee_sp)<=23.5)))\n")
    one("            rh_sim = _rh_from_ah(T, ah)\n",
        "            rh_sim = _rh_from_ah(T, ah)\n"
        "            if diagnostic is not None:\n"
        "                diagnostic[-1]['AH_after']=ah\n")
    suffix="._floor_radiation_candidate" if radiation else "._idle_pipe_candidate" if candidate else "._idle_pipe_baseline_probe"
    mod=ModuleType(native.__package__+suffix)
    mod.__package__=native.__package__
    mod.__dict__.update(pipe_exchange=pipe_exchange,floor_exchange_g=floor_exchange_g,CANOPY_EXTINCTION=CANOPY_EXTINCTION)
    sys.modules[mod.__name__]=mod
    exec(compile(src,str(Path(__file__))+"::in_memory","exec"),mod.__dict__)
    return mod,hashlib.sha256(raw.encode()).hexdigest(),hashlib.sha256(src.encode()).hexdigest()

def tail_summary(steps):
    # Report actual model flux, and the local signed contribution to the air-state
    # update in this diagnostic model. These are NOT responses to interventions.
    work={
        "W_m2":{k:mean(z["flux"][k] for z in steps) for k in FLUXES},
        "local_step_dT_sums_C":{k:sum(z["flux"][k]*z["dT_gain"] for z in steps) for k in FLUXES},
        "mean_pulse":{k:mean(z[k] for z in steps)
                      for k in ("T_pre","out_T","AH_pre","AH_after","flow_m3_m2_s","cond_g_m2_s","fog_g_m2_s",
                                "crop_water_g_m2_s","rail_T","rail_state_C","mass_C","adj_C")},
        "rail_off_frac":mean(not z["rail_active_proxy"] for z in steps),
        "rail_off_heat_W_m2":mean(z["rail_q"] if not z["rail_active_proxy"] else 0. for z in steps),
        "adj_clipped_frac":mean(z["adj_target_clipped"] for z in steps),
        "floor_longwave_view_factor":mean(z["floor_view"] for z in steps),
        "floor_loss_to_cover_W_m2":mean(z["floor_loss_to_cover_W_m2"] for z in steps),
        "cover_gain_from_floor_W_m2":mean(z["floor_loss_to_cover_W_m2"] for z in steps),
    }
    return work

def score(points):
    metrics={}
    for model in NAMES:
        e=defaultdict(list)
        for item in points:
            t,r,c=item[model]
            r0,r1,co=item["actual"]
            gas={"base":item["base_ah"],"candidate":item["candidate_ah"],
                 "simple":native._abs_hum(t,r)}[model]
            y=native._abs_hum(r0,r1)
            vector=[t-r0,r-r1,native._abs_hum(t,r)-y,
                    c-co if c is not None and co is not None and 250<=co<=1800 else None,gas-y]
            for label,v in zip(LABELS,vector):
                if v is not None:
                    e[label].append(v)
        metrics[model]={k:{"rmse":sqrt(mean(x*x for x in a)),"bias":mean(a),"n":len(a)}
                        for k,a in e.items() if a}
    return metrics

def group(points):
    per_team={t:score([z for z in points if z["team"]==t]) for t in sorted({r["team"] for r in points})}
    pooled=score(points)
    macro={}
    for m in NAMES:
        macro[m]={k:{v:mean(x[m][k][v] for x in per_team.values() if k in x[m]) for v in ("rmse","bias")}
                  for k in pooled[m]}
    comp={}
    for mode in ("base","candidate"):
        comp[mode]={}
        if points:
            for time in ("last_3h","last_24h"):
                chosen=[p["diagnostic"][mode][time] for p in points]
                flux={k:mean(z["W_m2"][k] for z in chosen) for k in FLUXES}
                comp[mode][time]={"W_m2": flux,
                                  "rail_off_frac":mean(z["rail_off_frac"] for z in chosen),
                                  "rail_off_heat_W_m2":mean(z["rail_off_heat_W_m2"] for z in chosen),
                                  "adj_clipped_frac":mean(z["adj_clipped_frac"] for z in chosen),
                                  "floor_loss_to_cover_W_m2":mean(z["floor_loss_to_cover_W_m2"] for z in chosen),
                                  "cover_gain_from_floor_W_m2":mean(z["cover_gain_from_floor_W_m2"] for z in chosen),
                                  "floor_longwave_view_factor":mean(z["floor_longwave_view_factor"] for z in chosen)}
    return {"n":len(points),"pooled":pooled,"equal_team":macro,"per_team":per_team,"mechanism":comp}

def weather_gate(key,opt):
    if key not in (SUMMER,WINTER):
        return None,None
    scope=opt.release_doi if key==SUMMER else None
    raw=load_agc3_weather(WEATHER_WORKBOOKS[key],campaign=key,release_doi=scope)
    alt=raw.aligned(expected_sha256=opt.expected_weather_sha256) if key==SUMMER else None
    return raw,alt

def evaluation(key,name,seq,hw,crop,raw,alt,modules,cut):
    seq,_=reset_strict_grid(seq)
    ticks,idx=eligible(seq)
    if key in (SUMMER,WINTER):
        for r in seq:
            met=raw.get(r.ts)
            if not r.imputed and (met is None or any(getattr(r,k)!=v for k,v in met.fields().items())):
                raise WeatherTimingError(f"Unverified source row {r.ts}")
    idx=[i for i in idx if cut is None or ticks[i]>=cut]
    if alt is not None:
        idx=[i for i in idx if all(alt.get(ticks[i]+j) is not None for j in range(1,289))]
    chosen=set(idx)
    if not idx:
        return []
    history=seq[:max(idx)+1]
    edge=0
    if alt is not None:
        aligned=[]
        earliest=min(raw.raw_records)
        for r in history:
            w=alt.get(r.ts)
            if w is not None:
                aligned.append(replace(r,**w.fields()))
            elif slot(r.ts)+alt.shift_slots < earliest:
                aligned.append(r)
                edge+=1
            else:
                raise WeatherTimingError(f"Missing internal corrected warm-up weather at {r.ts}")
        history=aligned
    def make(p):
        return modules[p].UniversalMicroclimateSimulator(modules[p].EDITION_HARDWARE_SPECS[hw],create_crop_model(crop))
    warm={}
    for arm in ("base","candidate"):
        last={}
        def capture(i,c,m,a):
            if i in chosen:
                last[i]=(deepcopy(c),m,a)
        make(arm).run(history,on_state=capture)
        assert set(last)==chosen
        warm[arm]=last
    records=[]
    for i in idx:
        origin,target=seq[i],seq[i+288]
        future=seq[i+1:i+289]
        if alt is not None:
            future=[replace(r,**alt.get(r.ts).fields()) for r in future]
        driver=list(measured_forcing(origin,future))
        assert all(r.imputed and r.t_air==origin.t_air and r.rh_air==origin.rh_air and
                   r.par_in is None and r.co2_air is None for r in driver)
        age=ticks[i]-ticks[0]+1
        p={"campaign":key,"team":name,"origin":ticks[i],"target":slot(target.ts),"aligned_rad":future[-1].rad,
           "weather_timing":alt.policy if alt else ORIGINAL,
           "actual":[target.t_air,target.rh_air,target.co2_air],"simple":[origin.t_air,origin.rh_air,None],
           "n_unaligned_warmup_edge":edge,"diagnostic":{}}
        for arm in ("base","candidate"):
            trace=[]; diag=[]
            make(arm).run(driver,initial=origin,age_steps=age,resume=deepcopy(warm[arm][i]),trace=trace,diagnostic=diag)
            assert len(trace)==len(diag)==288
            p[arm]=trace[-1]
            p[arm+"_ah"]=diag[-1]["AH_after"]
            p["diagnostic"][arm]={"last_3h":tail_summary(diag[-36:]),"last_24h":tail_summary(diag)}
        p["delta"]={k:b-a for k,a,b in zip(("T_C","RH_pp","CO2_ppm"),p["base"],p["candidate"])}
        p["delta"]["raw_AH_gm3"]=p["candidate_ah"]-p["base_ah"]
        records.append(p)
    return records

def keyed(items):
    return {(r["team"],r["origin"]):r for r in items}

def assess(key,opt,modules):
    raw,alt=weather_gate(key,opt)
    hw,crop,load=DATA[key]
    kw={"causal":True} if key in ("agc2",SUMMER,WINTER) else {}
    if key in (SUMMER,WINTER):
        kw.update(led_input="logged_command",align_clock=True)
    loaded=load(**kw)
    cut=None
    if key==SUMMER:
        ref=next(r for k,(r,_) in loaded.items() if "ref" in k.casefold())
        t0=min(slot(r.ts) for r in ref); t1=max(slot(r.ts) for r in ref)
        cut=t0+(t1-t0)*2//3
    items=[]
    for name,(seq,_) in loaded.items():
        if "ref" in name.casefold() or name.casefold() in REVIEW_EXCLUSIONS.get(key,{}):
            continue
        a=evaluation(key,name,seq,hw,crop,raw,alt,modules,cut)
        items.extend(a)
        print(key,name,len(a),flush=True)
    if key==SUMMER:
        check=json.loads(opt.alignment_reference.read_text(encoding="utf-8-sig"))
        current=keyed(items)
        expected=keyed(r for r in check["per_origin"] if r["origin"]>=check["cut"])
        assert len(current)==len(items)==56 and len(expected)==56 and current.keys()==expected.keys()
        for k,r in current.items():
            want=expected[k]
            assert r["aligned_rad"]==want["aligned_rad"] and r["target"]==want["target"]
            assert max(abs(x-y) for x,y in zip(r["base"],want["shifted_with_warmup"]))<MIN_DIFF
    selections={"all":items,"dark":[z for z in items if z["aligned_rad"]<5.0],
                "bright":[z for z in items if z["aligned_rad"]>=350.0]}
    out={k:group(v) for k,v in selections.items()}
    print(key,"RESULT",json.dumps({k:{q:[round(p["rmse"],4) for p in s.values()] for q,s in b["pooled"].items()} for k,b in out.items()}),flush=True)
    return {"campaign":key,"cut":cut,"cut_display":wall(cut) if cut is not None else None,
            "weather_raw":raw.provenance() if raw else None,"weather_alignment":alt.provenance() if alt else None,
            "reproduces_reviewed_shifted_weather_exactly":True if key==SUMMER else None,
            "subgroups":out,"per_origin":items}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--edition",choices=tuple(DATA),action="append")
    p.add_argument("--candidate",choices=("passive-pipe","floor-longwave"),default="passive-pipe")
    p.add_argument("--release-doi")
    p.add_argument("--expected-weather-sha256")
    p.add_argument("--alignment-reference",type=Path,default=ROOT/"docs/reports/AGC3_WEATHER_CALENDAR_REPLAY_20261217.json")
    p.add_argument("--output",type=Path)
    p.add_argument("--self-test-only",action="store_true")
    o=p.parse_args()
    proof=self_test()
    print("Passive pulse ledger:",proof,flush=True)
    if o.self_test_only:
        if o.candidate=="floor-longwave":
            mod,_,_=clone(False,radiation=True)
            assert abs(floor_exchange_g(22,8,.7)-floor_exchange_g(8,22,.7))<1.e-12
            b=mod.solve_cover_node(20,10,12,80,1,-30,0,0,floor_T=15,floor_view=0)
            orig=native.solve_cover_node(20,10,12,80,1,-30,0,0)
            assert b==orig
            hot=mod.solve_cover_node(20,10,12,80,1,-30,0,0,floor_T=30,floor_view=.7)
            assert hot[2]>orig[2]
            print("Floor probe conservation-sign/opaque-closure/cover-temperature checks passed.")
        return
    if not o.output or o.output.suffix.lower()!=".json" or o.output.resolve().is_relative_to((ROOT/"docs/site").resolve()):
        p.error("Use a separate research JSON output outside docs/site")
    request=o.edition or [SUMMER,WINTER]
    if SUMMER in request and not (o.release_doi and o.expected_weather_sha256):
        p.error("Summer requires explicit reviewed DOI and workbook SHA256 for aligned policy")
    modules={}; provenance={}
    for k in NAMES[:2]:
        mod,source,experiment=clone(k=="candidate" and o.candidate=="passive-pipe",
                                    radiation=k=="candidate" and o.candidate=="floor-longwave")
        modules[k]=mod
        provenance[k]={"original":source,"research_arm":experiment}
    out={"protocol":"24h ex-post measured weather/action replay; one indoor state at issue; true indoor targets used only in scoring",
         "candidate_name":o.candidate,
         "candidate":("Signed passive pipe heat release/absorption for measured pipe <=15 C, effective C=k*tau, same original k/tau; active heat unchanged." if o.candidate=="passive-pipe" else
                      "Only add floor-to-glass longwave; existing floor/air shortwave .28/.72, ventilation, transpiration, and neighbor flux unchanged. Longwave floor loss is identical in magnitude to cover gain; screen gaps and canopy shielding limit the direct view."),
         "radiation_parameters":{"floor_emissivity":FLOOR_EPS,"glass_emissivity":GLASS_EPS,"canopy_extinction_proxy":CANOPY_EXTINCTION} if o.candidate=="floor-longwave" else None,
         "pipe_state_boundary":"As in original, pipe is initialized with max(issue-air, issue-pipe temperature); history snapshots separately carry crop, floor and adjacent-buffer states but not latent pipe state.",
         "thermal_ledger":"Mean local air flux in W/m2 and signed contributions to local state changes. This is not source-level intervention sensitivity or energy instrumentation.",
         "guard":"Corrected summer exogenous weather only with explicit gate; original winter and other campaigns. Use aligned_rad for summer groups, original rad elsewhere.",
         "evidence":("https://edepot.wur.nl/195238#page=39 finite heating circuit capacitance; no published constants copied" if o.candidate=="passive-pipe" else
                     "https://edepot.wur.nl/195238#page=104 and #page=107 for direct glass/floor view and generic emissivity priors. No field optical parameter calibration."),
         "synthetic":proof, "hashes":provenance,"campaigns":{}}
    for key in request:
        out["campaigns"][key]=assess(key,o,modules)
        o.output.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf8")

if __name__=="__main__":
    main()

