"""Rolling climate test. No fitting on the evaluated season. Run from project root."""
from pathlib import Path
import csv
import sys
from copy import deepcopy
from dataclasses import replace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.benchmark_four_editions import load_agc1, load_agc2, load_agc3, load_agc4
from greenhouse_digital_twin.physics.universal_microclimate import (
    UniversalMicroclimateSimulator, EDITION_HARDWARE_SPECS)
from greenhouse_digital_twin.physics.agc_time import slot
from greenhouse_digital_twin.crop.crop_models import create_crop_model

OUT = ROOT/'docs/reports/agc_progress'
LETTUCE = ROOT/'agc_editions_1_2_3/agc3_2022'
DATA = {
    'agc1': ('agc1_cucumber', 'cucumber', load_agc1),
    'agc2': ('agc2_cherry_tomato', 'cherry_tomato', load_agc2),
    'agc3_exp1': ('agc3_lettuce', 'lettuce', lambda **kw: load_agc3(LETTUCE/'1st Experiment/1st Experiment/TimeSeries_1stExperiment',**kw)),
    'agc3_exp2': ('agc3_lettuce', 'lettuce', lambda **kw: load_agc3(LETTUCE/'2nd Experiment/2nd Experiment/TimeSeries',**kw)),
    'agc4': ('agc4_dwarf_tomato', 'dwarf_tomato', load_agc4)
}
HOURS = (1,6,12,24,48)
WEATHER = ('t_out','rh_out','rad','par_out','wind','rain','heat_em')


def plan(history, future, oracle):
    # Only timestamp and optionally outdoor weather are read from the target period.
    assert len(history) == 288
    for j, target in enumerate(future):
        weather = {k:getattr(target,k) for k in WEATHER} if oracle else {}
        yield replace(history[j%288], ts=target.ts, density=history[-1].density, **weather)


def evaluate(rows, hw, crop):
    def simulator():
        return UniversalMicroclimateSimulator(EDITION_HARDWARE_SPECS[hw], create_crop_model(crop))
    # Ignore any season-wide screen/lighting VIP classification in the loader.
    # Repeat historical actuator positions, including during the state warm-up.
    rows = [replace(r,en_scr_sp=100*r.en_scr,blk_scr_sp=100*r.blk_scr,led_sp=100*r.led)
            for r in rows]
    ticks = [slot(r.ts) for r in rows]
    # Rotate local hour by 6 hours between forecast origins.
    origins = {i for i in range(287,len(rows)-576)
               if (ticks[i]-ticks[0]-288)%360 == 0 and ticks[i+576]-ticks[i-287]==863
               and not rows[i].imputed and not any(rows[i+h*12].imputed for h in HOURS)}
    snapshots = {}
    def capture(i, plant, mass, adj):
        if i in origins:
            snapshots[i] = deepcopy(plant), mass, adj
    simulator().run(rows, closed_loop=True, on_state=capture)
    for i in sorted(origins):
        hist, future = rows[i-287:i+1], rows[i+1:i+577]
        traces = {}
        for oracle in (False, True):
            trace = []
            simulator().run(list(plan(hist, future, oracle)), closed_loop=True,
                            initial=rows[i], age_steps=ticks[i]-ticks[0]+1,
                            resume=deepcopy(snapshots[i]), trace=trace)
            traces[oracle] = trace
        for h in HOURS:
            j = h*12-1
            yield (rows[i].ts,h,future[j].t_air,rows[i].t_air,hist[j%288].t_air,
                   traces[False][j][0],traces[True][j][0],future[j].rh_air,
                   traces[False][j][1], traces[True][j][1])


def main(key):
    hw,crop,load = DATA[key]
    OUT.mkdir(parents=True,exist_ok=True)
    with (OUT/f'rolling_{key}.csv').open('w',newline='') as fh:
        w=csv.writer(fh)
        w.writerow('team,origin,h,actual,persistence,previous_day,model,oracle_weather,rh,rh_model,rh_oracle'.split(','))
        data = load(causal=True) if key.startswith(("agc2","agc3")) else load()
        for team,(rows,_) in data.items():
            if 'ref' in team.lower():
                continue
            for values in evaluate(rows,hw,crop):
                w.writerow((team,*values))
            fh.flush()

if __name__=='__main__':
    for key in sys.argv[1:] or DATA:
        main(key)
