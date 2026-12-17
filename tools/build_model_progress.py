"""Build a plain-language account of actual subsystem progress and results."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import hashlib
import html
import json
import shutil
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.model_progress_content import GROUPS,SOURCES

OUT=ROOT/'docs/site/model-explained'
EVIDENCE=OUT/'data/progress-evidence'
esc=lambda x:html.escape(str(x),quote=True)
read=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
OBJECTS={}

def number(x,places=2):return f'{x:,.{places}f}'
def bullets(values):return '<ul>'+''.join('<li>'+esc(x)+'</li>' for x in values)+'</ul>'
def table(headers,rows):
    return '<div class="table-scroll"><table><thead><tr>'+''.join('<th scope="col">'+esc(x)+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def note(text):return '<p class="chart-note">'+esc(text)+'</p>'
def bars(title,rows,unit,caption,places=2):
    largest=max([r[1] for r in rows]+[1e-12])*1.06
    return '<figure class="mini-chart"><figcaption>'+esc(title)+'</figcaption>'+''.join('<div class="bar-row"><span>'+esc(label)+'</span><div class="bar-track"><i style="width:'+str(value/largest*100)+'%"></i></div><strong>'+number(value,places)+' <small>'+esc(unit)+'</small></strong></div>' for label,value in rows)+note(caption)+'</figure>'
def tiles(rows,caption=''):
    return '<div class="result-tiles">'+''.join('<div><strong>'+esc(a)+'</strong><span>'+esc(b)+'</span></div>' for a,b in rows)+'</div>'+note(caption) if caption else '<div class="result-tiles">'+''.join('<div><strong>'+esc(a)+'</strong><span>'+esc(b)+'</span></div>' for a,b in rows)+'</div>'

def result_chart(key):
    t=OBJECTS['compare'];all_metrics=t['pooled_metrics']
    if key=='coverage':
        v=OBJECTS['support']['pooled_six_team']
        return bars('发布记录里，有值的行占多少',[('主空气温度',100*v['air_temperature']['coverage_fraction']),('室内光读数',100*v['par']['coverage_fraction']),('一种基质信号',100*v['substrate_permittivity_1']['coverage_fraction']),('植物质量信号',100*v['plant_mass']['coverage_fraction'])],'%','这是是否有发布值的比例，不是准确率；有值也可能异常或派生。一种基质信号不能代表完整根区真值。')
    if key=='control':
        return '<div class="path-results"><div><b>只用发布状态码</b><span>一条CO₂组合路径拒绝计算</span></div><div><b>加入明确假设</b><span>代理＋执行器链运行了5分钟</span></div><div><b>现场控制是否正确</b><span>还没有通过验证</span></div></div>'+note('前两项来自不同的接口检查：拒绝发生于单次组合计算；5分钟运行是单独的模拟控制链。不能合成“现场运行成功率”。')
    if key=='ventilation':
        return bars('同60段、两小时内的湿度误差评分',[(name,all_metrics[m]['120min']['relative_humidity_pct']['pooled_rmse']) for m,name in [('M0','基础方案'),('M1','加共享通风')]],'百分点','两方案都完成60段，这里用全部60段；上方五方案图为兼顾复杂组合，用共同55段，因此数值不同。此处只说明这组固定面积情景变差，不是通风结构在所有参数下的结论。')
    if key=='screens':
        d=OBJECTS['screen'];a=d['six_team_simple_mean_rmse_difference_removed_minus_present'];s=d['six_team_sign_counts_rmse_difference']
        return table(['去掉指定幕面热交换后','平均误差变化','各队方向'],[[name,f'{a[field]:+.3f} {unit}',f"{s[field]['worse_after_edge_removal']}队更差 / {s[field]['better_after_edge_removal']}队更好"] for field,name,unit in [('temperature_c','温度','°C'),('rh_pct','湿度','百分点'),('co2_ppm','CO₂','ppm')]])+note('每队一个选定短窗，6队都完成两种计算。正号是去掉后误差更大；三个单位分别读。暂时删除通量是诊断，不是现场真实干预，也不代表完整幕布功能。')
    if key=='heating':
        h=OBJECTS['heating']['totals']
        return tiles([(f"{h['formula_matches']:,}/{h['formula_pairs']:,}",'完整记录符合派生供热公式')])+bars('同60段、两小时内的温度误差评分',[(name,all_metrics[m]['120min']['temperature_c']['pooled_rmse']) for m,name in [('M0','基础方案'),('M2','加聚合储热')]],'°C','本图用全部60段，上方五方案图用共同55段。多显示小数仅为看出差异，不代表仪器精度。本轮P1储热配置与早先V1储热扩展不是同一试验，不能拼成累计验证。',4)
    if key=='light':
        d=OBJECTS['led']['support_by_minimum_per_state']['5'];z=d['descriptive_cell_median_difference']
        return tiles([(f"{z['positive_strata']}/{d['supported_strata']}",'分组中，高亮时光读数更高'),(f"{d['teams_with_support']}/6",'队有这套规则下的可比记录')],'只看室外很暗、遮光幕基本闭合的记录，按团队/月份/时段等分组，每组两种灯态各至少5条。分组不是独立试验，方向一致不是光效率标定。')
    if key=='co2':
        d=OBJECTS['co2']['historical_meter_branch']
        return bars('一个历史小时的CO₂误差评分',[('不加入该全量边界',d['without_meter_co2_metrics_ppm']['rmse']),('全量剂量边界',d['with_full_meter_co2_metrics_ppm']['rmse'])],'ppm','同一个小时、12个五分钟点；只说明100%剂量输入情景在此处变差，不识别具体错因，也不代表全面验证。')
    if key=='water':
        completed=all_metrics['M4']['120min']['temperature_c']['completed_model_windows'];total=len(t['input_window_registry'])
        return tiles([(str(completed),'段复杂组合完成'),(str(total-completed),'段复杂组合失败'),('4','段管凝结必要条件触发检查')],'前两项是同60段、5秒内部步长的复杂组合，不是凝结模块单独的成功率；4段是另选的触发情景，不能当成实测凝结证据。')
    if key=='root':
        d=OBJECTS['optional']['profiles'];a=d['base_led'];b=d['fogging_scenario'];
        return tiles([(f"{sum(p['status']=='completed_one_interval' for p in d.values())}/{len(d)}",'种配置完成同一5分钟区间'),(f"{b['final_air_temperature_c']-a['final_air_temperature_c']:+.2f}°C",'加雾化情景的末温度差'),(f"{b['final_rh_pct']-a['final_rh_pct']:+.2f}个百分点",'加雾化情景的末湿度差')],'这些是人工动作/参数情景下的模型末状态差，不是与实测比较的误差或已证明的现场效果。所有配置保持未校准/未晋级。')
    if key=='crop':return '<div class="path-results"><div><b>生长与分配</b><span>有候选计算</span></div><div><b>真实植物内部状态</b><span>缺对应确认</span></div><div><b>实际采收与品质</b><span>本轮未可靠验证</span></div></div>'+note('没有独立真实误差结果的地方，不用教学曲线充当成绩。模型计算出的生物量、碳储量与实际采收鲜重是不同对象。')
    if key=='sensors':return '<div class="path-results"><div><b>人工例子里的算法</b><span>能完成估计更新</span></div><div><b>现场延迟与偏差</b><span>还不知道是否对应</span></div><div><b>隐藏状态是否真实</b><span>没有独立确认</span></div></div>'+note('估计器读过测量后更贴近测量，是纠偏表现；不能直接当作没有看后续测量的预测准确度。')
    if key=='engineering':
        p=OBJECTS['bindings']['profiles'];passed=sum(all(x[k]==0 for k in ['missing_binding_paths','runtime_value_mismatches','ambiguous_null_values']) and not x['conflicting_duplicate_parameter_ids'] for x in p.values())
        return tiles([(f'{passed}/{len(p)}','类配置的所检查参数绑定无上述不一致'),('未通过','参数/预测等准入仍受阻'),('未放行','真实温室自动控制')],'参数绑定核对是登记值与运行配置的一致性检查，不是参数校准。整体仍为研究状态。')
    raise ValueError(key)

def group_html(group,i,module_names):
    links=''.join(f'<li><a href="data/progress-evidence/{esc(Path(SOURCES[key]).with_suffix(".md").name)}">{esc(SOURCE_LABELS.get(key,key))}</a></li>' for key in group['sources'])
    name_list='、'.join(module_names[m] for m in group['modules'])
    return f'''<article class="module-group" id="part-{group['id']}" data-search="{esc(group['title']+' '+group['short']+' '+name_list)}">
<div class="module-heading"><div><p class="section-index">部分 {i:02d}</p><h3>{esc(group['title'])}</h3></div><span class="status-tag {group['tone']}">{esc(group['short'])}</span></div>
<p class="role"><strong>它负责什么：</strong>{esc(group['role'])}</p>
<div class="stage-row">{''.join(f'<div><span>{label}</span><strong>{esc(value)}</strong></div>' for label,value in zip(['程序是否具备','实际做过什么','关键参数/定义','真实效果是否确认'],group['state']))}</div>
<div class="module-body"><div><h4>已经做到的事</h4>{bullets(group['done'])}<h4>还没做到、还不确定的地方</h4><p>{esc(group['gap'])}</p></div>
<div class="result-box"><p class="evidence-kind">证据种类 · {esc(group['kind'])}</p><h4>目前的结果，应该这样看</h4><p>{esc(group['result'])}</p>{result_chart(group['chart'])}</div></div>
<div class="connections"><strong>会牵动其他什么部分？</strong><p>{esc(group['impact'])}</p></div>
<div class="use-next"><div><h4>现在可以怎么用</h4><p>{esc(group['use'])}</p></div><div><h4>往前再走一步，需要什么</h4><p>{esc(group['next'])}</p></div></div>
<details class="evidence"><summary>查看本项依据，以及它包含原来的哪些模块</summary><p>包括：{esc(name_list)}。</p><p>以下文件随本页冻结保存。它们是本项判断的依据，不代表每个机制都经过独立现场验证。</p><ul>{links}</ul></details>
</article>'''

SOURCE_LABELS={
 'compare':'同一批60段的五种方案比较（T6）','paired':'逐段配对结果与5段失败清单','support':'六队各通道的实际数据支持','decisions':'各子系统当前建模与停止增加复杂度的判断',
 'optional':'五类可选配置的同区间短跑与触发筛查','co2':'CO₂输入路径、短跑与单小时误差比较','heating':'供热输入到底来自哪里','led':'低室外光照下的LED与光读数对照',
 'vent_support':'迎风/背风窗的可比记录支持','screen':'幕面热交换的六队诊断','bindings':'参数登记与实际配置是否一致','flux':'单次组合计算及其拒绝情况',
 'light_support':'幕位与光照的可比记录支持','m4_fail':'复杂组合的顶部湿度失败解释','placeholder':'基础方案自身仍有哪些先验假设','data_scope':'现有数据的来源、用途和独立性',
 'estimation':'人工数据里的估计器比较','crop_history':'作物边界的合成行为检查'}

def main():
    EVIDENCE.mkdir(parents=True,exist_ok=True)
    before={p.name:sha(p) for p in [OUT/'index.html',OUT/'part-1-overview.html',OUT/'part-2-models.html',OUT/'part-3-results.html']}
    d=read(OUT/'data/explanation.json');names={m['id']:m['name'] for m in d['modules']}
    flattened=[m for group in GROUPS for m in group['modules']]
    assert len(flattened)==len(set(flattened))==32 and set(flattened)==set(names)
    manifest=[]
    for key,name in SOURCES.items():
        p=ROOT/'docs/results'/name;OBJECTS[key]=read(p)
        for original in [p,ROOT/'docs/reports'/Path(name).with_suffix('.md').name]:
            if not original.exists():
                # Older result names do not always have a report. Provide a
                # readable frozen evidence note rather than a broken link.
                target=EVIDENCE/original.name
                target.write_text('# '+SOURCE_LABELS[key]+'\n\n原始结果：['+name+']('+name+')。此结果为较早登记，需按页面所述模式和边界解释。\n',encoding='utf-8')
                continue
            shutil.copy2(original,EVIDENCE/original.name)
            manifest.append(dict(path=original.relative_to(ROOT).as_posix(),frozen='data/progress-evidence/'+original.name,sha256=sha(original)))
    t=OBJECTS['compare'];assert len(t['input_window_registry'])==60 and len(t['matched_completed_window_keys'])==55
    assert t['pooled_metrics']['M4']['120min']['temperature_c']['completed_model_windows']==55
    from greenhouse_digital_twin.control.predictive_control_gate import evaluate_authoritative_predictive_control_gate
    decision=evaluate_authoritative_predictive_control_gate(evidence_root=ROOT).to_dict()
    assert not decision['ready']
    now=datetime.now(timezone(timedelta(hours=8)))
    labels={'M0':'基础方案','M1':'基础＋共享通风','M2':'基础＋聚合储热','M3':'通风＋储热','M4':'多节点复杂组合'}
    compare={m:{h:{k:v['pooled_rmse'] for k,v in values.items()} for h,values in horizons.items()} for m,horizons in t['pooled_metrics_on_M4_completed_window_subset'].items()}
    completions={m:metrics['120min']['temperature_c']['completed_model_windows'] for m,metrics in t['pooled_metrics'].items()}
    payload=dict(schema='model-progress-reader-v1',built_at=now.isoformat(),source_files=manifest,groups=GROUPS,
        module_coverage=flattened,comparison=dict(labels=labels,metrics=compare,completed=completions,all_windows=60,paired_windows=55),gate=decision)
    summary_rows=[[f'<a href="#part-{g["id"]}">{i:02d} · {esc(g["title"])}</a>',esc(g['short']),esc(g['state'][1]),esc(g['state'][3])] for i,g in enumerate(GROUPS,1)]
    score_rows=[[esc(labels[m]),f'{compare[m]["120min"]["temperature_c"]:.3f}',f'{compare[m]["120min"]["relative_humidity_pct"]:.3f}',f'{compare[m]["120min"]["co2_ppm"]:.2f}',f'{completions[m]}/60'] for m in labels]
    initial_bars=bars('共同55段：前两小时内的整体温度误差评分',[(labels[m],compare[m]['120min']['temperature_c']) for m in labels],'°C','所有柱使用同55段，不把不同样本覆盖混成名次；M4另有5段失败。柱从零开始，越短误差评分越低。',3)
    template=(OUT/'assets/progress-template.html').read_text(encoding='utf-8')
    replacements={
        '{{STYLE}}':(OUT/'assets/progress.css').read_text(encoding='utf-8'),
        '{{APP}}':(OUT/'assets/progress.js').read_text(encoding='utf-8'),
        '{{DATE}}':now.strftime('%Y-%m-%d %H:%M')+'（北京时间）',
        '{{OVERVIEW}}':table(['部分','现在做到的程度','实际有过什么检查','当前效果判断'],summary_rows),
        '{{MODULES}}':''.join(group_html(g,i,names) for i,g in enumerate(GROUPS,1)),
        '{{SIDEBAR}}':''.join(f'<a href="#part-{g["id"]}"><small>{i:02d}</small>{esc(g["title"])}</a>' for i,g in enumerate(GROUPS,1)),
        '{{COMPARISON}}':initial_bars,
        '{{SCORES}}':table(['方案','温度评分 °C','湿度评分 百分点','CO₂评分 ppm','全部60段中完成'],score_rows),
        '{{DATA}}':json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')}
    page=template
    for marker,value in replacements.items():assert marker in page,marker;page=page.replace(marker,value)
    assert '{{' not in page
    if (OUT/'simple.html').exists() and not (ROOT/'docs/site/archives/simple-concepts-20261020.html').exists():
        shutil.copy2(OUT/'simple.html',ROOT/'docs/site/archives/simple-concepts-20261020.html')
    for name in ['progress.html','simple.html']:(OUT/name).write_text(page,encoding='utf-8')
    audit=dict(schema='model-progress-reader-audit-v1',built_at=now.isoformat(),html_sha256=sha(OUT/'progress.html'),
        source_files=manifest,groups=len(GROUPS),covered_modules=flattened,compared_windows=60,common_scored_windows=55,
        preserves_failed_windows=True,gate_ready=decision['ready'],interpretation='Document evidence/coverage checks; not scientific model validation.')
    (OUT/'data/progress-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    assert all(sha(OUT/name)==value for name,value in before.items())
    assert all(sha(OUT/item['frozen'])==item['sha256'] for item in manifest)
    print(json.dumps(dict(html=str(OUT/'progress.html'),bytes=(OUT/'progress.html').stat().st_size,groups=len(GROUPS),modules=len(flattened),sources=len(manifest),gate_ready=False)))

if __name__=='__main__':main()
