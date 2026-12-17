"""AGC1 historical dose reconstruction. Never use same-day totals for forecasting."""
from collections import defaultdict
import csv
from dataclasses import replace
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from greenhouse_digital_twin.physics.agc_time import slot

# AGC1 ReadMe, ResourceConsumption CO2_dosage: 0.0128 kg/(m² hour)
MAX_STEP=0.0128/12


def reconstruct(rows,daily):
    """Prefer lit hours, then distribute any remainder over available dark hours."""
    groups=defaultdict(list)
    for i,r in enumerate(rows):
        if not r.imputed:
            groups[slot(r.ts)//288].append(i)
    out=list(rows)
    for day,indices in groups.items():
        remaining=max(0.0,daily.get(day,0.0))
        lit=[i for i in indices if rows[i].rad>20 or rows[i].led>0.05]
        dark=[i for i in indices if rows[i].rad<=20 and rows[i].led<=0.05]
        for subset in (lit,dark):
            if not subset:
                continue
            amount=min(MAX_STEP,remaining/len(subset))
            for i in subset:
                out[i]=replace(rows[i],co2_dose=amount)
            remaining=max(0.0,remaining-amount*len(subset))
    return out


def daily_totals(team):
    path=Path(__file__).resolve().parents[1]/'agc_editions_1_2_3/agc1_2018/extracted'/team/'ResourceCalculations.csv'
    with path.open(encoding='utf-8-sig') as f:
        return {int(float(r['time'])):max(0.,float(r['CO2_dosage'])) for r in csv.DictReader(f)}


if __name__=='__main__':
    from tools.agc_sensitivity import fitted, OUT, DATA, _sim_core
    hw,crop,load=DATA['agc1']
    args=fitted('agc1')
    with (OUT/'dose_agc1.csv').open('w',newline='') as fh:
        w=csv.writer(fh)
        w.writerow('team,total,allocated,co2_rmse,yield_sim,yield_actual,ape'.split(','))
        for team,(rows,y) in load().items():
            daily=daily_totals(team)
            scenario=reconstruct(rows,daily)
            r,_,_,pred=_sim_core(scenario,hw,crop,*args,True,True,None,False)
            w.writerow([team,sum(daily.values()),sum(x.co2_dose for x in scenario),r['co2'],pred,y,100*abs(pred/y-1)])
