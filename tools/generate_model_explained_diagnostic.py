"""Generate a labelled, synthetic 15-minute illustration using the current V2 core.

No calibration, promotion, controller activation or protected-input changes.
"""
from __future__ import annotations
import hashlib
import json
import math
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from experiments.run_v2_p1_integrated_timestep_convergence import _state_and_runtime, WEATHER
from greenhouse_digital_twin.core.v2_runtime import V2InputEvent
from greenhouse_digital_twin.climate.psychrometrics import relative_humidity_from_ratio
from greenhouse_digital_twin._immutable import thaw_json_value

OUT = ROOT/'docs/site/model-explained/data/synthetic_process.json'

def numeric_state(state):
    values = {}
    def walk(obj,path='state'):
        if isinstance(obj,dict):
            for key,val in obj.items():
                if key!='diagnostics':walk(val,path+'.'+key)
        elif isinstance(obj,(int,float)) and not isinstance(obj,bool):values[path]=obj
    walk(state.to_dict())
    return values

def record(state, elapsed, result=None):
    dry = state.dry_air_mass_by_node_kg_m2['indoor_air']
    w = state.air_water_mass_by_node_kg_m2['indoor_air']/dry
    capacity = state.inventories.co2_capacity_kg_m2_ppm / math.fsum(state.dry_air_mass_by_node_kg_m2.values())*dry
    obj = dict(elapsed_s=elapsed,timestamp=state.timestamp.isoformat(),
        temperature=dict(state.thermal_node_temperatures_c), humidity_ratio=w,
        rh_pct=relative_humidity_from_ratio(state.air_temperature_c,w),
        co2_ppm=state.co2_mass_by_node_kg_m2['indoor_air']/capacity,
        root_water_kg_m2=state.inventories.root_zone_water_mass_kg_m2,lai=state.canopy_lai,
        pools={name:getattr(state, 'crop_carbohydrate_'+name+'_mg_m2') for name in ('buffer','fruit','leaf','stem')},
        mean_diagnostics={}, mean_edges=[], resources=[])
    if result is None:return obj
    totals=defaultdict(float)
    edges=defaultdict(float)
    duration=sum(result.substep_durations_s)
    for dt,bundle,advance in zip(result.substep_durations_s,result.substep_flux_bundles,result.substep_results):
        for k,v in bundle.diagnostics.items():
            if isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v):totals[k]+=dt*v
        for entry in advance.flux_ledger.entries:
            key=(entry['category'],entry['source_node'],entry['target_node'],entry['unit'],entry.get('mechanism_id',''))
            edges[key]+=dt*float(entry['value'])
    obj['mean_diagnostics']={k:v/duration for k,v in totals.items()}
    obj['mean_edges']=[dict(category=k[0],source=k[1],target=k[2],unit=k[3],mechanism=k[4],value=v/duration) for k,v in edges.items()]
    obj['resources']=[r.to_dict() for r in result.resource_ledger_totals]
    return obj

def main():
    state,topology,runtime,actuators=_state_and_runtime(1.0)
    initial=state
    records=[record(state,0)]
    snapshot=None
    first=None
    for elapsed in range(60,901,60):
        end=initial.timestamp+timedelta(seconds=elapsed)
        if snapshot is None:
            result=runtime.step_interval(state,end,events=(V2InputEvent(state.timestamp,disturbances=WEATHER),),realized_actuators=actuators)
            first=result
        else:
            result=runtime.resume(snapshot,end)
        state=result.state
        records.append(record(state,elapsed,result))
        snapshot=runtime.checkpoint(result)
    independent=runtime.step_interval(initial,initial.timestamp+timedelta(seconds=120),
        events=(V2InputEvent(initial.timestamp,disturbances=WEATHER),),realized_actuators=actuators)
    resumed=runtime.resume(runtime.checkpoint(first),initial.timestamp+timedelta(seconds=120))
    a,b=numeric_state(independent.state),numeric_state(resumed.state)
    max_delta=max(abs(a[k]-b[k]) for k in a)
    def resource_values(result):
        return {(r.resource,r.unit,r.area_basis,r.source_actuator):r.total_value for r in result.resource_ledger_totals}
    ra,rb=resource_values(independent),resource_values(resumed)
    assert set(a)==set(b) and set(ra)==set(rb)
    ledger_delta=max([0.0]+[abs(ra[k]-rb[k]) for k in ra])
    assert max_delta<=1e-12 and ledger_delta<=1e-12
    files=list((ROOT/'greenhouse_digital_twin').rglob('*.py'))+[ROOT/'experiments/run_v2_p1_integrated_timestep_convergence.py',ROOT/'experiments/run_v2_b1_multinode_timestep_convergence.py',Path(__file__)]
    data=dict(schema='model-explained-synthetic-process-v1',created_at_utc=datetime.now(timezone.utc).isoformat(),
        label='合成情景 · 当前代码真实运行 · 不是AGC测量/校准/预测验证',
        run_mode='synthetic_held_actuator_physics', internal_step_s=1.0,horizon_s=900,report_step_s=60,
        initial_state=initial.to_dict(),weather=dict(WEATHER),actuators=[a.to_dict() for a in actuators],
        runtime_config=runtime.config.to_dict(),
        components={x:thaw_json_value(getattr(runtime,x).configuration_payload()) for x in ('flux_generator','actuator_stepper','solver')},
        runtime_fingerprint=runtime._runtime_fingerprint(),trace=records,
        checkpoint_verification=dict(scope='same synthetic configuration at 120s; all serialized numeric state fields excluding diagnostics, and matching cumulative resource keys',state_fields_compared=len(a),resource_keys_compared=len(ra),max_state_difference=max_delta,max_resource_difference=ledger_delta,passed=True),
        source_hashes={p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
        limitations=['合成天气、几何、窗/幕与初值来自既有数值检查fixture；不是AGC运行配置。',
                      '未启用LED、雾化、注入、灌溉或水暖节点；这些模块另看单独结果与证据。',
                      '60秒面板值是该区间按dt加权的平均通量；状态是区间终点值。',
                      '15分钟演示与120秒恢复检查，不证明全天稳定、作物生长或预测有效。'])
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
    print(json.dumps({'path':OUT.as_posix(),'points':len(records),'checkpoint':data['checkpoint_verification']},ensure_ascii=False))

if __name__=='__main__':main()
