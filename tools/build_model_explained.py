"""Freeze evidence and build the offline Chinese model explanation."""
from __future__ import annotations
import ast
import csv
import fnmatch
import hashlib
import html
import json
import math
import re
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.model_explained_content import MODULES, CHAPTERS, STORIES, GLOSSARY, COMPARISONS
from tools.model_explained_updates import LATEST_RESULTS, RESULT_OWNERS, update_editorial, revision_payload
from greenhouse_digital_twin.calibration.parameter_registry import default_registry

COMPARISONS = update_editorial(MODULES, COMPARISONS)

OUT=ROOT/'docs/site/model-explained'
DATA=OUT/'data'
ASSETS=OUT/'assets'
BY_ID={m['id']:m for m in MODULES}
FILE_OWNER={}
for m in MODULES:
    for f in m['files']:
        FILE_OWNER.setdefault('greenhouse_digital_twin/'+f,m['id'])
FAMILY={'actuators':'constraints','audit':'validation','calibration':'calibration','climate':'thermal',
        'control':'controller','core':'runtime','crop':'growth','data':'data','sensors':'sensors','validation':'validation'}

def read_json(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def digest(b):return hashlib.sha256(b).hexdigest()
def natural(p):return [int(s) if s.isdigit() else s for s in re.split(r'(\d+)',str(p))]
def safe_name(p):return p.as_posix().replace('/','__').replace(':','')
def clean(o):
    if isinstance(o,float) and not math.isfinite(o):return None
    if isinstance(o,dict):return {str(k):clean(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)):return [clean(v) for v in o]
    return o

def snapshot(p,kind,manifest):
    b=p.read_bytes();rel=p.relative_to(ROOT).as_posix()
    frozen='data/evidence/'+safe_name(Path(rel))
    target=OUT/frozen;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b)
    row=dict(path=rel,sha256=digest(b),bytes=len(b),kind=kind,frozen=frozen)
    manifest.append(row)
    return b,row

def unit_from_name(name):
    for suffix,unit in [('kg_m2_s','kg/(m²·s)'),('mg_m2_s','mg/(m²·s)'),('j_m2_k','J/(m²·K)'),('w_m2_k','W/(m²·K)'),('umol_m2_s','μmol/(m²·s)'),('kg_m2','kg/m²'),('w_m2','W/m²'),('m3_m2','m³/m²'),('ppm','ppm'),('pct','%'),('_pa','Pa'),('_s','s'),('_c','°C'),('_m2','m²'),('_m','m')]:
        if name.endswith(suffix):return unit
    return '未登记/复合字段'

def source_index(manifest):
    sources=[];params=[];assignments=[]
    for p in sorted((ROOT/'greenhouse_digital_twin').rglob('*.py')):
        b,entry=snapshot(p,'runtime_source',manifest)
        text=b.decode('utf-8-sig');tree=ast.parse(text)
        rel=entry['path'];family=p.parent.name
        owner=FILE_OWNER.get(rel,FAMILY.get(family,'kernel'))
        FILE_OWNER[rel]=owner
        role='package_entry' if p.name=='__init__.py' else 'compatibility_or_candidate' if '/climate/physics.py' in rel or '/core/simulator.py' in rel else 'implementation'
        symbols=[];formulas=[]
        unit_metadata={}
        for node in tree.body:
            if isinstance(node,(ast.Assign,ast.AnnAssign)):
                target=node.targets[0] if isinstance(node,ast.Assign) else node.target
                if isinstance(target,ast.Name) and node.value is not None:
                    try:v=ast.literal_eval(node.value)
                    except Exception:continue
                    if isinstance(v,dict):
                        for k,meta in v.items():
                            if isinstance(meta,(tuple,list)) and meta and isinstance(meta[0],str):unit_metadata[k]=meta[0]
        for node in ast.walk(tree):
            if isinstance(node,(ast.ClassDef,ast.FunctionDef,ast.AsyncFunctionDef)):
                symbols.append(dict(name=node.name,line=node.lineno,end=node.end_lineno,doc=ast.get_docstring(node) or ''))
            if isinstance(node,(ast.Assign,ast.AnnAssign,ast.Return)):
                expr=node.value
                if expr is not None and any(isinstance(x,ast.BinOp) for x in ast.walk(expr)):
                    snippet=ast.get_source_segment(text,node)
                    if snippet and len(snippet)<1600:formulas.append(dict(line=node.lineno,code=snippet))
        for cls in [n for n in tree.body if isinstance(n,ast.ClassDef) and (any(k in n.name for k in ('Parameters','Config','Limits')) or n.name=='ObservedCO2DosageFluxGenerator')]:
            if not any(isinstance(d,ast.Name) and d.id=='dataclass' or isinstance(d,ast.Call) and isinstance(d.func,ast.Name) and d.func.id=='dataclass' for d in cls.decorator_list):continue
            for node in cls.body:
                if isinstance(node,ast.AnnAssign) and isinstance(node.target,ast.Name):
                    name=node.target.id;value=None;expression=ast.get_source_segment(text,node.value) if node.value else None
                    if node.value is not None:
                        try:value=ast.literal_eval(node.value)
                        except Exception:value=expression
                    params.append(dict(id=f'{rel}:{cls.name}.{name}',name=name,module=owner,class_name=cls.name,
                        value=value,expression=expression,unit=unit_metadata.get(name,unit_from_name(name)),
                        unit_status='源码显式元数据' if name in unit_metadata else '按字段名推断/未登记，不能作为校准依据',
                        kind='required_configuration' if node.value is None else 'code_default',
                        status='必须由调用配置提供' if node.value is None else '代码默认；不等于本次运行值',
                        source=rel,line=node.lineno,scope='V2/候选' if 'v2_' in rel or any(k in rel for k in ('vanthoor','multinode','transpiration','hydronic','shortwave','root_zone_drainage')) else '按路径核对',
                        bounds=None,evidence='由构造字段提取；来源/先验与运行值需查看下方登记或具体配置',raw=ast.get_source_segment(text,node)))
        # This optional candidate configures its coefficients in __init__, not a dataclass.
        if p.name=='glass_condensation_candidate.py':
            for cls in [n for n in tree.body if isinstance(n,ast.ClassDef)]:
                for ctor in [n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name=='__init__']:
                    for arg,default in zip(ctor.args.kwonlyargs,ctor.args.kw_defaults):
                        expr=ast.get_source_segment(text,default) if default is not None else None
                        try:value=ast.literal_eval(default) if default is not None else None
                        except (ValueError,TypeError):value=expr
                        params.append(dict(id=f'{rel}:{cls.name}.{arg.arg}',name=arg.arg,module=owner,class_name=cls.name,
                            value=value,expression=expr,unit=unit_from_name(arg.arg),unit_status='按字段名推断/未登记，不能作为校准依据',
                            kind='code_default' if default is not None else 'required_configuration',status='候选构造字段；非默认启用，未AGC标定',
                            source=rel,line=arg.lineno,scope='explicit_opt_in_candidate',bounds=None,
                            evidence='候选构造函数；方程、单位和来源边界见冻结源码',raw=expr))
        sources.append(dict(**entry,module=owner,role=role,doc=ast.get_docstring(tree) or '',symbols=symbols,formulas=formulas,text=text))
        assignments.append(dict(path=rel,module=owner,explicit=rel in {'greenhouse_digital_twin/'+f for m in MODULES for f in m['files']},role=role))
    return sources,params,assignments

def collect_bindings(obj,path,params,location='$'):
    if isinstance(obj,dict):
        if ('parameter_name' in obj or 'parameter_id' in obj) and ('runtime_value' in obj or 'local_model_field' in obj):
            name=obj.get('parameter_name') or obj.get('parameter_id')
            modelstr=json.dumps(obj,ensure_ascii=False)
            owner=next((m['id'] for m in MODULES if any(Path(f).stem in modelstr for f in m['files'] if Path(f).stem not in ('base','physics','contracts'))),'calibration')
            params.append(dict(id=f'{path}#{location}',name=name,module=owner,value=obj.get('runtime_value'),
                unit=obj.get('unit','未登记'),unit_status='证据记录字段',kind='runtime_binding' if 'runtime_value' in obj else 'metadata_binding',
                status=obj.get('calibration_status',obj.get('evidence_level','未登记')),source=path,line=None,
                bounds=[obj.get('prior_low'),obj.get('prior_high')],evidence=obj.get('value_source',obj.get('value_origin',obj.get('source','未登记'))),
                scope='特定记录/配置，不能当全局默认',raw=obj))
            return
        for k,v in obj.items():collect_bindings(v,path,params,location+'.'+str(k))
    elif isinstance(obj,list):
        for i,v in enumerate(obj):collect_bindings(v,path,params,location+f'[{i}]')

def synthetic_parameters(data,params):
    """Expose actual numeric configuration leaves, not just class defaults."""
    source='docs/site/model-explained/data/synthetic_process.json'
    known={p['name']:p for p in params if p.get('class_name')}
    def walk(obj,location,owner,unit_hint=None):
        if isinstance(obj,dict):
            if 'value' in obj and 'unit' in obj:
                append(location,obj['value'],owner,obj['unit'],'配置显式单位',obj)
            else:
                for key,val in obj.items():
                    own='geometry' if key=='geometry' else 'thermal' if key=='thermal_capacities_j_m2_k' else owner
                    hint='J/(m²·K)' if key=='thermal_capacities_j_m2_k' else unit_hint
                    walk(val,location+'.'+key,own,hint)
        elif isinstance(obj,list):
            for i,val in enumerate(obj):walk(val,location+f'[{i}]',owner,unit_hint)
        elif obj is None or isinstance(obj,(int,float)) and not isinstance(obj,bool):
            name=location.split('.')[-1];previous=known.get(name,{})
            append(location,obj,owner,unit_hint or previous.get('unit',unit_from_name(name)),
                '配置键显式单位' if unit_hint else previous.get('unit_status','按键名推断/未登记'),obj)
    def append(location,value,owner,unit,unit_status,raw):
        params.append(dict(id=source+'#'+location,name=location,module=owner,value=value,unit=unit,unit_status=unit_status,
            kind='synthetic_runtime',status='本页15分钟合成情景实际配置；未按AGC校准',source=source,line=None,
            scope='仅本次合成运行；不可当AGC参数',bounds=None,evidence='既有数值检查fixture的显式工程/合成假设，运行指纹与源码哈希见来源文件',raw=raw))
    walk(data['runtime_config'],'runtime_config','runtime')
    for component in data['components']['flux_generator']['components']:
        owner=component['component_id'];owner='vanthoor' if 'crop' in owner else owner
        if owner not in BY_ID:owner='kernel'
        walk(component['configuration'],'components.'+component['component_id']+'.configuration',owner)

def parameter_registries(manifest,params):
    live=default_registry().to_dict()
    for item in live['parameters']:
        name=item['name'];owner='calibration'
        for source in params:
            if source['name']==name:owner=source['module'];break
        params.append(dict(id='live_v1_registry:'+name,name=name,module=owner,value=item['value'],unit=item['unit'],unit_status='注册表明确单位',
            kind='v1_registry',status=item['status'],source='greenhouse_digital_twin/calibration/parameter_registry.py',line=None,
            bounds=[item.get('lower_bound'),item.get('upper_bound')],evidence=item.get('evidence',''),scope=item['scope'],raw=item))
    registry_paths=list((ROOT/'docs').glob('*parameter*.json'))
    registry_paths += [ROOT/'docs/results/v2_multinode_parameter_registry_20260917.json',ROOT/'docs/results/v2_shared_airflow_candidate_parameters_20260917.json']
    # Latest record per reconciliation/crosswalk family; preserve earlier records in the result index.
    families={}
    for p in (ROOT/'docs/knowledge_base/parameter_evidence').glob('*.json'):
        stem=re.sub(r'_\d{8}.*$','',p.stem)
        if stem not in families or natural(p.name)>natural(families[stem].name):families[stem]=p
    registry_paths+=list(families.values())
    for p in sorted(set(registry_paths)):
        b,row=snapshot(p,'parameter_record',manifest);d=json.loads(b.decode('utf-8-sig'))
        if p.name=='parameter_registry_v1.json':continue # live registry above is authoritative for current defaults
        if isinstance(d,dict) and isinstance(d.get('parameters'),list):
            for i,item in enumerate(d['parameters']):
                if not isinstance(item,dict):continue
                name=item.get('name',item.get('parameter_name',item.get('parameter_id',item.get('parameter',f'parameter[{i}]'))))
                owner='ventilation' if 'airflow' in p.name else 'thermal' if 'multinode' in p.name or 'thermal' in p.name else 'calibration'
                params.append(dict(id=row['path']+f'#parameters[{i}]',name=name,module=owner,value=item.get('value'),unit=item.get('unit','未登记'),
                    unit_status='注册记录',kind='registered_definition',status=item.get('calibration_status',item.get('status',d.get('status','未登记'))),
                    source=row['path'],line=None,bounds=[item.get('lower_bound'),item.get('upper_bound')],
                    evidence=item.get('source',item.get('evidence_level','见原始登记')),scope='定义/参考，不自动提供运行有效值',raw=item))
        collect_bindings(d,row['path'],params)
    return live

def result_catalog(manifest):
    catalog=[];objects={};selected=set()
    files=list((ROOT/'docs/results').glob('*.json'))
    for m in MODULES:
        candidates=set()
        for pattern in m['patterns']:
            matches=[p for p in files if fnmatch.fnmatch(p.name,pattern)]
            # choose recent frozen observations by natural filename; the full catalog remains searchable.
            candidates.update(sorted(matches,key=lambda p:natural(p.name))[-1:])
        for p in candidates:
            if p.stat().st_size < 1_500_000:selected.add(p)
    explicit=['agc_b8_authoritative_gate_inputs_current.json','agc_v2_b7_multi_origin_progress_20261002_r52.json',
      'agc_b1_third_day_six_team_fine_step_convergence_20261003_r1.json','v2_b3_integrated_crop_boundary_audit_20261002_r1.json',
      'v2_b3_integrated_crop_boundary_audit_20261002_r2.json','agc_v2_b7_mugrow_4s_trajectory_20260918_r1.json',
      'agc_v2_multinode_airflow_replay_diagnostic_20260918.json','agc_v2_b6_ekf_ukf_synthetic_comparison_20260917.json',
      'root_zone_balance_validation_v1.json','actuator_response_validation_v1.json','conservation_audit_v1.json',
      'agc_p1_led_radiation_coupling_audit_20261001_r1.json','agc_b7_controller_behavior_physics_replay_smoke_20261002_r3.json',
      'agc_b7_controller_behavior_physics_replay_smoke_20261002_r4_delay5.json','agc_v2_b7_multi_origin_free_run_20261001_r1.json',
      'agc_b7_weather_forecast_temporal_quality_20261003_r1.json',
      'agc_b3_fogging_pipe_condensation_cross_condition_v3.json']
    for name in explicit:
        p=ROOT/'docs/results'/name
        if p.exists():selected.add(p)
    previous_path=DATA/'explanation.json'
    if previous_path.exists():
        for name in read_json(previous_path).get('results',{}):
            p=ROOT/'docs/results'/name
            if p.exists():selected.add(p)
    selected.update(ROOT/'docs/results'/name for name in LATEST_RESULTS.values())
    for p in sorted(files):
        b=p.read_bytes();rel=p.relative_to(ROOT).as_posix()
        row=dict(path=rel,name=p.name,bytes=len(b),sha256=digest(b),modules=[m['id'] for m in MODULES if any(fnmatch.fnmatch(p.name,s) for s in m['patterns'])],selected=p in selected)
        for key,name in LATEST_RESULTS.items():
            if name==p.name:row['modules']=sorted(set(row['modules'])|set(RESULT_OWNERS[key]))
        catalog.append(row)
        if p in selected:
            _,entry=snapshot(p,'selected_result',manifest)
            obj=json.loads(b.decode('utf-8-sig'))
            objects[p.name]=clean(obj)
            if len(b)>1_500_000:
                objects[p.name]={k:clean(v) for k,v in obj.items() if k in ('schema','status','model_status','promotion_status','checks','all_checks_pass','scope','interpretation','summary','evidence_boundary','created_at_utc','captured_at_utc')}
                objects[p.name]['inline_boundary']='摘要内嵌；完整冻结原文件由来源链接提供。'
                row['inline_summary']=True
            row['frozen']=entry['frozen']
            row['status']=obj.get('status',obj.get('model_status',obj.get('schema','未注明'))) if isinstance(obj,dict) else 'list'
    return catalog,objects

def observations(manifest):
    fields={'temperature':'compartment/air_temperature','rh':'compartment/relative_humidity','co2':'compartment/co2_concentration',
        'par':'compartment/par','pipe':'compartment/heating_lower_circuit/pipe_temperature','lee':'compartment/window_position_lee_side',
        'wind':'compartment/window_position_wind_side','led':'compartment/lamps_activation_percentage',
        'screen':'compartment/screen_energy/screen_position','blackout':'compartment/screen_blackout/screen_position',
        'irrigation':'compartment/water_supply/water_flow_duration','drain':'compartment/water_drain/water_volume',
        'density':'dwarf_tomato/plant_density','heating_resource':'energy/energy_use.heating',
        'lighting_resource':'energy/electricity_use.lighting','co2_resource':'energy/co2_dosage'}
    start=datetime(2024,10,21,14,20,tzinfo=timezone.utc);end=start+timedelta(days=1)
    data={}
    for team in ('agrifusion','ideas','mugrow','reference','tomatonuts','trigger'):
        p=ROOT/'autonomous_greenhouse_challenge4_timeseries/timeseries'/f'{team}.csv'
        counts=Counter();total=0;records=[]
        with p.open(encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f)
            for row in reader:
                total+=1
                for key,col in fields.items():
                    if row.get(col,'').strip():counts[key]+=1
                time=datetime.fromisoformat(row['time']).astimezone(timezone.utc)
                if start<=time<=end:
                    obj={'timestamp':time.isoformat()}
                    for key,col in fields.items():
                        try:v=float(row.get(col,''))
                        except (ValueError,TypeError):v=None
                        obj[key]=v if v is None or math.isfinite(v) else None
                    records.append(obj)
        b=p.read_bytes();manifest.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=digest(b),bytes=len(b),kind='measured_csv',frozen=None))
        data[team]=dict(total_rows=total,valid_counts=dict(counts),window_start=start.isoformat(),window_end=end.isoformat(),trace=records,source=p.relative_to(ROOT).as_posix())
    weather_path=ROOT/'autonomous_greenhouse_challenge4_timeseries/timeseries/weather.csv'
    weather=[]
    with weather_path.open(encoding='utf-8-sig',newline='') as f:
        for row in csv.DictReader(f):
            t=datetime.fromisoformat(row['time']).astimezone(timezone.utc)
            if start<=t<=end:
                record={'timestamp':t.isoformat()}
                for k,col in {'temperature':'weather/air_temperature.outside','rh':'weather/relative_humidity.outside','radiation':'weather/radiation_global','wind':'weather/wind_speed'}.items():
                    try:v=float(row[col])
                    except (ValueError,TypeError):v=None
                    record[k]=v if v is None or math.isfinite(v) else None
                weather.append(record)
    b=weather_path.read_bytes();manifest.append(dict(path=weather_path.relative_to(ROOT).as_posix(),sha256=digest(b),bytes=len(b),kind='measured_csv',frozen=None))
    return dict(fields=fields,teams=data,weather=weather,window_policy='固定Mugrow历史诊断窗口的UTC起点，六队同窗口；展示观测，不根据模型表现选择',units={'temperature':'°C','rh':'%','co2':'ppm','par':'μmol/(m²·s)','pipe':'°C','lee':'%','wind':'%','led':'%','screen':'%','blackout':'%','irrigation':'min（区间/事件语义开放）','drain':'L/m²（区间/重置语义开放）','density':'plants/m²','heating_resource':'MJ/m²（发布派生通道）','lighting_resource':'kWh（隔间资源）','co2_resource':'kg/m²（派生区间量）'})

def references(manifest):
    registry=read_json(ROOT/'docs/knowledge_base/source_registry.yaml');items=[]
    snapshot(ROOT/'docs/knowledge_base/source_registry.yaml','reference_registry',manifest)
    archive=Path(registry['archive_root'])
    selection={'greenlight':['README.md','LICENSE.txt','greenlight/_solve/core.py','greenlight/models/katzin_2021/definition/vanthoor_2011/greenhouse_vanthoor_2011_chapter_8.json','greenlight/models/katzin_2021/definition/vanthoor_2011/crop_vanthoor_2011_chapter_9_simplified.json'],
      'greenhouses-library':['README.md','LICENSE','docs/overview.rst','Greenhouses/Examples/Greenhouse_2.mo','Greenhouses/Components/CropYield/TomatoYieldModel.mo','Greenhouses/Interfaces/WaterMassPort.mo']}
    for src in registry['sources']:
        if src['id'] not in selection:continue
        anchors=[]
        for rel in selection[src['id']]:
            p=archive/src['archive_subpath']/rel
            if not p.exists():continue
            b=p.read_bytes();anchors.append(dict(path=rel,sha256=digest(b),bytes=len(b),url=src['url']+'/blob/'+src['resolved_commit']+'/'+rel))
        items.append(dict(id=src['id'],title=src['title'],commit=src['resolved_commit'],status=src['status'],url=src['url'],anchors=anchors))
    return items

def main():
    DATA.mkdir(parents=True,exist_ok=True);ASSETS.mkdir(parents=True,exist_ok=True)
    baseline_path=DATA/'update_baseline_20261020.json'
    if not baseline_path.exists():
        old=read_json(DATA/'explanation.json')
        baseline_path.write_text(json.dumps(dict(meta=old['meta'],sources=[dict(path=s['path'],sha256=s['sha256']) for s in old['sources']]),ensure_ascii=False),encoding='utf-8')
    previous=read_json(baseline_path)
    manifest=[]
    sources,params,assignments=source_index(manifest)
    live=parameter_registries(manifest,params)
    catalog,results=result_catalog(manifest)
    docs={}
    for name in ['agc_mechanistic_digital_twin_target_and_roadmap_20261001.md','agc_b1_kernel_status_and_interface_freeze_20261001.md','agc_html_explanation_plan_20261003.md']:
        p=ROOT/'docs/design'/name;b,row=snapshot(p,'design_evidence',manifest);docs[row['path']]=b.decode('utf-8-sig')
    # Bind the visible workspace report to the already captured gate, not to a
    # lexical "latest" search which can accidentally choose a delta report.
    gate=results['agc_b8_authoritative_gate_inputs_current.json']
    workspace_name=Path(gate['current_workspace_snapshot']).with_suffix('.md').name
    p=ROOT/'docs/reports'/workspace_name
    b,row=snapshot(p,'status_report',manifest);docs[row['path']]=b.decode('utf-8-sig')
    for pattern in ['agc_b8_authoritative_gate_inputs_*.md','agc_b7_weather_forecast_temporal_quality_*.md']:
        candidates=[p for p in (ROOT/'docs/reports').glob(pattern) if re.search(r'_\d{8}_r\d+\.md$',p.name)]
        p=max(candidates,key=lambda p:natural(p.name));b,row=snapshot(p,'status_report',manifest);docs[row['path']]=b.decode('utf-8-sig')
    for name in LATEST_RESULTS.values():
        p=ROOT/'docs/reports'/Path(name).with_suffix('.md').name
        if p.exists():
            b,row=snapshot(p,'updated_research_report',manifest);docs[row['path']]=b.decode('utf-8-sig')
    for p in [ROOT/'docs/data_manifest.json',ROOT/'greenhouse_digital_twin/data/schema_map.json',ROOT/'pyproject.toml']:
        snapshot(p,'specification',manifest)
    for family in ('tests','experiments','tools'):
        # Only hash supporting code; do not inflate runtime coverage with tests or previous snapshots.
        for p in sorted((ROOT/family).glob('*.py')):
            b=p.read_bytes();manifest.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=digest(b),bytes=len(b),kind=family+'_index',frozen=None))
    synthetic=read_json(DATA/'synthetic_process.json')
    snapshot(DATA/'synthetic_process.json','current_synthetic_diagnostic',manifest)
    synthetic_parameters(synthetic,params)
    for name,obj in [('synthetic_process',synthetic)]:collect_bindings(obj,'docs/site/model-explained/data/'+name+'.json',params)
    for name,obj in results.items():
        if 'parameter' in name or 'free_run_20261001' in name:collect_bindings(obj,'docs/results/'+name,params)
    obs=observations(manifest)
    refs=references(manifest)
    gate_summary={k:gate[k] for k in ('captured_at_utc','current_workspace_snapshot','batches','global_state','gate_boundary','verification','b7_run_snapshot')}
    # Avoid giant cross-version source lists in the visible record; the frozen original is preserved.
    results['agc_b8_authoritative_gate_inputs_current.json']=gate_summary
    next(c for c in catalog if c['name']=='agc_b8_authoritative_gate_inputs_current.json')['inline_summary']=True
    revision=revision_payload(ROOT,previous,sources)
    raw_manifest=read_json(ROOT/'docs/data_manifest.json');checks=[]
    for entry in raw_manifest['files']:
        p=ROOT/'autonomous_greenhouse_challenge4_timeseries'/entry['path']
        checks.append(dict(path=entry['path'],matches=p.exists() and digest(p.read_bytes())==entry['sha256']))
    missing_declared=sorted({f for m in MODULES for f in m['files'] if not (ROOT/'greenhouse_digital_twin'/f).exists()})
    coverage=dict(schema='model-explained-coverage-v1',runtime_file_count=len(sources),assigned_runtime_files=len(assignments),
        module_count=len(MODULES),chapter_count=len(CHAPTERS),parameter_row_count=len(params),
        result_catalog_count=len(catalog),selected_result_count=len(results),missing_declared_files=missing_declared,
        assignments=assignments,module_coverage=[dict(id=m['id'],source_count=sum(s['module']==m['id'] for s in sources),
            parameter_count=sum(p['module']==m['id'] for p in params),results=[c['name'] for c in catalog if m['id'] in c['modules'] and c['selected']],
            has_principle=True,has_result_panel=True,result_boundary='实际结果/合成过程/明确缺口分别展示；模块存在不等于完整配置启用') for m in MODULES],
        protected_data_checks=checks,scope='All current greenhouse_digital_twin Python files; supporting tests/experiments/tools indexed separately. Result catalog covers top-level docs/results JSON records; nested run/checkpoint files are not claimed fully inventoried.')
    payload=clean(dict(meta=dict(built_at_utc=datetime.now(timezone.utc).isoformat(),built_date_cn=datetime.now(timezone(timedelta(hours=8))).date().isoformat(),version='source-backed-explanation-20261020',status=gate_summary),revision=revision,
        modules=MODULES,chapters=CHAPTERS,stories=STORIES,glossary=GLOSSARY,comparisons=COMPARISONS,
        sources=sources,parameters=params,live_v1_registry=live,result_catalog=catalog,results=results,
        synthetic=synthetic,observations=obs,references=refs,docs=docs,coverage=coverage))
    from tools.model_explained_parameter_notes import enrich_parameters, MODULE_STEPS, MODULE_LINKS
    enrich_parameters(payload['parameters'])
    for m in payload['modules']:
        m['steps']=MODULE_STEPS[m['id']]
        m['links']=MODULE_LINKS[m['id']]
    encoded=json.dumps(payload,ensure_ascii=False,separators=(',',':'),allow_nan=False)
    (DATA/'explanation.json').write_text(encoded,encoding='utf-8')
    for name,items in [('parameters',payload['parameters']),('runtime_sources',payload['sources']),('results_index',payload['result_catalog'])]:
        (DATA/(name+'.json')).write_text(json.dumps(items,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
    (OUT/'coverage.json').write_text(json.dumps(coverage,ensure_ascii=False,indent=2),encoding='utf-8')
    manifest_doc=dict(schema='model-explained-source-manifest-v1',captured_at_utc=payload['meta']['built_at_utc'],sources=manifest,external_references=refs,
        explanation_data_sha256=digest(encoded.encode('utf-8')),protected_data_all_match=all(c['matches'] for c in checks))
    (OUT/'source_manifest.json').write_text(json.dumps(manifest_doc,ensure_ascii=False,indent=2),encoding='utf-8')
    template=(ASSETS/'template.html').read_text(encoding='utf-8')
    css=(ASSETS/'style.css').read_text(encoding='utf-8');js=(ASSETS/'app.js').read_text(encoding='utf-8')+'\n'+(ASSETS/'revision.js').read_text(encoding='utf-8')
    page=template.replace('/* INLINE_STYLE */',css).replace('/* INLINE_APP */',js).replace('/* INLINE_DATA */',encoded.replace('<','\\u003c'))
    nav='<nav class="volume-nav" aria-label="三册说明书"><a href="part-1-overview.html">第一册 · 总览与运行原理</a><a href="part-2-models.html">第二册 · 模块建模与参数</a><a href="part-3-results.html">第三册 · 结果图册与模型比较</a></nav>'
    page=page.replace('<main id="main">','<main id="main">'+nav,1)
    (OUT/'index.html').write_text(page,encoding='utf-8')
    print(json.dumps({k:v for k,v in coverage.items() if k.endswith('count') or k=='missing_declared_files'},ensure_ascii=False))
    print('HTML bytes:',len(page.encode('utf-8')),'Protected data:',sum(c['matches'] for c in checks),'/',len(checks))

if __name__=='__main__':main()
