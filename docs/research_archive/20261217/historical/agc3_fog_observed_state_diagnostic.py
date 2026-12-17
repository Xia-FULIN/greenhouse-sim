"""Outcome-only proxy check; indoor measurements are not fed to any forecast."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as E
import json,os,sys
from statistics import mean
sys.path.insert(0,str(Path.cwd()))
from greenhouse_digital_twin.physics.universal_microclimate import _abs_hum as ah
root=Path("agc_editions_1_2_3/agc3_2022/2nd Experiment/2nd Experiment/TimeSeries")
j=json.loads((Path(os.environ["TEMP"])/"agc3_moisture_budget.json").read_text())
rows=[p for p in j["per_origin"] if p["campaign"]=="agc3_exp2"]
def raw(path,keys,slots):
    out={}
    with ZipFile(path) as z,z.open("xl/worksheets/sheet1.xml") as f:
        for _,r in E.iterparse(f,events=("end",)):
            if not r.tag.endswith("}row"):continue
            vals={}
            for x in r:
                col=x.get("r","").rstrip("0123456789")
                v=x.findtext("{*}v")
                if col in ("A",*keys) and v is not None and x.get("t") not in ("s","str","inlineStr"):
                    try:vals[col]=float(v)
                    except ValueError:pass
            if "A" in vals and all(k in vals for k in keys):
                rank=vals["A"]*288
                t=round(rank)
                if t in slots and abs(rank-t)*300<2:
                    out[t]=[vals[k] for k in keys]
            r.clear()
    return out
def fog(hd,dx):
    if dx<=.5:return 0.
    return min(.0611,.011*max(0.,hd-(max(4.5,min(7.,dx))+2.5)))*300
estimate=[]
for team in sorted({p["team"] for p in rows}):
    rs=[p for p in rows if p["team"]==team]
    slots={t for p in rs for t in range(p["target"]-12,p["target"]+1)}
    c=raw(root/team/"GreenhouseClimate.xlsx","BCE",slots)
    d=raw(root/team/"GreenhouseControls.xlsx","C",slots)
    for p in rs:
        target=p["target"]; wind=p["aligned_rad"]
        a=[];b=[]
        for y in range(target-11,target+1):
            if y-1 not in c or y not in d:continue
            t,rh,hd=c[y-1]
            dx=d[y][0]
            a.append(fog(max(0,ah(t,100)-ah(t,rh)),dx))
            b.append(fog(hd,dx))
        if len(a)==12:
            estimate.append(dict(team=team,origin=p["origin"],target=target,aligned_rad=wind,
                         modeled=p["base_budget_last_hour"]["fog"],from_indoor_actual=sum(a),
                         from_reported_hd=sum(b),diagnostic_active=sum(v>0 for v in a)))
for l,f in [("all",lambda p:True),("bright",lambda p:p["aligned_rad"]>=350),("dark",lambda p:p["aligned_rad"]<5)]:
    p=[r for r in estimate if f(r)]
    print(l,len(p),{k:(round(mean(r[k] for r in p),3),sum(r[k]>0 for r in p))
                    for k in ("modeled","from_indoor_actual","from_reported_hd","diagnostic_active")})
(Path(os.environ["TEMP"])/"agc3_fog_observed_state_diagnostic.json").write_text(
  json.dumps({"warning":"Uses true historical indoor states only for diagnostic of simulated demand; no actual fog observed","data":estimate},indent=2)+"\n")

