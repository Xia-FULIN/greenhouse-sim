"""Paired AGC3 summer density sensitivity; research only, no calibration."""
from dataclasses import replace
from datetime import date
from pathlib import Path
from statistics import mean
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from greenhouse_digital_twin.crop.crop_models import LettuceCropModel
from greenhouse_digital_twin.physics.universal_microclimate import (
    UniversalMicroclimateSimulator, EDITION_HARDWARE_SPECS,
)
from tools.agc_lettuce_transfer_candidate import load_plot, simulate, START_DENSITY_PRIOR
from tools.benchmark_four_editions import load_agc3
from tools.build_four_editions_web_data import _sim_core, MicroclimateParams, IISIParams
from tools.agc3_weather_timing_gate import RELEASE, SUMMER, SUMMER_V1_SHA256, WeatherTimingError, load_agc3_weather

PATH = ROOT / 'agc_editions_1_2_3/agc3_2022/2nd Experiment/2nd Experiment/TimeSeries'
PLANTING = '2022-05-03'
HW = EDITION_HARDWARE_SPECS['agc3_lettuce']

def from_trace(trace):
    dry, fraction = simulate(trace, LettuceCropModel().k_yield)
    return dry / fraction

def coupled(rows):
    return UniversalMicroclimateSimulator(HW, LettuceCropModel()).run(rows)['yield_sim']

def main():
    plots = {p.parent.name: load_plot(p, 'summer', False)
             for p in sorted(PATH.glob('*/GreenhouseClimate.xlsx'))}
    baseline = load_agc3(PATH)
    artifact=json.loads((ROOT/'docs/site/vendor/agc3_exp2_full_cycle.json').read_text(encoding='utf-8'))
    meta=artifact['meta']
    weather_book=PATH/'Weather.xlsx'
    if not weather_book.is_file(): weather_book=PATH.parent/'Weather.xlsx'
    aligned=load_agc3_weather(weather_book,campaign=SUMMER,release_doi=RELEASE).aligned(expected_sha256=SUMMER_V1_SHA256)
    def weather_at(ts):
        try:
            return aligned.get(ts)
        except WeatherTimingError:
            return None  # Preserve legacy comparison; do not mislabel raw rows as aligned.
    def released(rows):
        return _sim_core(rows, 'agc3_lettuce', 'lettuce', MicroclimateParams(**meta['micro']),
                IISIParams(**meta['iisi']), meta['k_tr'], meta['k_yield'],
                True, False, None, False)[3]
    ref = sorted(plots['reference'].end.density.items())
    def schedule(day, changes):
        return next((v for d,v in reversed(changes) if d<=day), START_DENSITY_PRIOR)
    evidence = {}
    for team,p in plots.items():
        rows,_ = baseline[team]
        records = sorted(p.end.density.items())
        changes = [(d,v) for i,(d,v) in enumerate(records) if i==0 or records[i-1][1] != v]
        matched = [r for r in rows if PLANTING <= r.ts[:10] < p.end.harvest.isoformat()]
        corrected = [replace(r,**at.fields()) if (at:=weather_at(r.ts)) is not None else r for r in rows]
        dates_before = [r for r in corrected if r.ts[:10] < PLANTING]
        before_harvest = [r for r in corrected if r.ts[:10] < p.end.harvest.isoformat()]
        planted = [r for r in corrected if r.ts[:10] >= PLANTING]
        strict_corrected = [r for r in before_harvest if r.ts[:10] >= PLANTING]
        published_end = artifact['teams'][team]['series'][-1]['yield_m2'] if 'series' in artifact['teams'][team] else None
        matches_tail = [r for r in matched if r.ts[:10] >= changes[0][0].isoformat()]
        refdens = schedule(p.end.harvest,ref)
        final = schedule(p.end.harvest,changes)
        trace = p.trace
        mean_density=mean(s[4] for s in trace)
        observed={
            'actual_schedule':from_trace(trace),
            'fixed_25':from_trace([(*s[:4],25.,s[5]) for s in trace]),
            'fixed_terminal':from_trace([(*s[:4],final,s[5]) for s in trace]),
            'fixed_mean':from_trace([(*s[:4],mean_density,s[5]) for s in trace]),
        }
        # Matched coupled runs use identical driver rows, with only density different.
        def with_schedule(sched):
            return [replace(r,density=schedule(date.fromisoformat(r.ts[:10]),sched)) for r in matched]
        climate = {
            'actual_schedule':coupled(with_schedule(changes)),
            'fixed_25':coupled([replace(r,density=25.) for r in matched]),
            'reference_schedule':coupled(with_schedule(ref)),
        }
        configured = {
            'full_legacy_bounds':released(corrected),
            'transplant_through_harvest_day':released(planted),
            'preplant_through_day_before_harvest':released(before_harvest),
            'transplant_through_day_before_harvest':released(strict_corrected),
            'strict_fixed_25':released([replace(r,density=25.) for r in strict_corrected]),
            'strict_reference_schedule':released([replace(r,density=schedule(date.fromisoformat(r.ts[:10]),ref)) for r in strict_corrected]),
        }
        evidence[team]={
            'harvest':p.end.harvest.isoformat(),'n_sample':p.end.fresh_n,
            'fresh_g_head':p.end.fresh,'initial_prior_steps':p.density_prior_rows,
            'measured_steps':len(trace),'recorded_density':[(d.isoformat(), v) for d,v in changes],
            'physical_density_at_harvest':final,'trace_mean_density':mean_density,
            'conditional_fresh_kg_m2_cropped_at_actual_terminal_density': {
                k: v * final / 1000. for k,v in {'actual':p.end.fresh,**observed}.items()
            },
            'conditional_observed_drivers_g_head':observed,
            'coupled_same_rows_g_head':climate,
            'web_artifact_endpoint_g_head':published_end,
            'release_config_held_fixed_g_head':configured,
            'preplant_rows':len(dates_before),
            'unmatched_weather_rows':sum(weather_at(r.ts) is None for r in rows),
            'legacy_full_g_head':coupled(rows),'legacy_first':rows[0].ts,'legacy_last':rows[-1].ts,
            'legacy_density_mismatch_observed_schedule':sum(r.density!=schedule(date.fromisoformat(r.ts[:10]),changes) for r in matched),
            'legacy_density_mismatch_after_first_record':sum(r.density!=schedule(date.fromisoformat(r.ts[:10]),changes) for r in matches_tail),
        }
        print(team, evidence[team], flush=True)
    pool=[x for t,x in evidence.items() if t not in ('reference','monday-lettuce')]
    assert len(pool)==4
    errors={group:{k:mean(abs(x[group][k]-x['fresh_g_head']) for x in pool)
                   for k in pool[0][group]} for group in ('conditional_observed_drivers_g_head','coupled_same_rows_g_head','release_config_held_fixed_g_head')}
    print('MAE',errors)
    (ROOT/'docs/reports/AGC3_DENSITY_YIELD_AUDIT_20261217.json').write_text(
        json.dumps({'paired_nonref_n':len(pool),'MAE':errors,'teams':evidence},indent=2)+'\n',encoding='utf-8')

if __name__ == '__main__':
    main()
