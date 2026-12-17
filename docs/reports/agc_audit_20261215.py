import csv,json,math,statistics as s
from pathlib import Path
root=Path(__file__).resolve().parents[2]
out=[]
for f in sorted((root/'docs/site/vendor').glob('*full_cycle.json')):
 assert f.read_bytes()==(root.parent/'greenhouse-sim-pages/vendor'/f.name).read_bytes()
 d=json.loads(f.read_bytes())['teams']
 group=[]
 for name,t in d.items():
  a=t['official_harvest'];z=t['series'][-1];v=t['rmse_cl'];u=t['rmse_full']
  y=a.get('yield_act',a.get('red_fw_pot'));sim=z['fw_pot' if 'red_fw_pot' in a else 'yield_m2'];cl=z['fw_pot_cl' if 'red_fw_pot' in a else 'yield_cl']
  err=sorted(abs(x['t_act']-x['t_cl']) for x in t['series'])
  r=dict(dataset=f.stem,team=name,T_dec=u['t'],T_cl=v['t'],RH_cl=v['rh'],CO2_cl=v['co2'],vent_cl=v['lee_vent_rmse'],pipe_cl=v['pipe_temp_rmse'],p95_T=err[math.ceil(.95*len(err))-1],actual=y,dec=sim,cl=cl,ape_dec=100*abs(sim/y-1),ape_cl=100*abs(cl/y-1),heat_act=z['heat_act'],heat_cl=z['heat_cl'])
  out.append(r)
  if 'ref' in name:ref=r
  else:group.append(r)
 print(f.stem,'ref',ref['T_dec'],ref['T_cl'],round(ref['ape_dec'],1),'means',[(k,round(s.mean(x[k] for x in group),2)) for k in list(r)[2:]])
 print('best',*[max(group,key=lambda x:x[k])['team'] for k in ('actual','dec','cl')],'baseline',round(s.mean(abs(ref['actual']/x['actual']-1)*100 for x in group),2),'heat bias%',round(100*(sum(x['heat_cl'] for x in group)/sum(x['heat_act'] for x in group)-1),2))
 print([(x['team'],x['T_cl'],x['actual'],x['cl'],round(x['ape_cl'],1)) for x in group])
with open(Path(__file__).with_suffix('.csv'),'w',newline='',encoding='utf-8-sig') as fh:
 w=csv.DictWriter(fh,list(out[0]));w.writeheader();w.writerows(out)
