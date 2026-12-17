"""Research-only steady-boundary probe for the unchanged native AGC3 lettuce core.

    python -B -m tools.agc_kassim_trend_probe --self-test
    python -B -m tools.agc_kassim_trend_probe --cases <matrix.json> --mode iisi --output <result.json>

Nothing here calls Kassim or claims to model its controls. Imported city names are
labels for fixed weather snapshots under one existing hardware model.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
import math
from pathlib import Path
from statistics import mean

from greenhouse_digital_twin.crop.crop_models import LettuceCropModel
from greenhouse_digital_twin.physics import universal_microclimate as core

EDITION = "agc3_lettuce"
DT_S = 300
DEFAULT_PAR_FACTOR = 2.05  # Existing AGC3 missing-outdoor-PAR convention, not a measurement.
TAIL_TOL = {
    "t_air_C": .05, "rh_pct": .20, "ah_gm3": .05, "mass_C": .075,
    "vent_ach": .075, "crop_water_g_m2_s": .0005,
}
DUAL_START_TOL = {
    "t_air_C": .10, "rh_pct": .40, "ah_gm3": .10, "mass_C": .15,
    "vent_ach": .15, "crop_water_g_m2_s": .001,
}
METRICS = (
    "t_air_C", "rh_pct", "ah_gm3", "co2_ppm",
    "mass_C", "vent_ach", "vent_m3_m2_h", "vent_lee_pct", "vent_wind_pct",
    "crop_water_g_m2_s", "plant_transpiration_g_m2_s_derived", "nft_water_g_m2_s_derived",
    "plant_transpiration_kg_m2_h_derived", "crop_water_kg_m2_h",
    "fog_evap_g_m2_s_derived", "condensation_g_m2_s", "cover_C", "sky_C",
    "pipe_rail_action_C", "pipe_rail_effective_C_derived", "pipe_heat_W_m2_derived",
    "indoor_PAR_umol_m2_s", "canopy_PAR_umol_m2_s", "solar_net_heat_W_m2",
    "neighbor_buffer_C", "LAI", "RH_report_clipped",
)

DEFAULT_CASES = [
    {"id": "bleiswijk_dim_cool", "city": "Bleiswijk", "season": "winter-type archetype", "t": 8, "rh": 85, "wind": 5, "rad": 120},
    {"id": "beijing_sunny_cold", "city": "Beijing", "season": "winter-type archetype", "t": -5, "rh": 45, "wind": 3, "rad": 500},
    {"id": "almeria_hot_dry", "city": "Almería", "season": "summer-type archetype", "t": 32, "rh": 35, "wind": 3.5, "rad": 800},
    {"id": "singapore_hot_humid", "city": "Singapore", "season": "summer-type archetype", "t": 31, "rh": 80, "wind": 1.8, "rad": 650},
]

@dataclass(frozen=True)
class Boundary:
    id: str
    t_out_c: float
    rh_out_pct: float
    wind_m_s: float
    rad_w_m2: float
    par_out_umol_m2_s: float | None = None
    heat_em_w_m2: float | None = None
    comparison_sky_c: float | None = None  # Equivalent model-output boundary, not pyrgeometer.
    rain: float = 0.0
    vent_lee_pct: float | None = None
    vent_wind_pct: float | None = None
    en_screen_pct: float = 0.0
    blackout_screen_pct: float = 0.0
    led_pct: float = 0.0
    pipe_low_c: float | None = None
    # A supplied flow isolates the original balances from their airflow constitutive law.
    flow_boundary_m3_m2_h: float | None = None
    heating_sp_c: float = 18.0
    vent_lee_sp_c: float = 21.0
    vent_wind_sp_c: float = 22.5
    min_lee_vent_pct: float = 0.0
    min_pipe_c: float = 0.0
    hd_sp_g_m3: float = 0.0
    co2_dose_kg_m2_5min: float = 0.0
    density_heads_m2_bed: float = 25.0
    lai: float = 2.0

    @classmethod
    def from_row(cls, record, minimum_rh=None):
        aliases = {"t": "t_out_c", "rh": "rh_out_pct", "wind": "wind_m_s", "rad": "rad_w_m2"}
        fields = cls.__dataclass_fields__
        input_params = {aliases.get(k,k): v for k,v in record.items() if aliases.get(k,k) in fields}
        if input_params.get("comparison_sky_c") is not None and input_params.get("heat_em_w_m2") is None:
            input_params["heat_em_w_m2"] = 4.6 * (input_params["comparison_sky_c"] - input_params["t_out_c"])
        if minimum_rh is not None and input_params["rh_out_pct"] < minimum_rh:
            input_params["rh_out_pct"] = minimum_rh
        return cls(**input_params)

    def validate(self, mode):
        def bounded(name, lo, hi, *, optional=False):
            x = getattr(self,name)
            if optional and x is None:
                return
            if not isinstance(x,(float,int)) or not math.isfinite(x) or not lo<=x<=hi:
                raise ValueError(f"{self.id}: {name} must be in [{lo}, {hi}]")
        for name,lo,hi in (
            ("t_out_c",-45,65),("rh_out_pct",0,100),("wind_m_s",0,60),("rad_w_m2",0,1400),
            ("rain",0,1),("density_heads_m2_bed",12,90),("lai",.05,3.8),("heating_sp_c",2,40),
            ("vent_lee_sp_c",3,45),("vent_wind_sp_c",3,48),("hd_sp_g_m3",0,35),
            ("co2_dose_kg_m2_5min",0,.01),("en_screen_pct",0,100),("blackout_screen_pct",0,100),
            ("led_pct",0,100),("min_lee_vent_pct",0,100),("min_pipe_c",0,95),
        ):
            bounded(name,lo,hi)
        for name,lo,hi in (
            ("vent_lee_pct",0,100),("vent_wind_pct",0,100),("pipe_low_c",0,100),
            ("par_out_umol_m2_s",0,3500),("heat_em_w_m2",-400,400),("comparison_sky_c",-90,75),
            ("flow_boundary_m3_m2_h",0,3000),
        ):
            bounded(name,lo,hi,optional=True)
        if mode=="fixed" and any(v is None for v in (self.vent_lee_pct,self.vent_wind_pct,self.pipe_low_c)):
            raise ValueError(f"{self.id}: fixed mode requires vent_lee_pct, vent_wind_pct, pipe_low_c")
        if mode=="prescribed-flow":
            if self.flow_boundary_m3_m2_h is None or self.pipe_low_c is None:
                raise ValueError(f"{self.id}: prescribed-flow requires flow_boundary_m3_m2_h and pipe_low_c")
        elif self.flow_boundary_m3_m2_h is not None:
            raise ValueError(f"{self.id}: explicit airflow is only used in prescribed-flow mode")

class CropProbe(LettuceCropModel):
    """Original lettuce physiology. Fixed LAI is a boundary for a static experiment only."""
    def __init__(self, b, *, dynamic=False):
        self.b, self.dynamic, self.observed = b, dynamic, []
        super().__init__()

    def step(self, **kw):
        if not self.dynamic:
            # LettuceCropModel defines LAI=0.068*x_s*density with unchanged native bounds.
            # fixed standing leaf structure gives a reproducible static canopy state.
            self.x_s = self.b.lai/(.068*self.b.density_heads_m2_bed)
            self.x_ns = .04
            self.gdd = 0
        out = super().step(**kw)
        # Diagnostic split of actual model output, using its explicit hydroponic term.
        nfte = self.k_water_evap * max(.25, 1-.6*(1-math.exp(-.68*out.lai))) * kw["hd_gm3"]
        self.observed.append((out.lai,out.transpiration_g_m2_s,out.transpiration_g_m2_s-nfte,nfte))
        return out

def rows_for(b, n, initial, par):
    row = core.StandardizedRow(
        ts="d0", t_air=initial[0], rh_air=initial[1], par_in=None, co2_air=initial[2],
        pipe_low=b.pipe_low_c or 0, pipe_grow=0, en_scr=b.en_screen_pct/100,
        blk_scr=b.blackout_screen_pct/100, vent_lee=(b.vent_lee_pct or 0)/100,
        vent_wind=(b.vent_wind_pct or 0)/100, led=b.led_pct/100, hd_sp=b.hd_sp_g_m3,
        co2_dose=b.co2_dose_kg_m2_5min, density=b.density_heads_m2_bed, t_out=b.t_out_c,
        rh_out=b.rh_out_pct, rad=b.rad_w_m2, par_out=par, wind=b.wind_m_s, rain=b.rain,
        heat_em=b.heat_em_w_m2, heat_sp=b.heating_sp_c, vent_lee_sp=b.vent_lee_sp_c,
        vent_wind_sp=b.vent_wind_sp_c, min_lee_vent=b.min_lee_vent_pct, min_pipe_temp=b.min_pipe_c,
        en_scr_sp=b.en_screen_pct, blk_scr_sp=b.blackout_screen_pct, led_sp=b.led_pct,
        imputed=True,
    )
    return row, [replace(row,ts=f"d{i/288:.10f}",co2_air=None) for i in range(1,n+1)]

def one_run(b,mode,dynamic,n,initial,area_override=None):
    par=b.par_out_umol_m2_s if b.par_out_umol_m2_s is not None else b.rad_w_m2*DEFAULT_PAR_FACTOR
    if mode=="prescribed-flow":
        # This pathway only asks how the same heat/vapor balances respond to a common flow.
        fixed_g=b.flow_boundary_m3_m2_h/3600.0
    else:
        fixed_g=None
    p=core.MicroclimateParams()
    hw=core.EDITION_HARDWARE_SPECS[EDITION]
    if area_override is not None:
        if not math.isfinite(area_override) or not 0<area_override<=1:
            raise ValueError("Effective area ratio override must be in (0,1]")
        hw=replace(hw,growing_area_ratio=area_override)
    s,values=rows_for(b,n,initial,par)
    plant=CropProbe(b,dynamic=dynamic)
    e0,c0,rh0=core.exchange_inputs,core.solve_cover_node,core._rh_from_ah
    iisi0=core.HoogendoornIISIComputer
    exchanged, coverings, rhcalls, storage, trace, rail=[],[],[],[],[],[]
    class ObserveIISI(iisi0):
        def step(self, **kwargs):
            action=super().step(**kwargs)
            rail.append(action.pipe_temp_c)
            return action
    def observe_exchange(hw, pp, row, day, se, sb, led, vl, vw):
        pi,pc,g,u,q=e0(hw,pp,row,day,se,sb,led,vl,vw)
        if fixed_g is not None:
            g=fixed_g
        exchanged.append((pi,pc,g,q,vl,vw))
        return pi,pc,g,u,q
    def observe_cover(*args,**kwargs):
        q,cond,cover,sky=c0(*args,**kwargs)
        coverings.append((cond,cover,sky))
        return q,cond,cover,sky
    def observe_rh(t,ah):
        r=rh0(t,ah)
        rhcalls.append((t,ah,r))
        return r
    def observe_state(i,crop,mass,adj):
        storage.append((mass,adj))
    core.exchange_inputs,core.solve_cover_node,core._rh_from_ah=observe_exchange,observe_cover,observe_rh
    if mode=="iisi":
        core.HoogendoornIISIComputer=ObserveIISI
    try:
        core.UniversalMicroclimateSimulator(hw,plant,p).run(
            values,closed_loop=(mode=="iisi"),dt_s=DT_S,initial=s,trace=trace,on_state=observe_state)
    finally:
        core.exchange_inputs,core.solve_cover_node,core._rh_from_ah=e0,c0,rh0
        core.HoogendoornIISIComputer=iisi0
    if mode!="iisi":
        rail=[b.pipe_low_c or 0.0]*n
    assert len(rail)==n
    assert len(rhcalls)==2*n
    assert all(len(z)==n for z in (exchanged,coverings,storage,trace,plant.observed))
    points=[]
    tp_eff=max(initial[0],b.pipe_low_c or 0.0)
    for i,(climate,flux,cover,stor,crop) in enumerate(zip(trace,exchanged,coverings,storage,plant.observed)):
        t,r,c=climate; pi,pc,g,q,vl,vw=flux; cond,tc,sky=cover; mm,ta=stor; lai,water,leaf,nft=crop
        ti,ahi,_=rhcalls[2*i]
        _,ah,rh=rhcalls[2*i+1]
        deficit=max(0.,core._abs_hum(ti,100.)-ahi)
        fog=(min(.0611,p.k_fog*max(0.,deficit-(max(4.5,min(7.,b.hd_sp_g_m3))+2.5))) if b.hd_sp_g_m3>.5 else 0.)
        true_rh=100*ah/core._abs_hum(t,100.)
        tp=rail[i]
        tp_eff=tp if tp>15 else ti+(tp_eff-ti)*math.exp(-DT_S/1500.0)
        pipe_heat=p.k_pipe_low*max(0.,tp_eff-ti)
        vals=(t,r,ah,c,mm,g*3600/p.h_mean,g*3600,vl*100,vw*100,water,leaf,nft,3.6*leaf,3.6*water,
              fog,cond,tc,sky,tp,tp_eff,pipe_heat,pi,pc,q,ta,lai,int(true_rh>100+1.e-9 or true_rh<5-1.e-9))
        assert rh==r and abs(leaf+nft-water)<1.e-12 and all(math.isfinite(x) for x in vals)
        points.append(dict(zip(METRICS,vals)))
    return points

def steady(b,mode,dynamic,hours,tail_h,dual=True,area_override=None):
    b.validate(mode)
    n=round(hours*3600/DT_S)
    nt=round(tail_h*3600/DT_S)
    if nt<1 or n<2*nt:
        raise ValueError("Hours must span at least two positive tail windows")
    ini=(20.0,70.0,420.0)
    first=one_run(b,mode,dynamic,n,ini,area_override)
    tail=first[-nt:]
    prior=first[-2*nt:-nt]
    avg=lambda seq:{k:mean(s[k] for s in seq) for k in METRICS}
    t0,t1=avg(tail),avg(prior)
    spans={k:max(s[k] for s in tail)-min(s[k] for s in tail) for k in METRICS}
    drift={k:t0[k]-t1[k] for k in METRICS}
    checks={k:{"span":spans[k],"delta_from_prior_window":drift[k],"limit":tol,
               "pass":spans[k]<=tol and abs(drift[k])<=tol} for k,tol in TAIL_TOL.items()}
    agreement=None
    if dual:
        alt_ini=(min(55.,max(3.,b.t_out_c+10)),55.,500.)
        alt=avg(one_run(b,mode,dynamic,n,alt_ini,area_override)[-nt:])
        agreement={k:{"delta":alt[k]-t0[k],"limit":tol,"pass":abs(alt[k]-t0[k])<=tol}
                   for k,tol in DUAL_START_TOL.items()}
    passed=all(c["pass"] for c in checks.values()) and (agreement is None or all(v["pass"] for v in agreement.values()))
    return {
        "effective":asdict(b), "mode":mode, "dynamic_crop":dynamic, "steady":passed,
        "research_area_ratio_override":area_override,
        "initial_t_rh_co2":ini,"integration_hours":hours,"tail_hours":tail_h,
        "tail_mean":t0,"tail_span":spans,"step_count":n,
        "tail_convergence":checks,"alternative_initial_cross_check":agreement,
        "inputs_assumptions":{"outdoor_PAR":("explicit" if b.par_out_umol_m2_s is not None else f"approximated {DEFAULT_PAR_FACTOR} x global W/m2"),
                               "sky_longwave":("equivalent requested comparison sky temperature, not observed" if b.comparison_sky_c is not None else
                                               "explicit longwave forcing" if b.heat_em_w_m2 is not None and abs(b.heat_em_w_m2)>.5 else
                                               "native outside-RH cloud/sky proxy, not observed"),
                               "comparison_sky_C": b.comparison_sky_c,
                               "native_sky_C": t0["sky_C"],
                               "requested_sky_matched": (abs(t0["sky_C"]-b.comparison_sky_c)<1.e-8 if b.comparison_sky_c is not None else None),
                               "flow_equivalent":("input by construction; cannot validate airflow" if mode=="prescribed-flow" else "native model")}
    }

def changes(b):
    # One driver at a time. Recomputed PAR only for solar cases when no independent PAR was supplied.
    return [("t_plus_3",replace(b,t_out_c=b.t_out_c+3)),
            ("rh_plus_10pp",replace(b,rh_out_pct=min(100,b.rh_out_pct+10))),
            ("wind_plus_2",replace(b,wind_m_s=b.wind_m_s+2)),
            ("solar_minus_150",replace(b,rad_w_m2=max(0,b.rad_w_m2-150)))]

def triplet(result):
    a=result["tail_mean"]
    return "/".join(f"{a[k]:.3f}" for k in ("t_air_C","rh_pct","ah_gm3","vent_ach","crop_water_kg_m2_h"))

def self_test():
    b=Boundary("neutral",18,55,2,300,vent_lee_pct=35,vent_wind_pct=25,pipe_low_c=0)
    a=steady(b,"fixed",False,144,6)
    assert a["steady"],a["tail_convergence"]
    w=steady(replace(b,wind_m_s=4),"fixed",False,144,6)
    assert w["tail_mean"]["vent_ach"]>a["tail_mean"]["vent_ach"]
    h=steady(replace(b,rh_out_pct=65),"fixed",False,144,6)
    assert h["tail_mean"]["ah_gm3"]>a["tail_mean"]["ah_gm3"]
    forced=steady(replace(b,flow_boundary_m3_m2_h=15),"prescribed-flow",False,144,6,False)
    assert abs(forced["tail_mean"]["vent_m3_m2_h"]-15)<1.e-12
    assert all(abs(a["tail_mean"][k]-v)<1.e-9 for k,v in {"LAI":2.,"vent_lee_pct":35.,"vent_wind_pct":25.}.items())
    greater=steady(b,"fixed",False,144,6,False,1.0)
    assert greater["tail_mean"]["plant_transpiration_g_m2_s_derived"] > a["tail_mean"]["plant_transpiration_g_m2_s_derived"]
    assert core.EDITION_HARDWARE_SPECS[EDITION].growing_area_ratio<1
    print("Original-state smoke tests passed (convergence, wind, humidity, LAI/actions and imposed flow).")


TREND_TOL={"temperature_C":.1,"RH_pp":.25,"AH_gm3":.10,"vent_m3_m2_h":.5,"transp_g_m2_h":5.0}

def kassim_driver(row, mode):
    """Translate observed model output columns into explicit native boundary input."""
    record=dict(row)
    record["comparison_sky_c"]=row["sky_T"]
    record["heat_em_w_m2"]=row["heat_em"]
    assert abs(record["heat_em_w_m2"]-4.6*(row["sky_T"]-row["t"]))<1.e-7
    for k in ("en_screen_pct","blackout_screen_pct","led_pct","hd_sp_g_m3"):
        if record.get(k,0)!=0:
            raise ValueError(f"{row['id']}: nonzero {k} in a documented no-equipment comparison")
        record[k]=0
    assert abs(row["pipe_low_c"]-(row["rail_T"] if row["pipe_heat_wm2"]>1.0 else 0))<1.e-6
    if mode=="fixed":
        record["kassim_flow_not_used_m3_m2_h"]=record.pop("flow_boundary_m3_m2_h")
    elif mode!="prescribed-flow":
        raise ValueError("--kassim-reference is for fixed or prescribed-flow mode, not IISI")
    return record

def compare_probes(reference, fixed, forced):
    cases={r["id"]:r for r in reference}
    assert len(cases)==len(reference)
    assert fixed["mode"]=="fixed" and forced["mode"]=="prescribed-flow"
    assert set(cases)==set(fixed["cases"])==set(forced["cases"])
    def value(r):
        return dict(temperature_C=r["indoor_T"],RH_pp=r["indoor_RH"],
                    AH_gm3=core._abs_hum(r["indoor_T"],r["indoor_RH"]),
                    vent_m3_m2_h=r["flow_boundary_m3_m2_h"],transp_g_m2_h=r["transp_gm2_h"])
    def native(q):
        a=q["tail_mean"]
        return dict(temperature_C=a["t_air_C"],RH_pp=a["rh_pct"],AH_gm3=a["ah_gm3"],
                    vent_m3_m2_h=a["vent_m3_m2_h"],transp_g_m2_h=3600*a["plant_transpiration_g_m2_s_derived"])
    for id,r in cases.items():
        for model in (fixed,forced):
            b=model["cases"][id]["effective"]
            for a,k in (("t","t_out_c"),("rh","rh_out_pct"),("wind","wind_m_s"),("rad","rad_w_m2"),
                        ("vent_lee_pct","vent_lee_pct"),("vent_wind_pct","vent_wind_pct"),("pipe_low_c","pipe_low_c")):
                assert abs(r[a]-b[k])<1.e-6,(id,a,r[a],b[k])
        assert abs(native(forced["cases"][id])["vent_m3_m2_h"]-r["flow_boundary_m3_m2_h"])<1.e-6
    def direction(delta, threshold):
        if abs(delta)<=threshold:
            return "flat"
        return "up" if delta>0 else "down"
    absolute={n:{k:value(cases[k]) if n=="Kassim" else native(model["cases"][k]) for k in cases}
              for n,model in (("Kassim",None),("native_fixed_openings",fixed),("native_imposed_flow",forced))}
    trends={}
    for id in cases:
        stem=None
        for suffix in ("_humidity_plus10","_wind_plus2"):
            if id.endswith(suffix):
                stem=id[:-len(suffix)]
                break
        if stem is None:
            continue
        rows={n:{m:{'delta': d[m]-all_values[stem][m],
                      'direction':direction(d[m]-all_values[stem][m], TREND_TOL[m])}
                 for m in TREND_TOL} for n,all_values in absolute.items() for d in [all_values[id]]}
        checks={n:all(model["cases"][k]["steady"] and model["cases"][k]["inputs_assumptions"]["requested_sky_matched"]
                      for k in (stem,id)) for n,model in (("native_fixed_openings",fixed),("native_imposed_flow",forced))}
        match={n:{m:(None if (m=="vent_m3_m2_h" and n=="native_imposed_flow") or not checks[n]
                     else r[m]["direction"]==rows["Kassim"][m]["direction"]) for m in TREND_TOL}
               for n,r in rows.items() if n!="Kassim"}
        trends[id]={"base":stem,"paired_delta":rows,"native_pair_passes_steady_and_sky":checks,"matches_direction":match}
    counts={n:{m:{"comparable":sum(x["matches_direction"][n][m] is not None for x in trends.values()),
                  "agree":sum(x["matches_direction"][n][m] is True for x in trends.values())} for m in TREND_TOL}
            for n in ("native_fixed_openings","native_imposed_flow")}
    seasonal={}
    seasons=("spring","summer","autumn","winter")
    cities=sorted({id.rsplit("_",1)[0] for id in cases if id.rsplit("_",1)[-1] in seasons})
    for city in cities:
        ids=[f"{city}_{s}" for s in seasons if f"{city}_{s}" in cases]
        if len(ids)!=4:
            continue
        ordered={n:{q:sorted({i:x[i][q] for i in ids},key=lambda i:x[i][q]) for q in TREND_TOL} for n,x in absolute.items()}
        seasonal_count={}
        pairs=[(a,b) for i,a in enumerate(ids) for b in ids[i+1:]]
        for n in ("native_fixed_openings","native_imposed_flow"):
            models=fixed if n=="native_fixed_openings" else forced
            seasonal_count[n]={}
            for metric,tol in TREND_TOL.items():
                qualified=[] if n=="native_imposed_flow" and metric=="vent_m3_m2_h" else [
                    (a,b) for a,b in pairs if all(models["cases"][j]["steady"] and models["cases"][j]["inputs_assumptions"]["requested_sky_matched"] for j in (a,b))]
                same=lambda a,b: direction(absolute[n][b][metric]-absolute[n][a][metric],tol)==direction(absolute["Kassim"][b][metric]-absolute["Kassim"][a][metric],tol)
                seasonal_count[n][metric]={"comparable":len(qualified),"agree":sum(same(a,b) for a,b in qualified)}
        seasonal[city]={"low_to_high":ordered,"six_season_snapshot_pairs":seasonal_count}
    return {"scope":"Directional cross-model diagnostic, not independent greenhouse validation, common Dutch geometry nominal only.",
            "method":"All suffix perturbations pair each model with its own baseline, holding a prescribed outdoor snapshot. Kassim feedback openings and heating response can change, so these are realized-regime differences, not pure fixed-actuator derivatives.",
            "airflow":"Imposed-flow branch uses Kassim flow by construction; flow trend there is not a validation metric.",
            "humidity":"Kassim AH is derived from displayed T/RH (rounded); native AH is raw gas phase.",
            "transpiration":"Native comparison uses plant-only model transpiration, derived by subtracting model NFT evaporation; not a crop measurement. Both display in g/m2 greenhouse floor/h as an assumed interpretation; denominators and LAI may differ.",
            "CO2":"No paired comparison: no common known CO2 injection boundary.",
            "thresholds_inclusive_flat":TREND_TOL,"absolute":absolute,"paired":trends,"direction_counts":counts,
            "seasonal_comparison_limit":"Six pairwise order comparisons across four selected midday snapshots in each city; neither full seasons nor independently repeated effects.",
            "seasonal_order":seasonal}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases",type=Path,help="List of boundary rows; recognizes t/rh/wind/rad aliases")
    parser.add_argument("--case",action="append",help="Restrict to case ids, may repeat")
    parser.add_argument("--output",type=Path)
    parser.add_argument("--kassim-reference",action="store_true",help="Translate the documented Kassim feedback matrix given to --cases")
    parser.add_argument("--compare-fixed",type=Path,help="Saved native fixed-window output to compare with --cases reference")
    parser.add_argument("--compare-flow",type=Path,help="Saved native imposed-flow output to compare with --cases reference")
    parser.add_argument("--mode",choices=("fixed","iisi","prescribed-flow"),default="iisi")
    parser.add_argument("--min-rh",type=float,help="Explicit input lower bound, retains raw row unchanged; omitted means no clamp")
    parser.add_argument("--hours",type=float,default=336)
    parser.add_argument("--tail-hours",type=float,default=6)
    parser.add_argument("--no-dual",action="store_true",help="Skip alternate initial state check")
    parser.add_argument("--research-growing-area-ratio",type=float,help="Diagnostic assumption only; replace effective bed area share, e.g. 1.0 for full cover")
    parser.add_argument("--dynamic-crop",action="store_true",help="Use fully evolving original lettuce biomass; not a fixed canopy")
    parser.add_argument("--sensitivity",action="store_true",help="One-at-a-time temperature/RH/wind/solar on chosen cases")
    parser.add_argument("--self-test",action="store_true")
    args=parser.parse_args()
    if args.self_test:
        self_test()
        return
    if args.output and args.output.resolve().is_relative_to(Path(__file__).resolve().parents[1]/"docs"/"site"):
        parser.error("This research tool cannot write artifacts to docs/site")
    if args.min_rh is not None and not 0<=args.min_rh<=100:
        parser.error("--min-rh must be 0..100")
    if not math.isfinite(args.hours) or not math.isfinite(args.tail_hours) or args.hours>720 or args.tail_hours<=0:
        parser.error("Finite hours and positive tail hours required; maximum 720h")
    matrix=json.loads(args.cases.read_text(encoding="utf-8-sig")) if args.cases else DEFAULT_CASES
    if not isinstance(matrix,list) or not matrix:
        parser.error("Expected a nonempty JSON list")
    if args.compare_fixed or args.compare_flow:
        if not (args.compare_fixed and args.compare_flow and args.cases and args.output):
            parser.error("Comparison requires --cases, --compare-fixed, --compare-flow and --output")
        fixed=json.loads(args.compare_fixed.read_text(encoding="utf-8-sig"))
        forced=json.loads(args.compare_flow.read_text(encoding="utf-8-sig"))
        comparison=compare_probes(matrix,fixed,forced)
        args.output.write_text(json.dumps(comparison,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print(json.dumps(comparison["direction_counts"],ensure_ascii=False,indent=2))
        return
    if args.kassim_reference:
        matrix=[kassim_driver(r,args.mode) for r in matrix]
    report={"scope":"Native original AGC3 simulator; not Kassim responses/controls or actual greenhouse observations",
            "mode":args.mode,"crop_mode":("evolving original lettuce" if args.dynamic_crop else "fixed canopy LAI, original lettuce flux equations"),
            "weather":"Constant recorded/provided outdoor boundaries; city/season labels are not sites of this native model.",
            "model_sha256":hashlib.sha256(Path(core.__file__).read_bytes()).hexdigest(),
            "hardware":asdict(core.EDITION_HARDWARE_SPECS[EDITION]),"parameters":asdict(core.MicroclimateParams()),
            "research_area_ratio_override":args.research_growing_area_ratio,
            "area_ratio_note":"A value other than null is an explicit sensitivity, not stock native hardware nor an established Kassim parameter.",
            "notes":{"action_alternatives":"fixed=provided achieved vents, rail temperature, screens/light; iisi=original local temperate AGC control with setpoints, not Kassim; prescribed-flow=provided effective flow (unprovable airflow match), fixed rail temperature",
                     "humidity_control":"The original IISI uses humidity deficit, not a direct RH setpoint. A nonzero hd_sp may also induce its native fog rule; 0 disables this feature intentionally.",
                     "drift":"Report tail even if not steady, but flag as unfit for a single equilibrium comparison. Alternate initial state criterion included unless explicitly disabled.",
                     "crop_flux":"Plant-only split plus NFT is an algebraic diagnostic of same original crop-water term. Transpiration fractions are not measured.",
                     "rail_heat":"Rail Watts is a diagnostic reconstruction of original k_pipe_low and pipe hold/cooling. It is not a measured flow or applied future Kassim power.",
                     "normalization":"Native ACH uses 4.2 m effective mean height. Crop fluxes and volumetric flow per greenhouse floor m².",
                     "steady_tail_metrics":TAIL_TOL,"dual_start_metrics":DUAL_START_TOL},
            "cases":{}}
    print("case | mode | steady | T_C/RH_%/AH_gm3/ACH/crop_water_kg_m2_h")
    for row in matrix:
        b=Boundary.from_row(row,args.min_rh)
        if args.case and b.id not in args.case:
            continue
        if b.id in report["cases"]:
            parser.error(f"Duplicate case id: {b.id}")
        res=steady(b,args.mode,args.dynamic_crop,args.hours,args.tail_hours,not args.no_dual,args.research_growing_area_ratio)
        res["source"]=row
        print(f"{b.id} | {args.mode} | {res['steady']} | {triplet(res)}",flush=True)
        if args.sensitivity:
            paired={}
            for name,modified in changes(b):
                y=steady(modified,args.mode,args.dynamic_crop,args.hours,args.tail_hours,not args.no_dual,args.research_growing_area_ratio)
                paired[name]={"effective":y["effective"],"steady":y["steady"],
                              "tail_mean":y["tail_mean"],"tail_convergence":y["tail_convergence"],
                              "delta":{k:y["tail_mean"][k]-res["tail_mean"][k] for k in METRICS}}
                print(f"{b.id}/{name} | {args.mode} | {y['steady']} | {triplet(y)}",flush=True)
            res["one_factor_deltas"]=paired
        report["cases"][b.id]=res
    if not report["cases"]:
        parser.error("No requested cases found")
    if args.output:
        args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()

