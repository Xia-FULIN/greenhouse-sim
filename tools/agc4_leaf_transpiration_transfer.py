"""2023/24 dwarf tomato leaf/transpiration research only; no production edits."""
from __future__ import annotations
from argparse import ArgumentParser
from collections import defaultdict
from copy import deepcopy
from dataclasses import dataclass, replace
from datetime import date, datetime, time
from hashlib import sha256
from math import exp, expm1, sqrt
from pathlib import Path
from statistics import mean
import inspect, json

from greenhouse_digital_twin.crop.crop_models import DwarfTomatoCropModel
from greenhouse_digital_twin.physics.agc_time import slot
from greenhouse_digital_twin.physics.universal_microclimate import (
    EDITION_HARDWARE_SPECS, UniversalMicroclimateSimulator, _abs_hum,
)
from tools.agc4_pretrial_trend import grid, leaf_rows
from tools.agc4_pretrial_validation import D0, HW, STEP, climate, read
from tools.agc_four_physics_forecast import DATA, REVIEW_EXCLUSIONS, reset_strict_grid
from tools.agc_measured_forcing_replay import eligible, measured_forcing

ROOT=Path(__file__).resolve().parents[1]
FREEZE=date(2023,9,29)
START=datetime(2023,9,30)
NATIVE="native"
LEAF="prior_EC6_leaf_area"
BEER="published_tomato_PAR_k_only"
BOTH="prior_leaf_area_and_PAR_k"
ORACLE="oracle_all_destructive_dates_not_predictive"
MODES=(NATIVE,LEAF,BEER,BOTH,ORACLE)
K=.70
H=(1,6,24)


@dataclass(frozen=True)
class LeafCurve:
    initial_m2_plant:float
    tangent_start_degday:float
    max_relative_rate_per_degday:float

    def __call__(self,gdd):
        x=max(0.,gdd); b=self.tangent_start_degday; k=self.max_relative_rate_per_degday
        return self.initial_m2_plant*exp(k*min(x,b))*(1+k*max(0,x-b))


def curve_fit(x1,x2,a0,a1,a2):
    """Fixed-law C1 tangent from exponential to linear; exact three early means."""
    if not (0<x1<x2 and 0<a0<a1<a2):
        raise ValueError("early observations not increasing")
    def bisect(f,lo,hi):
        if not f(lo)<=0<=f(hi):
            raise ValueError("early data outside exponential-linear family")
        for _ in range(55):
            mid=(lo+hi)/2
            if f(mid)<0: lo=mid
            else: hi=mid
        return (lo+hi)/2
    def rate(tau):
        return bisect(lambda k:LeafCurve(a0,tau,k)(x1)-a1,0,2*(a1/a0-1)/x1)
    tau=bisect(lambda b:LeafCurve(a0,b,rate(b))(x2)-a2,0,x2)
    return LeafCurve(a0,tau,rate(tau))


def fit_early(observations,times,rows):
    thermal={}; fit=[]; anchors=[]
    for s in sorted({r["date"] for r in observations}):
        d=date.fromisoformat(s)
        g=sum(max(0,r.t_air-4)*300/86400 for t,r in zip(times,rows) if t<datetime.combine(d,time()))
        thermal[s]=g
        group=[r for r in observations if r["date"]==s]
        def area(part):
            return sum(r["n"]*r["leaf_cm2_per_plant_mean"] for r in part)/sum(r["n"] for r in part)/10000
        # Full sampler curve is used in the named oracle only, never fit.
        anchors.append((g,area(group)))
        if d<=FREEZE:
            part=[r for r in group if r["EC"] in ("not assigned","EC6")]
            fit.append(dict(date=s,gdd4=g,m2_plant=area(part),n=sum(r["n"] for r in part)))
    if len(fit)!=3 or fit[0]["gdd4"]!=0:
        raise AssertionError("unexpected age origin or early dates")
    a0,a1,a2=(v["m2_plant"] for v in fit)
    c=curve_fit(fit[1]["gdd4"],fit[2]["gdd4"],a0,a1,a2)
    assert max(abs(c(r["gdd4"])-r["m2_plant"]) for r in fit)<1e-10
    return c,thermal,fit,tuple(anchors)


def oracle_area(anchors,gdd):
    if gdd<anchors[0][0]: return anchors[0][1]
    for (a,x),(b,y) in zip(anchors,anchors[1:]):
        if gdd<=b: return x+(y-x)*(gdd-a)/(b-a)
    return anchors[-1][1]


def effective_lai(lai):
    return -expm1(-K*lai)/K


class DwarfResearch(DwarfTomatoCropModel):
    def __init__(self,mode,curve,anchors,fruit=False):
        super().__init__()
        self.mode=mode;self.curve=curve;self.anchors=anchors;self.fruit_interception=fruit

    def reset(self):
        super().reset()
        self.leaf_gdd4=0.

    def step(self,*,t_air_c,hd_gm3,co2_ppm,par_canopy_umol,density,growing_area_ratio,day_elapsed,dt_s=300.):
        age=self.leaf_gdd4
        self.leaf_gdd4+=max(0.,t_air_c-4.)*(dt_s/86400.)
        fruit0=self.fruit_dm_g_pot
        o=super().step(t_air_c=t_air_c,hd_gm3=hd_gm3,co2_ppm=co2_ppm,par_canopy_umol=par_canopy_umol,
                       density=density,growing_area_ratio=growing_area_ratio,day_elapsed=day_elapsed,dt_s=dt_s)
        if self.mode==NATIVE:
            return o
        dens=max(14.,min(60.,density if density>0 else 42.))
        lai=o.lai
        if self.mode in (LEAF,BOTH): lai=self.curve(age)*dens
        if self.mode==ORACLE: lai=oracle_area(self.anchors,age)*dens
        radiative_lai=effective_lai(lai) if self.mode in (BEER,BOTH) else lai
        transp=self.k_tr*growing_area_ratio*(.00075*hd_gm3*lai+.000016*par_canopy_umol*radiative_lai)
        # Climate experiment holds direct photosynthesis/CO2 and fruit physics fixed.
        if self.fruit_interception and self.mode==LEAF:
            native_lai=(.40+2.8*min(1.,day_elapsed/48.)**.72)*(dens/42.)**.55
            self.fruit_dm_g_pot=fruit0+(self.fruit_dm_g_pot-fruit0)*(-expm1(-.72*lai))/(-expm1(-.72*native_lai))
            ripe=max(0.,min(.96,1./(1.+exp(-(self.gdd-620.)/65.))))
            o=replace(o,yield_value=self.fruit_dm_g_pot/.068*ripe)
        return replace(o,lai=lai,transpiration_g_m2_s=transp)


def leaf_errors(areas,thermal,curve):
    points=[]
    for r in areas:
        g=thermal[r["date"]]
        p=curve(g)*r["density_plants_per_bench_m2"]
        points.append(dict(r,gdd4=g,pred_bench_LAI=p,date_held_out=r["date"]>str(FREEZE),treatment_held_out=r["EC"]=="EC3"))
    selections={"early_EC3":lambda p:p["treatment_held_out"] and not p["date_held_out"],
                "Nov09_all":lambda p:p["date_held_out"],
                "Nov09_EC3":lambda p:p["date_held_out"] and p["treatment_held_out"]}
    out={}
    for k,f in selections.items():
        q=list(filter(f,points))
        out[k]={"n_groups":len(q),"n_plants":sum(p["n"] for p in q)}
        for m,v in ((NATIVE,"modeled_bench_LAI"),(LEAF,"pred_bench_LAI")):
            out[k][m]={"rmse_LAI":sqrt(mean((p[v]-p["observed_bench_LAI_mean"])**2 for p in q)),
                        "rmse_leaf_cm2":sqrt(mean(((p[v]-p["observed_bench_LAI_mean"])*10000/p["density_plants_per_bench_m2"])**2 for p in q))}
    return dict(comparison=out,groups=points)


def simulation(rows,indices,elapsed,hw,curve,anchors,modes,density_schedule=False):
    if not indices: raise ValueError("no paired climate origins")
    origin_set=set(indices)
    state={}
    def build(mode):
        return UniversalMicroclimateSimulator(hw,DwarfResearch(mode,curve,anchors))
    for m in modes:
        sn={}
        def capture(i,p,mass,adj):
            if i in origin_set: sn[i]=(deepcopy(p),mass,adj)
        build(m).run(rows[:max(indices)+1],age_steps=elapsed(0),on_state=capture)
        state[m]=sn
    result=[]
    for i in indices:
        ori=rows[i]; measured=rows[i+1:i+289]
        given=list(measured_forcing(ori,measured))
        if density_schedule: given=[replace(q,density=t.density) for q,t in zip(given,measured)]
        traces={}
        for m in modes:
            b=[]; build(m).run(given,initial=ori,age_steps=elapsed(i+1),resume=deepcopy(state[m][i]),trace=b)
            if len(b)!=288: raise AssertionError("incomplete rollout")
            traces[m]=b
        for h in H:
            j=12*h-1; y=measured[j]
            result.append(dict(h=h,origin_slot=slot(ori.ts),target_slot=slot(y.ts),origin=ori.ts,target=y.ts,rad=y.rad,
                actual=[y.t_air,y.rh_air,y.co2_air],origin_gdd4=state[NATIVE][i][0].leaf_gdd4,
                predictions={m:b[j] for m,b in traces.items()}))
    return result


def scores(points,modes,domain_gdd):
    out={}
    for h in H:
        out[str(h)]={}
        for tag,include in (
            ("all",lambda p:True),("bright350",lambda p:p["rad"]>=350),
            ("dark5",lambda p:p["rad"]<5),("in_2023_thermal_age",lambda p:p["origin_gdd4"]<=domain_gdd)):
            ps=[p for p in points if p["h"]==h and include(p)]
            if ps:
                out[str(h)][tag]={"n":len(ps)}
                for m in modes:
                    e=[]
                    for p in ps:
                        t,rh,_=p["predictions"][m]; u,v,_=p["actual"]
                        e.append((t-u,rh-v,_abs_hum(t,rh)-_abs_hum(u,v)))
                    out[str(h)][tag][m]={k:dict(rmse=sqrt(mean(z*z for z in x)),bias=mean(x))
                        for k,x in zip(("T_C","RH_pp","AH_g_m3"),zip(*e))}
    return out


def crop_conditional(book,harvest,times,rows,curve,anchors):
    raw,_=climate(book)
    groups=defaultdict(list)
    for r in read(harvest,"Data_4th DH")[4:]:
        if isinstance(r[1],datetime) and isinstance(r[24],(int,float)):
            groups[str(r[7])].append(r)
    out=[]
    for label,column in (("high light","par1"),("med light","par2"),("low light","par3"),("no light","par4")):
        obs=groups[label]; end=obs[0][1]
        d=dict(light=label,n=len(obs),observed_fresh_of_measured_cluster_g=mean(r[24] for r in obs))
        for mode in (NATIVE,LEAF):
            crop=DwarfResearch(mode,curve,anchors,fruit=True)
            fill=0
            for t,r in zip(times,rows):
                if t>=end:break
                par=(raw.get(t) or {}).get(column)
                if not isinstance(par,(int,float)):
                    par=0.;fill+=1
                crop.step(t_air_c=r.t_air,hd_gm3=max(0.,_abs_hum(r.t_air,100)-_abs_hum(r.t_air,r.rh_air)),
                          co2_ppm=r.co2_air,par_canopy_umol=par,density=r.density,growing_area_ratio=HW.growing_area_ratio,
                          day_elapsed=(t-D0)/STEP/288,dt_s=300.)
            d[mode]=dict(model_total_fresh_g_pot=crop.fruit_dm_g_pot/.068,missing_PAR_zero_slots=fill)
        out.append(d)
    return {"frames":"Observed common air state plus treatment-specific PAR; not a crop forecast. Separate candidate changes only native intercepted-light factor in fruit assimilation consistently with predicted LAI.",
            "warning":"sample cluster fresh g and total modeled fresh g/pot have different support unless separately reconciled; not ripe calibration.",
            "groups":out}


def audit_rh_and_transfer(points):
    # The public trace exposes RH, clipped at [5,100], not the internal vapor state.
    # Do not silently remove clipped or high-radiation points when scoring.
    modes=tuple(points[0]["predictions"])
    clips={m:sum(p["predictions"][m][1] in (5.,100.) for p in points) for m in modes}
    teams=sorted({p["team"] for p in points if "team" in p})
    omit={}
    for team in teams:
        selected=[p for p in points if p["team"]!=team]
        if not selected: continue
        s=scores(selected, (NATIVE,BEER), float("inf"))["24"]["all"]
        omit[team]={"n":s["n"],**{k:s[BEER][k]["rmse"]-s[NATIVE][k]["rmse"]
              for k in ("T_C","RH_pp","AH_g_m3")}}
    return {"RH_forecast_clipped_count_24h":clips,
            "leave_each_team_out_optics_minus_native_RMSE_24h":omit}


def save(path,result):
    path.write_text(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf8")


def show(key,score):
    print(key,{v: {m:[round(q[n]["rmse"],3) for n in ("T_C","RH_pp","AH_g_m3")]
                  for m,q in s.items() if m!="n"} | {"n":s["n"]} for v,s in score["24"].items()},flush=True)


def main():
    check=inspect.getsource(DwarfTomatoCropModel.step)
    if not all(k in check for k in ("0.00075 * hd_gm3 + 0.000016 * par_canopy_umol","max(0.0, t_air_c - 10.0)",
                                   "0.40 + 2.8 * (day_frac ** 0.72)")):
        raise RuntimeError("Current native physiological formulas changed; review research branch")
    ap=ArgumentParser(description=__doc__)
    ap.add_argument("--climate",type=Path,default=ROOT/"challenge documents/ClimateTimeseries.xlsx")
    ap.add_argument("--harvest",type=Path,required=True)
    ap.add_argument("--output",type=Path,required=True)
    ap.add_argument("--transfer",action="store_true")
    a=ap.parse_args()
    if a.output.suffix.lower()!=".json" or a.output.resolve().is_relative_to(ROOT/"docs/site"):ap.error("research JSON only")
    times,rows=grid(a.climate)
    leaves=leaf_rows(a.harvest)
    curve,gdd,training,anchors=fit_early(leaves,times,rows)
    report={"scope":{
        "training":"For this experimental leaf clock base 4 C is fixed a priori; native fruit degree-days remain separate at base 10 C without changes. Use transplant A0; 9/18 and 9/29 use only EC6 pooled means. Early observed indoor temperature solely defines thermal age of early leaf observations. Fit no climate, conductance or crop yield target.",
        "holdout":"EC3 never fits; Nov09 both EC treatments never fit; 2023 climate origins from Sep30. 2024 different campaign, same crop kind, pretrial curve frozen; do not apply to other crops.",
        "replay":"Recorded outdoor/actuator forcing with no future indoor outcomes entering model, known spacing per campaign protocol. Mode-specific historical warmups are reconstructed after early crop training, from realized non-outcome forcing. Only crop vapor source and coupled heat modify climate. Photosynthesis and CO2 terms not directly changed in climate arms.",
        "par_only":"Use fixed 0.70 greenhouse tomato extinction coefficient. Light-effective LAI=(1-e^(-0.70*LAI))/0.70 for the PAR term only; VPD proportional to total LAI. No change to incident PAR, solar heat, or native coefficients. This is not a GreenLight or Penman–Monteith port.",
        "AH_metric":"Absolute humidity is derived from trace T and RH; clipped RH can censor errors relative to the internal water-vapor state. Clip counts accompany each 24-hour cohort.",
        "oracle":"Only named oracle climate branch interpolates using all, including late, measured destructive outcomes. Non-deployable diagnostic.",
        "sources":{"pretrial_WUR":"https://doi.org/10.4121/e1ee9de9-6ce9-4502-a37c-34b5b1372bed",
          "2024_WUR":"https://doi.org/10.4121/fa102772-32db-4b30-bace-12f2016722ce.v1",
          "early-growth_inspiration":"https://doi.org/10.1093/oxfordjournals.aob.a088084",
          "experimental_tomato_k":"https://www.sciencedirect.com/science/article/abs/pii/S1537511010002370",
          "GreenLight":"https://doi.org/10.1016/j.biosystemseng.2020.03.010",
          "transpiration_energy_balance":"https://doi.org/10.18174/202121"}},
        "inputs":{"climate_sha256":sha256(a.climate.read_bytes()).hexdigest(),"harvest_sha256":sha256(a.harvest.read_bytes()).hexdigest()},
        "leaf_parameters":vars(curve),"fit_observations":training,"leaf":leaf_errors(leaves,gdd,curve),"climate":{}}
    save(a.output,report)
    print("FIT",vars(curve),training,flush=True)
    print("HELD LEAVES",report["leaf"]["comparison"],flush=True)
    idx=[i for i,t in enumerate(times) if 288<=i<len(rows)-288 and t>=START and t.hour%6==0 and t.minute==0
         and not any(r.imputed for r in rows[i-288:i+289])]
    z=simulation(rows,idx,lambda i:(times[i]-D0)//STEP,HW,curve,anchors,MODES,True)
    s=scores(z,MODES,anchors[-1][0])
    report["climate"]["2023_pretrial"]=dict(cohorts=s,per_origin_24h=[p for p in z if p["h"]==24],
                                                  diagnostics_24h=audit_rh_and_transfer([p for p in z if p["h"]==24]))
    show("PRETRIAL",s)
    save(a.output,report)
    report["crop_conditional_2023"]=crop_conditional(a.climate,a.harvest,times,rows,curve,anchors)
    print("FRUIT",report["crop_conditional_2023"]["groups"],flush=True)
    save(a.output,report)
    if a.transfer:
        spec,_,loader=DATA["agc4"]
        hw=EDITION_HARDWARE_SPECS[spec]
        modes=MODES[:-1]
        all_rows=[];ends={}
        for team,(seq,y) in loader().items():
            if "reference" in team.casefold() or team.casefold() in REVIEW_EXCLUSIONS.get("agc4",{}):continue
            r,_=reset_strict_grid(seq)
            ticks,idx=eligible(r)
            p=simulation(r,idx,lambda i:ticks[i]-ticks[0],hw,curve,anchors,modes)
            all_rows.extend(dict(x,team=team) for x in p)
            ends[team]={"official_ripe_g_pot":y}
            for m in modes:
                sim=UniversalMicroclimateSimulator(hw,DwarfResearch(m,curve,anchors))
                o=sim.run(r)
                ends[team][m]=dict(ripe_g_pot=o["yield_sim"],final_leaf_gdd4=sim.crop.leaf_gdd4,final_native_ripening_gdd10=sim.crop.gdd)
            print("FINAL",team,len(idx),flush=True)
        s=scores(all_rows,modes,anchors[-1][0])
        report["climate"]["2024_agc4"]=dict(cohorts=s,terminal_ripe_g_pot_from_continuous_replay=ends,
                                          per_origin_24h=[p for p in all_rows if p["h"]==24],
                                          diagnostics_24h=audit_rh_and_transfer([p for p in all_rows if p["h"]==24]))
        show("TRANSFER",s)
        save(a.output,report)


if __name__=="__main__":
    main()

