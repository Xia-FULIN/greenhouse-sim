"""Summarize replay and forecast errors. The historical audit CSV is read-only."""
import csv
import json
import math
import sys
from collections import defaultdict
from statistics import mean
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.agc_rolling import ROOT, OUT, DATA, HOURS
from greenhouse_digital_twin.physics.agc_time import slot


def write(name, rows):
    with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f, list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def replay():
    teams=[]
    summary=[]
    for key in DATA:
        stem = 'six_teams' if key=='agc4' else key
        d=json.loads((ROOT/f'docs/site/vendor/{stem}_full_cycle.json').read_bytes())['teams']
        assert len(d)==6
        group=[]
        for name,t in d.items():
            off=t['official_harvest']
            z=t['series'][-1]
            v=t['rmse_cl']
            y=off.get('yield_act',off.get('red_fw_pot'))
            cl=z['fw_pot_cl' if key=='agc4' else 'yield_cl']
            dec=z['fw_pot' if key=='agc4' else 'yield_m2']
            c=t['coverage']
            assert c['non_increasing']==0
            r=dict(dataset=key,team=name,T_dec=t['rmse_full']['t'],T_cl=v['t'],RH=v['rh'],
                   CO2=v['co2'],vent=v['lee_vent_rmse'],pipe=v['pipe_temp_rmse'],
                   actual=y,dec=dec,cl=cl,ape_dec=100*abs(dec/y-1),ape_cl=100*abs(cl/y-1),
                   heat_act=z['heat_act'],heat_cl=z['heat_cl'],missing=c['missing_steps'],
                   filled=c.get('filled_steps',0),max_gap_min=c['max_gap_minutes'],loo_ape=None)
            teams.append(r)
            if 'ref' not in name:
                group.append(r)
            else:
                reference=y
        assert len(group)==5
        # Fit one multiplicative yield correction on the other four non-Reference
        # compartments. Diagnostic only: inaccessible contemporaneous harvests.
        for r in group:
            scale=math.exp(mean(math.log(x['actual']/x['cl']) for x in group if x is not r))
            r['loo_ape']=abs(scale*r['cl']/r['actual']-1)*100
        metrics='T_dec T_cl RH CO2 vent pipe ape_dec ape_cl loo_ape'.split()
        result={k:round(mean(x[k] for x in group),3) for k in metrics}
        result['baseline']=round(mean(100*abs(reference/x['actual']-1) for x in group),3)
        result['heat_bias']=round(100*(sum(x['heat_cl'] for x in group)/sum(x['heat_act'] for x in group)-1),2) if 'agc3' not in key else None
        result['heat_wape']=round(100*sum(abs(x['heat_cl']-x['heat_act']) for x in group)/sum(x['heat_act'] for x in group),2) if 'agc3' not in key else None
        result['actual_top']=max(group,key=lambda x:x['actual'])['team']
        result['model_top']=max(group,key=lambda x:x['cl'])['team']
        summary.append(dict(dataset=key,**result))
    write('teams.csv',teams)
    write('summary.csv',summary)


def rolling():
    scores=[]
    for key in DATA:
        groups=defaultdict(list)
        with (OUT/f'rolling_{key}.csv').open() as f:
            for row in csv.DictReader(f):
                groups[row['team'],int(row['h'])].append(row)
        assert len(groups)==25
        for (team,h),rows in groups.items():
            errors=defaultdict(list)
            past=[]
            for r in rows:
                y=float(r['actual'])
                t=slot(r['origin'])
                # At most seven matured forecasts, using no still-pending outcomes.
                known=[e for due,e in past if due<=t][-7:]
                for k in ('persistence','previous_day','model','oracle_weather'):
                    errors[k].append(float(r[k])-y)
                residual=float(r['model'])-y
                errors['corrected'].append(residual-(mean(known) if known else 0))
                past.append((t+12*h,residual))
                for k in ('rh_model','rh_oracle'):
                    errors[k].append(float(r[k])-float(r['rh']))
            scores.append(dict(dataset=key,team=team,h=h,n=len(rows),
                               **{k:math.sqrt(mean(e*e for e in v)) for k,v in errors.items()}))
    write('rolling_teams.csv',scores)
    out=[]
    for key in [*DATA,'all']:
        for h in HOURS:
            g=[r for r in scores if r['h']==h and (key=='all' or r['dataset']==key)]
            out.append(dict(dataset=key,h=h,n=sum(x['n'] for x in g),
                            **{k:round(mean(x[k] for x in g),3) for k in list(g[0])[4:]}))
    write('rolling_summary.csv',out)


def sensitivity():
    result=[]
    for key in list(DATA)[:-1]:
        groups=defaultdict(list)
        with (OUT/f'sensitivity_{key}.csv').open() as f:
            for row in csv.DictReader(f):
                groups[row['variant']].append(row)
        assert len(groups)==(17 if 'agc3' in key else 15)
        for variant,g in groups.items():
            assert len(g)==5
            result.append(dict(dataset=key,variant=variant,
                               **{k:round(mean(float(r[k]) for r in g),3) for k in ('t','rh','co2','ape','yield_sim')}))
    write('sensitivity_summary.csv',result)


if __name__=='__main__':
    sensitivity()
    replay()
    rolling()
