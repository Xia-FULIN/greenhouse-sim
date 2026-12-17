"""Reviewed editorial additions for the October 2026 documentation refresh."""
from datetime import datetime, timezone
import hashlib
import json

LATEST_RESULTS = {
    'data_scope': 'agc_existing_data_minimum_model_t1_t3_20261020_r2.json',
    'competitors': 'agc_minimum_model_competitors_t4_20261020_r1.json',
    'profile': 'agc_thermal_storage_profile_loss_t5_20261020_r2.json',
    'working_profile': 'agc_thermal_storage_profile_likelihood_t5_20261020_r3.json',
    'residual_audit': 'agc_thermal_storage_residual_model_audit_t5_20261020_r1.json',
    'convergence': 'agc_b1_oct15_six_team_fine_step_convergence_20261008_r5.json',
    'initialization': 'agc_b3_observation_anchored_initialization_audit_20261008_r4.json',
    'water_ledger': 'agc_b1_reference_full_day_water_flux_ledger_20261008_r4.json',
    'source_freshness': 'agc_b8_authoritative_source_freshness_audit_20261009_r1.json',
}
EXTRA_OWNERS = {
    'climate/glass_condensation_candidate.py': 'condensation',
    'climate/natural_convection_candidate.py': 'thermal',
    'climate/observed_co2_dosage.py': 'co2dose',
    'climate/pipe_surface_water.py': 'condensation',
    'climate/root_zone_thermal.py': 'root',
}
RESULT_OWNERS = {
    'data_scope': ['data','weather','calibration','validation'],
    'competitors': ['thermal','ventilation','calibration','validation'],
    'profile': ['thermal','calibration','estimation','validation'],
    'working_profile': ['thermal','calibration','validation'],
    'residual_audit': ['calibration','validation'],
    'convergence': ['kernel','runtime','thermal','mixing','validation'],
    'initialization': ['estimation','psychro','mixing'],
    'water_ledger': ['kernel','condensation','transpiration','root'],
    'source_freshness': ['resources','validation'],
}

REVISIONS = {
 'data': 'T1–T3现有数据审计已补入：三本all_teams工作簿是六队CSV按列重组，不能再算一批独立观测。部分补充文件的来源仍未闭合。既有六队数据已经参与过开发，新切时间段仍是内部评价。',
 'weather': '预报表有valid-time，缺逐记录issue-time与forecast vintage。可作显式天气情景；不能据此声称完成当时可用预报的无泄漏运行评分。',
 'co2dose': '新增累计计量区间的历史供给边界重建：要求明确区间端点、单位和边界约定，子步必须与计量区间对齐；供给保留率是显式情景。这条路径不是阀门实际状态，也不是设定值到注入量的预测。',
 'thermal': '增加顶部空气—玻璃自然对流的可选幂律候选，只替换指定热边，默认线性导度仍在。T4将无新增慢状态、聚合慢热状态与完整多节点分开登记；T5只扫描V1聚合热储能，不给M0–M4排名。',
 'condensation': '增加玻璃凝结文献方程候选，以及独立管表面膜水库存。凝结、再蒸发、排液和潜热成对记账；管膜水需要显式初始化，不能把候选初值写成实测水量。两条候选均非默认、非AGC标定。',
 'root': '新增盆栽根区的有效热容与空气—根区热交换候选。根区热节点与根区水库存分别记账。作物在台架盆中，不能直接把棚底土壤当根区热边界；基质温度点位也尚未映射为整个根区状态。',
 'estimation': '多节点回放的参考初温方案为可选情景：保留实测主空气含湿比，顶部空气按该区温度限制初始饱和度，初始水库存差单独登记为初始化假设，不能记成蒸发、设备通量或同化成绩；已分区快照恢复不重置。',
 'calibration': 'T5为100组有界组合的确定性剖面损失扫描；后续r3另加条件高斯VAR(1)残差工作似然，每组物理参数重新估计截距、滞后矩阵和创新协方差。该误差模型的分布与平稳性尚未验证；残差审计显示依赖仍在。因此不称正式统计似然，不给置信区间，不把最优组合写入默认参数。',
 'kernel': '更新相变、根区热与独立管膜库存相关合同。最新六队0.25/0.5秒全日检查保留reference失败；账本闭合、步长相符和预测正确仍是三种证据。',
 'runtime': '最新2024-10-15全日六队细步长记录在2026-10-08生成；五队检查通过、reference未完成。完整覆盖团队与全部数值检查通过不是同一回事；失败不补零，不用通过队均值替代。',
 'resources': 'B8新增运行时证据时效检查：状态标签与绑定的SHA-256同时核对。文件变化、缺失、越界路径或空清单均阻止准入；文档重新生成不会重写旧验收捕获，也不会使旧数值证据自动有效。',
 'validation': '新增T1–T5数据边界、复杂度登记和内部剖面损失结果。M2/M3的共同运行适配器尚未确认；T5只比较特定V1扩展，不能拼成五模型准确率排名。预测控制与模型晋级仍受B5–B7和源码时效共同约束。',
}

def update_editorial(modules, comparisons):
    by_id={m['id']:m for m in modules}
    for file,owner in EXTRA_OWNERS.items():
        if file not in by_id[owner]['files']:by_id[owner]['files'].append(file)
    for key,text in REVISIONS.items():by_id[key]['revision']=text
    for key,name in LATEST_RESULTS.items():
        for owner in RESULT_OWNERS[key]:
            if name not in by_id[owner]['patterns']:by_id[owner]['patterns'].append(name)
    # Revise local comparison cells; pinned upstream versions remain unchanged.
    local={
        '定位':'AGC可审计研究模型；新增现有数据约束下的最小充分复杂度审计；experimental / hold',
        '空气状态':'上下区库存候选与主空气最低表达并存；新增观测锚定初始化；隐藏上区仍为情景',
        '热交换':'多节点、聚合热储能、顶部自然对流和根区热候选；T5仅为V1聚合扩展的内部扫描',
        '水与相变':'潜热配对、玻璃凝结与管膜水候选、根水库存；真实计量/膜水/温度标定边界仍开放',
        '参数和证据':'默认/运行绑定/文献先验/分析者情景分层；T1–T5检查复杂度和不可辨识组合；扫描最优值不入默认',
        '复现与验证':'配置和源码SHA-256、快照与B8实时证据时效检查；保留reference全日失败；独立预测未通过',
    }
    return [tuple([r[0],local.get(r[0],r[1]),*r[2:]]) for r in comparisons]

def revision_payload(root, previous, sources):
    from greenhouse_digital_twin.control.predictive_control_gate import (
        audit_authoritative_source_freshness,evaluate_authoritative_predictive_control_gate)
    before={s['path']:s['sha256'] for s in previous.get('sources',[])}
    now={s['path']:s['sha256'] for s in sources}
    freshness=audit_authoritative_source_freshness(evidence_root=root)
    gate=evaluate_authoritative_predictive_control_gate(evidence_root=root).to_dict()
    bindings={}
    for key,name in LATEST_RESULTS.items():
        obj=json.loads((root/'docs/results'/name).read_text(encoding='utf-8-sig'))
        hashes=obj.get('source_hashes') or obj.get('source_sha256') or obj.get('input_sha256')
        if not isinstance(hashes,dict):continue
        findings=[]
        for path,expected in hashes.items():
            p=(root/'autonomous_greenhouse_challenge4_timeseries'/path if path.startswith('timeseries/') else root/path).resolve()
            if not p.is_relative_to(root) or not isinstance(expected,str):
                findings.append(dict(path=path,status='invalid_binding'));continue
            actual=hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None
            if actual!=expected:findings.append(dict(path=path,status='changed_or_missing'))
        bindings[key]=dict(registered=len(hashes),matches=len(hashes)-len(findings),findings=findings,model_code_bound=any(p.startswith('greenhouse_digital_twin/') for p in hashes),
            boundary='仅核对结果显式登记的文件；不是完整依赖证明或科学验证')
    return dict(review_date_cn='2026-10-20',previous_build_at_utc=previous.get('meta',{}).get('built_at_utc'),
        source_changes=dict(added=sorted(set(now)-set(before)),removed=sorted(set(before)-set(now)),
            changed=sorted(p for p in set(now)&set(before) if now[p]!=before[p])),
        latest_results=LATEST_RESULTS,live_gate=gate,source_freshness=freshness,
        evaluated_at_utc=datetime.now(timezone.utc).isoformat(),result_source_bindings=bindings,
        summary='新增物理候选、观测锚定初值、源码时效门禁，以及T1–T5数据边界和热储能剖面损失。历史结果与当前代码/合成运行分层展示。')
