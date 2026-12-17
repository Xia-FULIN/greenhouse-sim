"""Frozen common AGC measured-forcing replay. Research only, no production edits."""
import argparse, hashlib, json, math, os
from collections import defaultdict
from copy import deepcopy
from dataclasses import replace
from itertools import product
from pathlib import Path
from statistics import mean
from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics import universal_microclimate as m
from greenhouse_digital_twin.physics.agc_time import slot
from tools.agc_cross_edition_scorecard import REVIEW_EXCLUSIONS
from tools.agc_four_physics_forecast import DATA,HOURS,MAX,STEPS_DAY,reset_strict_grid

VARS=("T_C","RH_pp","AH_gm3_raw","CO2_ppm","AH_gm3_from_display_RH")
B0=(1.,1.,1.)
GRID=((.70,.85,1.,1.15),(.65,1.,1.35,1.70),(.67,1.,1.50))
TEM=Path(os.environ["TEMP"])
SRC=hashlib.sha256(Path(m.__file__).read_bytes()).hexdigest()
RULES={"mode":"retrospective with measured standardized weather and logged actuators/setpoints; not a prediction, policy test or measured delivery validation",
       "scoring":"summer Reference early 2/3 only used in fit, other teams only after shared cutoff; winter and external seasons full; 30h origin phase, 48h benchmark sampling eligibility, no imputed driver rows in scored 24h segment",
       "objective":"equal normalized T and raw absolute humidity RMSE, both not over 102% current on train and RH not past +.25 pp",
       "observable_inputs":"one indoor observation at start only; rolling density fixed at start; continuous realizes historical crop spacing",
       "water_and_CO2":"logged commands vs actual delivered flow not verified; AGC3 CO2 dose unavailable; proxy source caveats preserved"}

def load(key):
    hw,crop,read=DATA[key]
    kw={"causal":True} if key in ("agc2","agc3_exp1","agc3_exp2") else {}
    if key.startswith("agc3"):
        kw.update(led_input="logged_command",align_clock=True)
    return (hw,crop,read(**kw))

def masked(r,init,hold):
    return replace(r,t_air=init.t_air,rh_air=init.rh_air,co2_air=None,par_in=None,imputed=True,density=init.density if hold else r.density)

def actual(r):
    c=r.co2_air
    a=m._abs_hum(r.t_air,r.rh_air)
    return [r.t_air,r.rh_air,a,c if c is not None and 250<=c<=1800 else None,a]

def sim(drivers,init,hw,crop,param,age=1,resume=None,capture=None):
    a0,ex0=m._rh_from_ah,m.exchange_inputs
    ah,series=[],[]
    solar,vent,mass=param
    pp=m.MicroclimateParams()
    pp=replace(pp,k_vent=pp.k_vent*vent,cap_mass=pp.cap_mass*mass)
    def ah_hook(t,a):
        ah.append(a)
        return a0(t,a)
    def heat_hook(*args):
        para,parc,g,u,q=ex0(*args)
        return para,parc,g,u,solar*q
    m._rh_from_ah,m.exchange_inputs=ah_hook,heat_hook
    try:
        m.UniversalMicroclimateSimulator(m.EDITION_HARDWARE_SPECS[hw],create_crop_model(crop),pp).run(
                drivers,initial=init,age_steps=age,resume=resume,trace=series,on_state=capture)
    finally:
        m._rh_from_ah,m.exchange_inputs=a0,ex0
    assert len(ah)==2*len(drivers)==2*len(series)
    return [[t,r,v,c,m._abs_hum(t,r)] for (t,r,c),v in zip(series,ah[1::2])]

def held(rows):
    """Fill missing historical state propagation only using previous actuator and weather."""
    prev=rows[0]
    for i,row in enumerate(rows[1:],1):
        for j in range(slot(prev.ts)+1,slot(row.ts)):
            yield None,masked(replace(prev,ts=f"d{j/288:.9f}"),rows[0],False)
        yield i,masked(row,rows[0],False)
        prev=row

def warm(rows,hw,crop,param,ind=frozenset(),premade=None):
    ids,drivers=premade if premade is not None else tuple(zip(*held(rows)))
    ms={}
    def capture(i,plant,mass,adj):
        j=ids[i]
        if j in ind:
            ms[j]=(deepcopy(plant),mass,adj)
    pred=sim(drivers,rows[0],hw,crop,param,capture=capture if ind else None)
    assert set(ms)==ind
    return {i:v for i,v in zip(ids,pred) if i is not None},ms,ids.count(None)

def err(samples,key):
    out={}
    for j,v in enumerate(VARS):
        e=[z[key][j]-z["actual"][j] for z in samples if z["actual"][j] is not None]
        out[v]={"n":len(e),"rmse":math.sqrt(mean(z*z for z in e)) if e else None,"bias":mean(e) if e else None}
    return out

def fit(data):
    hw,crop,teams=data
    rr,dups=reset_strict_grid(teams["reference"][0])
    left,right=slot(rr[0].ts),slot(rr[-1].ts)
    stop=left+2*(right-left)//3
    rows=[r for r in rr if slot(r.ts)<stop]
    observed={i:actual(r) for i,r in enumerate(rows) if i and not r.imputed}
    material=tuple(zip(*held(rows)))
    def f(x):
        p,_,gaps=warm(rows,hw,crop,x,premade=material)
        s=err([{"actual":y,"p":p[i]} for i,y in observed.items()],"p")
        return {k:v['rmse'] for k,v in s.items()},gaps
    baseline,gaps=f(B0); search=[]
    for combo in product(*GRID):
        x=f(combo)[0] if combo!=B0 else baseline
        j=mean(x[k]/baseline[k] for k in ("T_C","AH_gm3_raw"))
        good=all(x[k]<=1.02*baseline[k] for k in ("T_C","AH_gm3_raw")) and x["RH_pp"]<=baseline["RH_pp"]+.25
        search.append({"parameters":combo,"rmse":x,"fit_loss":j,"eligible":good})
    chosen=min([x for x in search if x["eligible"]],key=lambda x:(x["fit_loss"],sum(abs(math.log(y)) for y in x["parameters"])))
    out={"training_team":"summer AGC3 Reference","cutoff":stop,"reference_start":left,"reference_end":right,"train_n":len(observed),
         "history_gap_fills":gaps,"duplicate_rows":dups,"source_hash":SRC,"grid_names":["solar_heat_gain_multiplier","k_vent_multiplier","cap_mass_multiplier"],
         "rules":RULES,"baseline":baseline,"frozen":chosen,"grid":search}
    (TEM/"agc-measured-unified-fit.json").write_text(json.dumps(out,indent=2),encoding="utf8")
    print("FIT",out["train_n"],out["cutoff"],baseline,chosen,flush=True)
    return out

def starts(rows,cutoff):
    t=[slot(r.ts) for r in rows]
    common={i for i in range(STEPS_DAY-1,len(rows)-MAX) if (t[i]-t[0])%360==(STEPS_DAY-1)%360
        and t[i+MAX]-t[i-STEPS_DAY+1]==MAX+STEPS_DAY-1 and not rows[i].imputed
        and not any(rows[i+h*12].imputed or rows[i+h*12-288*((h+23)//24)].imputed for h in HOURS)}
    after={i for i in common if t[i]>=cutoff}
    valid={i for i in after if not any(r.imputed for r in rows[i+1:i+289])}
    return valid,len(common),len(after)

def summarize(data):
    result={}
    for name,rows in (("all",data),("bright",[r for r in data if r["target_rad"]>=350]),
                      ("dark",[r for r in data if r["target_rad"]<5]),
                      ("high_vent",[r for r in data if r["target_max_vent"]>=.35]),
                      ("high_rh",[r for r in data if r["actual"][1]>=90])):
        ps={t:[r for r in rows if r["team"]==t] for t in sorted({r["team"] for r in rows})}
        t={k:{q:err(v,q) for q in ("base","candidate")} for k,v in ps.items()}
        def macro(q,v):
            vv=[y[q][v] for y in t.values() if y[q][v]["n"]]
            return {"n":sum(a["n"] for a in vv),"teams":len(vv),**{i:mean(x[i] for x in vv) if vv else None for i in ("rmse","bias")}}
        a={q:{v:macro(q,v) for v in VARS} for q in ("base","candidate")}
        result[name]={"n":len(rows),"by_team":t,"macro":a,"pooled":{q:err(rows,q) for q in a}}
    return result

def assess(key,fr,bundle):
    hw,crop,data=bundle
    cutoff=fr["cutoff"] if key=="agc3_exp2" else -1
    params=tuple(fr["frozen"]["parameters"])
    cc=[]; rr=[]; coverage={}
    for team,(seq,_) in data.items():
        if "ref" in team.casefold() or team.casefold() in REVIEW_EXCLUSIONS.get(key,{}):
            continue
        rows,dups=reset_strict_grid(seq)
        idx,n0,n1=starts(rows,cutoff)
        materials=tuple(zip(*held(rows)))
        p0,w0,gaps=warm(rows,hw,crop,B0,idx,materials)
        p1,w1,_=warm(rows,hw,crop,params,idx,materials)
        def pair(start,real,p0,p1):
            return {"campaign":key,"team":team,"origin_slot":slot(start.ts),"target_slot":slot(real.ts),"target_rad":real.rad,
                    "target_max_vent":max(real.vent_lee,real.vent_wind),"actual":actual(real),"base":p0,"candidate":p1}
        cc.extend(pair(rows[0],r,p0[i],p1[i]) for i,r in enumerate(rows) if i and not r.imputed and slot(r.ts)>=cutoff)
        cur=[]
        for i in sorted(idx):
            init=rows[i]
            drive=[masked(r,init,True) for r in rows[i+1:i+289]]
            assert all(slot(r.ts)==slot(init.ts)+j for j,r in enumerate(drive,1))
            age=slot(init.ts)-slot(rows[0].ts)+1
            pp=[sim(drive,init,hw,crop,p,age,deepcopy(w[i]))[-1] for p,w in ((B0,w0),(params,w1))]
            cur.append(pair(init,rows[i+288],*pp))
        rr.extend(cur)
        coverage[team]={"benchmark_origins":n0,"after_cutoff":n1,"scored":len(cur),"imputed_driver_windows_excluded":n1-len(cur),
                        "warm_state_causal_driver_gap_fills":gaps,"duplicates":dups}
        print(key,team,len(cur), {q:{k:round(v['rmse'],3) if v['rmse'] is not None else None for k,v in err(cur,q).items()} for q in ("base","candidate")},flush=True)
    out={"campaign":key,"rules":RULES,"source_hash":SRC,"cutoff":cutoff,"frozen":fr["frozen"],"coverage":coverage,
         "continuous":summarize(cc),"rolling_24h_measured":summarize(rr)}
    (TEM/f"agc-measured-unified-{key}.json").write_text(json.dumps(out,indent=2),encoding="utf8")
    (TEM/f"agc-measured-unified-{key}-24h.json").write_text(json.dumps(rr),encoding="utf8")
    print("RESULT",key,json.dumps({g:{p:[round(x["rmse"],3) if x["rmse"] is not None else None for x in v.values()]
                  for p,v in b["macro"].items()} for g,b in out["rolling_24h_measured"].items()}),flush=True)

def test():
    r=m.StandardizedRow('2022-05-24T02:00:00',20,80,350,520,33,0,.3,.2,.5,.6,.1,5,.0001,35,
                        8,78,230,461,2,0,-10,16,20,22,0,15,1,0,80)
    s=replace(r,ts='2022-05-24T02:05:00')
    a=masked(s,r,True)
    b=masked(replace(s,t_air=38,rh_air=20,par_in=999,co2_air=1498,density=90),r,True)
    assert a==b and a.co2_dose==s.co2_dose and a.vent_wind==s.vent_wind
    p0=sim([a],r,"agc3_lettuce","lettuce",B0)[0]
    assert p0==sim([b],r,"agc3_lettuce","lettuce",B0)[0]
    p1=sim([b],r,"agc3_lettuce","lettuce",(.85,1,1))[0]
    assert p0[0]>p1[0] and p0[2:4]==p1[2:4],(p0,p1)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--edition',action='append',choices=tuple(DATA))
    ap.add_argument('--use-frozen',action='store_true')
    ap.add_argument('--fit-only',action='store_true')
    ap.add_argument('--self-test-only',action='store_true')
    args=ap.parse_args()
    test()
    print("Input independence and separate thermal/PAR validated.",flush=True)
    if args.self_test_only:
        return
    summer=None
    if args.use_frozen:
        fr=json.loads((TEM/"agc-measured-unified-fit.json").read_text(encoding="utf8"))
        assert fr["source_hash"]==SRC
    else:
        print("Reading Summer Reference ...",flush=True)
        summer=load("agc3_exp2")
        fr=fit(summer)
    if args.fit_only:
        return
    for key in args.edition or ("agc3_exp2","agc3_exp1","agc1","agc2","agc4"):
        print("Evaluating",key,flush=True)
        assess(key,fr,summer if key=="agc3_exp2" and summer is not None else load(key))

if __name__=="__main__":
    main()

