from datetime import datetime,timedelta
from math import sqrt
from statistics import mean
from pathlib import Path
import json,os
TMP=Path(os.environ["TEMP"])
out={}
vars_=("T_C","RH_pp","AH_g_m3","CO2_ppm","AH_from_display_RH")
d0=datetime(1899,12,30)
def at(row):return d0+timedelta(minutes=5*row["target_slot"])
def report(r):
    return {"n":len(r),**{
        m:{k:{"RMSE":sqrt(mean(x*x for x in errors)),"bias":mean(errors)}
           for i,k in enumerate(vars_)
           if (errors:=[p[m][i]-p["actual"][i] for p in r if len(p[m])>i and len(p["actual"])>i
                       and p[m][i] is not None and p["actual"][i] is not None
                       and (i!=3 or 250<=p["actual"][i]<=1800)])}
        for m in ("base","candidate")
    }}
for ff in sorted(TMP.glob("agc-measured-unified-*-24h.json")):
    r=json.loads(ff.read_text(encoding="utf-8-sig"))
    case=r[0]["campaign"]
    # Same-day weather and control signals are shared across compartments.
    stats={
        tag:report(data) for tag,test in {
            "all":lambda x:True,"sun":lambda x:x["target_rad"]>=350,"dark":lambda x:x["target_rad"]<5,
            "skip_2022_06_06":lambda x:at(x).date().isoformat()!="2022-06-06",
            "skip_2022_06_01_and_06_06":lambda x:at(x).date().isoformat() not in ("2022-06-01","2022-06-06"),
        }.items() if (data:=[x for x in r if test(x)])
    }
    out[case]=stats
    print(case)
    for tag,d in stats.items():
        print(tag,d["n"], {m:[round(x["RMSE"],3) for x in d[m].values()] for m in ("base","candidate")})
    if case=="agc3_exp2":
        for x in r:
            if at(x)==datetime(2022,6,6,17,55):
                print("June 6 17:55",x["team"],x["actual"][0],x["base"][0],x["candidate"][0])
(Path("docs/reports")/"AGC_MEASURED_REPLAY_PAIRED_20261217.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf8")
