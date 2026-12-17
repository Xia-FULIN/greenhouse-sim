from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
print("AGC3: 0 winter, 1 summer. Closed loop flag, T, RH, yield MAPE, yield bias %")
import tools.build_four_editions_web_data as b
if hasattr(__import__("tools.benchmark_four_editions",fromlist=["agc2_interval_dose"]),"agc2_interval_dose"):
    raise SystemExit("Historical pre-fix experiment only. Use tools/agc_sensitivity.py with current data.")
from statistics import mean
from dataclasses import replace
root=b.ROOT/'agc_editions_1_2_3/agc3_2022'
data=[b.load_agc3(root/p) for p in ['1st Experiment/1st Experiment/TimeSeries_1stExperiment','2nd Experiment/2nd Experiment/TimeSeries']]
keys=['agc3_lettuce','lettuce']
cal=[]
for d in data:
 ref=next(k for k in d if 'ref' in k.lower())
 p=b.calibrate_edition_on_reference(*d[ref],*keys,True)
 print(p)
 cal.append(p)
for i,d in enumerate(data):
 for mode in ['own','transfer','yield_only','transfer_local_tau']:
  p=cal[i];q=cal[1-i]
  args={'own':p,'transfer':q,'yield_only':(*p[:3],q[3]),'transfer_local_tau':(replace(q[0],tau_sol=p[0].tau_sol),*q[1:])}[mode]
  for cl in [False,True]:
   vals=[]
   for name,(rows,y) in d.items():
    if 'ref' in name.lower():continue
    r,_,_,pred=b._sim_core(rows,*keys,*args,True,cl,None,False)
    vals.append([r['t'],r['rh'],abs(pred/y-1)*100,(pred/y-1)*100])
   print(i,mode,cl,[round(mean(v),3) for v in zip(*vals)])
import tools.build_four_editions_web_data as b
import csv,math
d=b.load_agc2()
keys=['agc2_cherry_tomato','cherry_tomato']
for name,(rows,y) in d.items():
 p=b.ROOT/'agc_editions_1_2_3/agc2_2019/extracted'/name
 total=sum(float(r['CO2_cons']) for r in csv.DictReader(open(p/'Resources.csv')) if math.isfinite(float(r['CO2_cons'])))
 print(name,total,sum(r.co2_dose for r in rows)/12)
ref=next(k for k in d if 'ref' in k.lower())
args=b.calibrate_edition_on_reference(*d[ref],*keys,True)
for name,(rows,y) in d.items():
 for k in [1,12]:
  if k>1:
   for r in rows:object.__setattr__(r,'co2_dose',r.co2_dose/k)
  a,_,_,v=b._sim_core(rows,*keys,*args,True,True,None,False)
  print(name,k,a,round(100*(v/y-1),2))

