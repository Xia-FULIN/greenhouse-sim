"""Audit whether the AGC3 Summer rail channel evidences active cooling.

Production sources unchanged. The signed measured-rail arm is an intentionally
generous, physically unconfirmed sensitivity, not a recommendation or an energy observation.
"""
import argparse
from collections import defaultdict
from pathlib import Path
from statistics import mean, median
import json
import math
import types

import tools.agc3_night_pipe_candidate as n
from tools import benchmark_four_editions as loader

ARCH=n.ROOT/'docs/reports/AGC3_NIGHT_PIPE_AGC3_EXP2_20261217.json'

def describe(pairs):
    g=lambda x: round(x,3)
    d=[p[0]-p[1] for p in pairs]
    cold=[p for p in pairs if p[0]-p[1]<-1]
    runs=[]
    for p in cold:
        if not runs or runs[-1][-1][3]+1!=p[3]:runs.append([])
        runs[-1].append(p)
    out={'n':len(pairs),'tp_mean':g(mean(p[0] for p in pairs)),'tp_min':g(min(p[0] for p in pairs)),
         'tp_median':g(median(p[0] for p in pairs)),'tp_max':g(max(p[0] for p in pairs)),
         'delta_median':g(median(d)),'tp_lower_e1_pct':g(100*len(cold)/len(pairs)),
         'tp_under15_pct':g(100*mean(p[0]<=15 for p in pairs)),
         'tp_above_air_e1_pct':g(100*mean(x>1 for x in d)),
         'tp_lower_e1_delta_median':g(median(p[0]-p[1] for p in cold)) if cold else None,
         'tp_lower_e1_longest_run_hours':round(max(map(len,runs), default=0)/12,2),
         'net_pipe_vip_median':g(median(p[2] for p in pairs if p[2] is not None)),
         'min_vip_gt_air_pct':g(100*mean(p[2]>p[1] for p in pairs if p[2] is not None)),
         'lower_e1_with_min_vip_ge_air_pct':g(100*mean(p[2]>=p[1] for p in cold if p[2] is not None)) if any(p[2] is not None for p in cold) else None,
         'rail_follows_air_corr':g(correlation([p[0] for p in pairs],[p[1] for p in pairs])),
         'rail_follows_corrected_outdoor_corr':g(correlation([p[0] for p in pairs],[p[5] for p in pairs]))}
    if cold:
        s=max(runs,key=len)
        out['longest_lower_episode']={'from':n.wall(s[0][3]),'to':n.wall(s[-1][3]),
            'rail_min_max_C':[min(p[0] for p in s),max(p[0] for p in s)],
            'air_min_max_C':[min(p[1] for p in s),max(p[1] for p in s)],
            'minimum_sp_min_max_C':[min(p[2] for p in s if p[2] is not None),max(p[2] for p in s if p[2] is not None)]}
    return out

def correlation(a,b):
    ma,mb=mean(a),mean(b)
    x,y=[z-ma for z in a],[z-mb for z in b]
    return sum(v*w for v,w in zip(x,y))/max(1.e-15, math.sqrt(sum(v*v for v in x)*sum(w*w for w in y)))

def raw_cold_stats(alt,cut):
    out={}
    for d in sorted(n.WEATHER_WORKBOOKS[n.SUMMER].parent.joinpath("TimeSeries").iterdir()):
        if not d.is_dir(): continue
        lookup={ts:loader._f(row.get("net_pipe_vip")) for ts,row in
                loader.agc3_grid_rows(loader._read_xlsx_dicts(d/'GreenhouseControls.xlsx'),align=True)}
        valid=[]; observed=[]
        for ts,row in loader.agc3_grid_rows(loader._read_xlsx_dicts(d/'GreenhouseClimate.xlsx'),align=True):
            tick=n.slot(ts)
            tp,ta=loader._f(row.get("Tpipe")),loader._f(row.get("Tair"))
            weather=alt.get(ts)
            if weather is not None and ta is not None and 8<=ta<=38:
                observed.append((tick,tp))
            if weather is not None and tp is not None and ta is not None and 8<=tp<=80 and 8<=ta<=38:
                valid.append((tp,ta,lookup.get(ts),tick,weather.fields()["rad"],weather.fields()["t_out"]))
        if not valid: continue
        def raw_bins(items):
            return {'n':len(items),'rail_missing':sum(tp is None for _,tp in items),
                    'rail_zero':sum(tp==0 for _,tp in items),
                    'rail_nonzero_under_8C':sum(tp is not None and tp!=0 and tp<8 for _,tp in items),
                    'rail_8_to_80C':sum(tp is not None and 8<=tp<=80 for _,tp in items),
                    'rail_gt80C':sum(tp is not None and tp>80 for _,tp in items)}
        low=[(tick,tp) for tick,tp in observed if tick>=cut and tp is not None and tp!=0 and tp<8]
        obs_by_tick=dict(observed)
        def transition(tick):
            near=[obs_by_tick.get(tick+i) for i in range(-3,4) if i]
            return 0 in near, any(x is not None and 8<=x<=80 for x in near)
        out[d.name]={'all':describe(valid),'raw_all_bins':raw_bins(observed),
                     'raw_late_bins':raw_bins([p for p in observed if p[0]>=cut]),
                     'raw_late_nonzero_under_8C':{'n':len(low),'min':min((x for _,x in low),default=None),
                         'max':max((x for _,x in low),default=None),
                         'within_15m_of_zero':sum(transition(t)[0] for t,_ in low),
                         'within_15m_of_plausible':sum(transition(t)[1] for t,_ in low),
                         'within_15m_of_both':sum(all(transition(t)) for t,_ in low)}}
        print(d.name,"raw_bins",out[d.name]['raw_all_bins'],out[d.name]['raw_late_bins'],flush=True)
        for tag,vals in [('late',[p for p in valid if p[3]>=cut]),
                         ('late_bright',[p for p in valid if p[3]>=cut and p[4]>=350.]),
                         ('late_dark',[p for p in valid if p[3]>=cut and p[4]<5.])]:
            if vals:out[d.name][tag]=describe(vals)
        print(d.name,out[d.name].get('late'),flush=True)
    return out

def signed_measured_candidate():
    # Reuse exactly the prior replay/diagnostic wiring, but switch only the rail
    # transfer assumption. Temperatures that look missing retain baseline code.
    text=Path(n.__file__).read_text(encoding='utf-8')
    base='''                T_pipe_eff = tp
                q_low = p.k_pipe_low * max(0.0, T_pipe_eff - T)
            else:
                T_pipe_eff, q_low = pipe_exchange(T_pipe_eff, T, p.k_pipe_low, 1500.0, dt_s)'''
    alternate='''                T_pipe_eff = tp
                q_low = p.k_pipe_low * ((T_pipe_eff - T) if tp <= 80.0 else max(0.0, T_pipe_eff - T))
            elif 8.0 <= tp <= 15.0:
                T_pipe_eff = tp
                q_low = p.k_pipe_low * (T_pipe_eff - T)
            else:
                T_pipe_eff = T + (T_pipe_eff - T) * math.exp(-dt_s / 1500.0)
                q_low = p.k_pipe_low * max(0.0, T_pipe_eff - T)'''
    assert text.count(base)==1
    m=types.ModuleType('research_signed_rail')
    m.__file__=str(Path(__file__))
    exec(compile(text.replace(base,alternate), str(Path(n.__file__)), 'exec'),m.__dict__)
    return m.clone(True)[0]

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--raw-only',action='store_true')
    p.add_argument('--output',type=Path,required=True)
    o=p.parse_args()
    a=json.loads(ARCH.read_text(encoding='utf-8-sig'))
    cfg=a['campaigns'][n.SUMMER]['weather_alignment']
    replay_options=argparse.Namespace(release_doi=cfg['release_doi_asserted'],expected_weather_sha256=cfg['source_sha256'],
        alignment_reference=n.ROOT/"docs/reports/AGC3_WEATHER_CALENDAR_REPLAY_20261217.json")
    _,alt=n.weather_gate(n.SUMMER,replay_options)
    raw=raw_cold_stats(alt,a['campaigns'][n.SUMMER]['cut'])
    doc={'support':'Official WUR v1 summer five-minute data only; plausible 8–80°C rail; heat/cooling power and fluid flow are unobserved',
         'raw_per_team':raw}
    if not o.raw_only:
        result=n.assess(n.SUMMER,replay_options,{'base':n.clone(False)[0],'candidate':signed_measured_candidate()})
        doc['forced_signed_rail_sensitivity']=result
        doc['assumption']='Treat each plausible recorded rail temperature as an imposed circulating fluid/surface source and permit k_pipe_low*(Tpipe−T_air) at the same archived k, including sustained cooling; assumption has no flow evidence. Preserve original behavior on invalid low values.'
    o.output.write_text(json.dumps(doc,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':main()


