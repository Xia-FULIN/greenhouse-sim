"""Out-of-season replay and local sensitivity with the saved Reference fits."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import csv
import json
from dataclasses import replace
from tools.agc_daily_dose import reconstruct, daily_totals
from tools.agc_rolling import DATA, OUT, ROOT
from tools.build_four_editions_web_data import _sim_core, MicroclimateParams, IISIParams


def fitted(key):
    meta=json.loads((ROOT/f'docs/site/vendor/{key}_full_cycle.json').read_bytes())['meta']
    return MicroclimateParams(**meta['micro']), IISIParams(**meta['iisi']), meta['k_tr'], meta['k_yield']


def run(key):
    hw,crop,load=DATA[key]
    p,ip,tr,ky=fitted(key)
    variants={'own':(p,ip,tr,ky)}
    if crop=='lettuce':
        alt=fitted('agc3_exp2' if key.endswith('1') else 'agc3_exp1')
        variants.update(transfer=alt, yield_only=(p,ip,tr,alt[3]))
    for sign in (-1,1):
        scale=1+0.10*sign
        for name in ('tau_sol','k_vent','k_pipe_low','u_cov','cap_th'):
            variants[f'{name}_{sign}']=(replace(p,**{name:getattr(p,name)*scale}),ip,tr,ky)
        variants[f'tr_{sign}']=(p,ip,tr*scale,ky)
        variants[f'yield_{sign}']=(p,ip,tr,ky*scale)
    with (OUT/f'sensitivity_{key}.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow('team,variant,t,rh,co2,yield_sim,yield_act,ape'.split(','))
        for name,(rows,y) in load().items():
            if 'ref' in name.lower():
                continue
            if key=="agc1":
                rows=reconstruct(rows,daily_totals(name))
            for tag,params in variants.items():
                r,_,_,pred=_sim_core(rows,hw,crop,*params,True,True,None,False)
                w.writerow([name,tag,r['t'],r['rh'],r['co2'],pred,y,abs(pred/y-1)*100])
            f.flush()


if __name__=='__main__':
    for key in sys.argv[1:] or list(DATA)[:-1]:
        run(key)
