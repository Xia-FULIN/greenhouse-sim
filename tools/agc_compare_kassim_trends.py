import json, math
from pathlib import Path
from statistics import mean,median
from collections import defaultdict
def load(p): return json.loads((Path('docs/reports')/p).read_text(encoding="utf-8-sig"))
A=load("AGC_KASSIM_REFERENCE_RUNS_20261217.json")
def index(case_name):
    rows=load(f"AGC_KASSIM_NATIVE_{case_name}_20261217.json")["cases"]
    if isinstance(rows, dict):
        rows=rows.values()
    return {x["effective"]["id"]:x for x in rows}
models={k:index(v) for k,v in (("fixed","FIXED"),("flow","FLOW"))}
def ah(T,RH): return 610.78*math.exp(17.2694*T/(T+237.3))*RH/100*2.16679/(T+273.15)
compare=[]
for a in A:
    id=a['id']
    k={"T":a["indoor_T"],"RH":a["indoor_RH"],"AH":ah(a["indoor_T"],a["indoor_RH"]),"flow":a["flow_boundary_m3_m2_h"],"transp":a["transp_gm2_h"],"gain":a["indoor_T"]-a["t"]}
    x={"id":id,"Kassim":k}
    for m,rs in models.items():
        src=rs[id]; b=src['tail_mean']
        x[m]={"T":b["t_air_C"],"RH":b["rh_pct"],"AH":b["ah_gm3"],"flow":b["vent_m3_m2_h"],
              "transp":b["plant_transpiration_g_m2_s_derived"]*3600,"gain":b["t_air_C"]-a["t"],
              "mass_T":b["mass_C"],"steady":src["steady"],"RH_clipped":b["RH_report_clipped"]}
    compare.append(x)
by_id={x["id"]:x for x in compare}
base=[x for x in compare if len(x["id"].split("_"))==2]
for x in base:
 print(x['id'],{m:[round(x[m][q],2) for q in ("T","RH","AH","flow","transp","gain")] for m in ('Kassim','fixed','flow')},x['fixed']['steady'],x['flow']['steady'])
for m in ("fixed","flow"):
 print("BIAS/MAE",m,{v:[round(mean([x[m][v]-x["Kassim"][v] for x in base]),2),round(mean([abs(x[m][v]-x["Kassim"][v]) for x in base]),2)] for v in ("T","RH","AH","flow","transp")})
 def main_stat(var):
  groups=defaultdict(list)
  for x in base: groups[x["id"].split("_")[0]].append(x)
  all_pairs=[(a,b) for group in groups.values() for i,a in enumerate(group) for b in group[i+1:]]
  return sum((a["Kassim"][var]-b["Kassim"][var])*(a[m][var]-b[m][var])>0 for a,b in all_pairs),len(all_pairs)
 print("matches",m,{v:main_stat(v) for v in ("T","RH","AH","flow","transp")})
delta=[]
for x in compare:
 if len(x["id"].split("_"))==2:continue
 name="_".join(x["id"].split("_")[:2]); y=by_id[name]
 vals={m:{v:x[m][v]-y[m][v] for v in ("T","RH","AH","flow","transp")} for m in ("Kassim","fixed","flow")}
 delta.append({"id":x["id"],"delta":vals})
 print(x["id"],{m:{v:round(z,2) for v,z in q.items()} for m,q in vals.items()})
(Path("docs/reports")/"AGC_KASSIM_PAIRED_TRENDS_20261217.json").write_text(json.dumps(dict(rows=compare, deltas=delta),indent=2)+"\n",encoding="utf-8")
