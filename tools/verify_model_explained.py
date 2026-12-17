"""Validate the delivered frozen HTML against its captured evidence."""
import hashlib
import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/site/model-explained'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path):return json.loads(path.read_text(encoding='utf-8-sig'))
def main():
    d=read(OUT/'data/explanation.json');manifest=read(OUT/'source_manifest.json');page=(OUT/'index.html').read_text(encoding='utf-8')
    checks=[]
    def check(name,condition,detail=''):
        checks.append(dict(check=name,passed=bool(condition),detail=detail))
    embedded=re.search(r'<script id="explanation-data" type="application/json">(.*?)</script>',page,re.S).group(1)
    check('embedded_data_equals_frozen_data',json.loads(embedded)==d)
    check('explanation_hash',sha(OUT/'data/explanation.json')==manifest['explanation_data_sha256'])
    check('standalone_indices_match_embedded_data',all(read(OUT/('data/'+file+'.json'))==d[key] for file,key in [('parameters','parameters'),('runtime_sources','sources'),('results_index','result_catalog')]))
    runtime={p.relative_to(ROOT).as_posix():sha(p) for p in (ROOT/'greenhouse_digital_twin').rglob('*.py')}
    captured={s['path']:s['sha256'] for s in d['sources']}
    check('runtime_snapshot_matches_current_code',runtime==captured,f'{len(runtime)} runtime files')
    modules={m['id'] for m in d['modules']}
    check('unique_modules_and_chapters',len(modules)==32 and len({c[0] for c in d['chapters']})==18)
    check('every_source_has_one_module',len(d['coverage']['assignments'])==len(captured) and all(s['module'] in modules for s in d['sources']))
    required=('name','analogy','inputs','state','outputs','method','design','interactions','limits','formula','example','files','steps','links')
    check('module_editorial_fields_complete',all(all(m.get(k) for k in required) for m in d['modules']))
    check('module_links_resolve',all(x in modules for m in d['modules'] for group in m['links'] for x in group))
    check('formula_indices_preserve_line_numbers',all(0<f['line']<=len(s['text'].splitlines()) and f['code'] for s in d['sources'] for f in s['formulas']))
    check('parameters_preserve_unknowns_and_reading_aids',all(p['module'] in modules and all(k in p for k in ('value','unit','reading_name','meaning','response_guide','identifiability','area_basis','default_allowed')) for p in d['parameters']))
    check('parameter_ids_unique',len({p['id'] for p in d['parameters']})==len(d['parameters']))
    check('named_registry_parameters_not_anonymous',not any(re.fullmatch(r'parameter\[\d+\]',p['name']) for p in d['parameters']))
    check('actual_synthetic_configuration_indexed',sum(p['kind']=='synthetic_runtime' for p in d['parameters'])>100)
    frozen=[x for x in manifest['sources'] if x.get('frozen')]
    bad=[x['frozen'] for x in frozen if not (OUT/x['frozen']).exists() or sha(OUT/x['frozen'])!=x['sha256']]
    check('all_frozen_evidence_hashes_match',not bad,','.join(bad))
    selected=[r for r in d['result_catalog'] if r['selected']]
    check('selected_result_catalog_matches_freeze',len(selected)==len(d['results']) and all(sha(OUT/r['frozen'])==r['sha256'] for r in selected))
    check('protected_raw_data_all_match',all(x['matches'] for x in d['coverage']['protected_data_checks']) and manifest['protected_data_all_match'])
    raw=read(ROOT/'docs/data_manifest.json')
    check('protected_raw_data_rechecked_now',all(sha(ROOT/'autonomous_greenhouse_challenge4_timeseries'/x['path'])==x['sha256'] for x in raw['files']))
    syn=d['synthetic'];check('synthetic_source_hashes_match_capture',all((runtime.get(k) or sha(ROOT/k))==v for k,v in syn['source_hashes'].items()))
    check('synthetic_trace_time_grid',len(syn['trace'])==16 and [x['elapsed_s'] for x in syn['trace']]==list(range(0,901,60)))
    checkpoint=syn['checkpoint_verification'];check('checkpoint_comparison_complete',checkpoint['passed'] and checkpoint['state_fields_compared']>=31 and checkpoint['resource_keys_compared']>=1 and checkpoint['max_state_difference']==0 and checkpoint['max_resource_difference']==0)
    check('measured_time_grids_ordered',all(all(datetime.fromisoformat(a['timestamp'])<datetime.fromisoformat(b['timestamp']) for a,b in zip(t['trace'],t['trace'][1:])) for t in d['observations']['teams'].values()))
    b7=d['results']['agc_v2_b7_multi_origin_progress_20261002_r52.json'];metric=next(x for x in b7['metrics'] if x['variable']=='temperature_c' and x['horizon']=='5m')
    check('prediction_sample_and_baseline_frozen',metric['n_origins']==24 and abs(metric['candidate_mae']-1.756473965440649)<1e-12 and abs(metric['persistence_mae']-.19583333333333344)<1e-12)
    snapshot=Path(d['meta']['status']['current_workspace_snapshot']).with_suffix('.md').name
    check('visible_status_bound_to_gate_snapshot','docs/reports/'+snapshot in d['docs'])
    revision=d['revision']
    from greenhouse_digital_twin.control.predictive_control_gate import audit_authoritative_source_freshness,evaluate_authoritative_predictive_control_gate
    now_freshness=audit_authoritative_source_freshness(evidence_root=ROOT)
    # A gate capture also registers the documentation ZIP. Packaging necessarily
    # changes that ZIP after the as-of document audit; retain its failed hash
    # finding and compare diagnostic classes, never grant a gate exemption.
    def freshness_signature(x):
        return {k:([{a:b for a,b in row.items() if a!='actual_sha256'} for row in v] if k=='findings' else v) for k,v in x.items()}
    check('freshness_status_and_registered_failures_rechecked',freshness_signature(revision['source_freshness'])==freshness_signature(now_freshness),
          'Actual differing hashes are as-of-build; generated ZIP changes do not receive an admission exemption.')
    current_gate=evaluate_authoritative_predictive_control_gate(evidence_root=ROOT).to_dict()
    check('readiness_status_and_blockers_rechecked',all(revision['live_gate'][k]==current_gate[k] for k in ('ready','blockers','evidence','model_status','promotion_status')))
    latest=revision['latest_results']
    check('new_evidence_frozen_and_bound',all(name in d['results'] and any(r['name']==name and r.get('frozen') for r in selected) for name in latest.values()))
    t1=d['results'][latest['data_scope']];t4=d['results'][latest['competitors']];t5=d['results'][latest['profile']];fine=d['results'][latest['convergence']]
    check('data_scope_preserves_exposure_boundary',not t1['source_exposure']['independent_external_test_available'] and len(t1['T2_component_scope_matrix'])==14)
    check('competitors_are_registration_not_ranking',t4['status']=='design_registration_not_model_comparison' and len(t4['configs'])==5)
    check('profile_preserves_nonstatistical_and_no_default_boundary',t5['formal_profile_likelihood'] is False and t5['decision']['selected_for_runtime'] is False and t5['scenario_ranges']['grid_size']==len(t5['profile']['all_grid_results']))
    check('latest_convergence_failure_preserved',fine['all_checks_pass'] is False and next(t for t in fine['teams'] if t['team']=='reference')['metrics'] is None)
    check('new_candidate_files_explicitly_owned',all(any(s['path']==name and s['module']!='kernel' for s in d['sources']) for name in revision['source_changes']['added']))
    check('module_revision_notes_present',all(next(m for m in d['modules'] if m['id']==key).get('revision') for key in ['thermal','condensation','root','co2dose','estimation','resources','calibration']))
    check('external_fixed_versions_present',len(d['references'])==2 and all(len(r['commit'])==40 and len(r['anchors'])>=5 for r in d['references']))
    check('no_external_runtime_dependencies',not re.search(r'<script[^>]+src=|<link[^>]+stylesheet|\bfetch\s*\(|\bXMLHttpRequest\b',page,re.I))
    check('no_inline_template_tokens',not any(x in page for x in ('/* INLINE_STYLE */','/* INLINE_DATA */','/* INLINE_APP */')))
    summary=dict(schema='model-explained-validation-v1',passed=all(x['passed'] for x in checks),checks=checks,
        counts=dict(modules=len(modules),chapters=len(d['chapters']),runtime_files=len(captured),formula_statements=sum(len(s['formulas']) for s in d['sources']),parameters=len(d['parameters']),parameter_sources=dict(Counter(p['kind'] for p in d['parameters'])),selected_results=len(selected),result_catalog=len(d['result_catalog']),frozen_files=len(frozen)),
        html_sha256=sha(OUT/'index.html'),build_timestamp=d['meta']['built_at_utc'],
        interpretation='Artifact checks only. They do not promote AGC model, calibration, prediction, control readiness or historical evidence quality.')
    (OUT/'validation.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'passed':summary['passed'],'checks':len(checks),'failures':[x for x in checks if not x['passed']],'counts':summary['counts']},ensure_ascii=False))
    if not summary['passed']:raise SystemExit(1)

if __name__=='__main__':main()
