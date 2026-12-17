"""AGC3 summer: same-hours independent KNMI weather timestamp check. Run from repo root."""
from pathlib import Path
from datetime import datetime,timedelta
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as E
from urllib.request import urlopen
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv,json,os,math
import numpy as np
BASE=datetime(1899,12,30)
DAY=288
NAMES=["temperature_C","rh_pp","solar_global_W_m2","wind_m_s","par_umol_m2_s","rain"]
ROOT=Path("agc_editions_1_2_3/agc3_2022/2nd Experiment/2nd Experiment")
URLS={
"team_embedded":"https://raw.githubusercontent.com/CEAOD/Data/181aed2a0969d0d6e7a5574efe07ae676f87e998/GH_Lettuce/Koidra.AGC2022.2/Koala/climate_data.csv",
"team_standalone":"https://raw.githubusercontent.com/CEAOD/Data/181aed2a0969d0d6e7a5574efe07ae676f87e998/GH_Lettuce/Koidra.AGC2022.2/weather.csv",
"station":"https://cdn.knmi.nl/knmi/map/page/klimatologie/gegevens/uurgegevens/uurgeg_344_2021-2030.zip"}
def read(u):
 with urlopen(u,timeout=15) as z:return z.read()
def v(x):
 try:return float(x)
 except (ValueError,TypeError):return math.nan
def tick(t):
 return round((datetime.fromisoformat(t)-BASE).total_seconds()/300)
def wall(x):
 return (BASE+timedelta(minutes=5*x)).isoformat(sep=" ",timespec="minutes")
def workbook():
 q={}
 raw=Counter()
 with ZipFile(ROOT/"Weather.xlsx") as z,z.open("xl/worksheets/sheet1.xml") as f:
  for _,r in E.iterparse(f,events=("end",)):
   if not r.tag.endswith("}row"):continue
   vals={}
   for c in r:
    k=c.get("r","").rstrip("0123456789")
    if k in "ABCDEHI" and c.get("t") not in ("s","str","inlineStr"):
     vals[k]=v(c.findtext("{*}v"))
   if math.isfinite(vals.get("A",math.nan)):
    t=vals["A"]*DAY; n=round(t)
    if abs(t-n)*300<=2:
     raw[n]+=1
     q[n]=[vals.get(k,math.nan) for k in "BCDEIH"]
   r.clear()
 return {n:y for n,y in q.items() if raw[n]==1},sum(x-1 for x in raw.values())
def team(b,embedded):
 q={}
 raw=Counter()
 for r in csv.DictReader(b.decode().splitlines()):
  t=r["timestamp"]; i=tick(t);raw[i]+=1
  q[i]=(t, [v(r[k]) for k in ("T_Out","rh_Out","rad_Out","airflow_Out","par_Out","rain" if embedded else "is_rain")])
 return {n:y for n,y in q.items() if raw[n]==1},sum(x-1 for x in raw.values())
def independent(b):
 res={}
 with ZipFile(BytesIO(b)) as z:
  for n in z.namelist():
   h=None
   for ln in z.read(n).decode("latin-1").splitlines():
    if ln.startswith("#") and "STN,YYYYMMDD,HH" in ln.replace(" ",""):
     h=[x.strip() for x in ln.strip("# ").split(",")]
    if not h or ln.startswith("#"):continue
    a=dict(zip(h,[x.strip() for x in ln.split(",")]))
    if not "20220528"<=a.get("YYYYMMDD","")<="20220615":continue
    dt=datetime.strptime(a["YYYYMMDD"],"%Y%m%d").isoformat(); t=tick(dt)+int(a["HH"])*12
    x=[v(a["T"])/10,v(a["U"]),v(a["Q"])*10000/3600,v(a["FH"])/10]
    if all(math.isfinite(y) for y in x):res[t]=x
 return res
def metrics(a,b):
 x=np.array(a,dtype=float);y=np.array(b,dtype=float)
 out={}
 for k,n in enumerate(NAMES[:x.shape[1]]):
  s,p=x[:,k],y[:,k]
  keep=np.isfinite(s)&np.isfinite(p);s=s[keep];p=p[keep]
  d=p-s
  out[n]={"n":len(d),"n_abs_delta_le_0p01":int(np.sum(np.abs(d)<=.01)),
          "mae":float(np.mean(abs(d))),"rmse":float(np.sqrt(np.mean(d*d))),
          "bias":float(np.mean(d)),"r":float(np.corrcoef(s,p)[0,1])}
 return out
def main():
 with ThreadPoolExecutor() as p: files=dict(zip(URLS,p.map(read,URLS.values())))
 w, nw=workbook(); e, ne=team(files["team_embedded"],True)
 s,ns=team(files["team_standalone"],False)
 n=independent(files["station"])
 def compare(src,shift, f=lambda t: True):
  pts=[(w[t-shift], row[1]) for t,row in sorted(src.items()) if t-shift in w and f(t)]
  return metrics(*zip(*pts))
 o={"sources":URLS,"assumptions":{
   "excel_grid":"strict nearest five-minute within 2 s; discard repeated slots; team source times ISO local-naive",
   "weather_candidate":"when reporting at time t use original official weather timestamp t-24h, without fitted shift; direction agrees with paired team file evidence",
   "knmi_independent":"Rotterdam Airport (344), hourly observations UTC, dates May 28–June15 inclusive (19 days), Q represents previous hourly integral, divide 0.36 for W/m²; compare common identical 12 expected slots per hour for both official variants. Outside T/RH minute samples averaged; KNMI reports hourly timestamp T/RH not identical averaging kernel. UTC and UTC+2 fixed hypotheses, sensitivity UTC+1 also shown. No lag search against KNMI.",
   "weather_high":"strong solar defined rich embedded radiation 350 W/m² inclusive, no model fit"
 }, "unique_5min_counts":{"official":len(w),"rich":len(e),"standalone":len(s),"official_repeated":nw,"rich_repeated":ne,"standalone_repeated":ns},
   "paired_raw":{"official_t_vs_embedded_t":compare(e,0),"official_t_minus_24h_vs_embedded_t":compare(e,DAY),
     "official_t_minus_24h_vs_embedded_t_strong":compare(e,DAY,lambda t:e[t][1][2]>=350),
     "official_t_minus_24h05_vs_standalone_t":compare(s,DAY+1)},
   "same_knmi_hour_comparison":{},"events":[]}
 for tz in (2,0,1):
  hs=[]; aa=[]; bb=[]; observed=[]
  for t,z in sorted(n.items()):
   u=t+tz*12
   try:
    past=[w[i-DAY][:4] for i in range(u-12,u)]
    present=[w[i][:4] for i in range(u-12,u)]
   except KeyError:continue
   if not np.all(np.isfinite(past)) or not np.all(np.isfinite(present)):continue
   aa.append(np.mean(present,axis=0))
   bb.append(np.mean(past,axis=0)); observed.append(z); hs.append(wall(t))
  o["same_knmi_hour_comparison"][f"UTC+{tz}"]={"n":len(observed),"first_utc_hour_end":hs[0],"last_utc_hour_end":hs[-1],"hour_ends_utc":hs,
      "official_t":metrics(observed,aa),"official_t_minus_24h":metrics(observed,bb)}
 for date in ["2022-06-01 17:55","2022-06-06 17:55"]:
  p=tick(date);o["events"].append({"greenhouse_ts":date,"standalone_ts":s[p][0],"rich_ts":e[p][0],
                  "official_date_original":wall(p),"official_date_used_shifted":wall(p-DAY),
                  "rich_row":e[p][1],"standalone_row":s[p][1],"official_same_time":w[p],"official_prev_day":w[p-DAY]})
 def present(d):return {k:(v["n"],round(v["mae"],3),round(v["r"],4),v["n_abs_delta_le_0p01"]) for k,v in d.items()}
 print("coverage",o["unique_5min_counts"],flush=True)
 for k,d in o["paired_raw"].items():print(k,present(d),flush=True)
 for k,d in o["same_knmi_hour_comparison"].items():
  print(k,"same-supported",d["n"],d["first_utc_hour_end"],d["last_utc_hour_end"], "original",present(d["official_t"]), "shifted",present(d["official_t_minus_24h"]),flush=True)
 print("events",o["events"],flush=True)
 (Path(os.environ["TEMP"])/"agc3_weather_alignment_audit.json").write_text(json.dumps(o,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
if __name__=="__main__":
 main()

