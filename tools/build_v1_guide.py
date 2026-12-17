"""Build an offline V1 explanation from code, frozen tests and read-only data.

Does not run any simulator, fit parameters, or modify model/results inputs.
"""
from collections import Counter
from dataclasses import asdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
import hashlib
import html
import json
import math
import shutil
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.v1_guide_content import MODULES, PARAM_LABELS, parameter_role
from greenhouse_digital_twin.calibration.parameter_registry import default_registry
from greenhouse_digital_twin.calibration.runtime_parameters import simulator_parameters_from_registry
from greenhouse_digital_twin.data.agc_adapter import observation_to_state
from experiments.profile_thermal_storage_t5 import prepare_data

OUT = ROOT/'docs/site/model-explained'
EVIDENCE = OUT/'data/v1-evidence'
ASSETS = OUT/'assets'
BENCH = 'agc_minimum_model_frozen_windows_t6_20261021_r3'
REPORTS = {
    BENCH:'当前代码、5 秒内部步长的 60 窗对照',
    'agc_t6_current_source_minimum_model_reconciliation_20261021_r1':'相同配置源码复核与步长敏感性',
    'agc_existing_data_minimum_model_recommendation_20261021_r1':'现有数据下的最低复杂度选择',
    'agc_v1_observed_replay_process_activation_20261021_r2':'发布通道与 V1 运行入口',
    'agc_v1_hidden_state_reinitialization_20261021_r1':'缺测植物/根区先验与历史段重置',
    'agc_v1_replay_missing_actuator_fallbacks_20261020_r1':'设备缺测与旧版零回退检查',
    'agc_t7_v1_placeholder_flux_ablation_20261020_r1':'历史占位机制关闭敏感性（非最新源码复跑）',
    'agc_t7_heating_input_provenance_20261020_r1':'供热字段的派生来源',
}
FIELDS = {'temperature_c':('温度','°C',3),'relative_humidity_pct':('相对湿度','个百分点',3),'co2_ppm':('CO₂','ppm',2)}
LABELS = {'M0':'V1 基础版','M1':'V1＋共享通风','M2':'V1＋聚合蓄热','M3':'通风＋蓄热','M4':'复杂整合版'}
esc = lambda v:html.escape(str(v),quote=True)
read = lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
sha = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()

def table(headers,rows,cls=''):
    return f'<div class="table-wrap {cls}"><table><thead><tr>'+''.join('<th scope="col">'+esc(h)+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(c)+'</td>' for c in row)+'</tr>' for row in rows)+'</tbody></table></div>'

def bullets(items):return '<ul>'+''.join('<li>'+x+'</li>' for x in items)+'</ul>'
def callout(title,text,tone='note'):return f'<aside class="callout {tone}"><strong>{title}</strong><p>{text}</p></aside>'
def section(id,title,subtitle,body):return f'<section id="{id}" class="chapter"><p class="eyebrow">{subtitle}</p><h2>{title}</h2>{body}</section>'
def bar_chart(rows,unit,caption):
    mx=max(v for _,v in rows)*1.08
    return '<figure class="bars">'+''.join(f'<div class="bar-row"><span>{esc(k)}</span><div class="track"><i style="width:{v/mx*100:.3f}%"></i></div><b>{v:.3f} <small>{unit}</small></b></div>' for k,v in rows)+f'<figcaption>{caption}</figcaption></figure>'

def pool(windows,horizon,metric):
    values=[r['metrics'][horizon][metric] for r in windows]
    n=sum(x['n'] for x in values)
    return math.sqrt(math.fsum(x['n']*x['rmse']**2 for x in values)/n)

def source_view(original,target):
    raw=original.read_text(encoding='utf-8-sig')
    lines='\n'.join(f'<span class="line" id="L{i}"><a href="#L{i}">{i}</a> {esc(v)}</span>' for i,v in enumerate(raw.splitlines(),1))
    target.write_text('<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+esc(original.name)+'</title><style>body{margin:24px;font:16px/1.65 Consolas,monospace;background:#f8f7f1;color:#172d2a}h1{font:24px/1.4 sans-serif;overflow-wrap:anywhere}pre{white-space:pre-wrap;overflow-wrap:anywhere}.line{display:block}.line:target{background:#ffe7a1}.line a{color:#7b847d;text-decoration:none;display:inline-block;min-width:4ch}p{font:15px/1.7 sans-serif}</style><h1>'+esc(original.relative_to(ROOT).as_posix())+'</h1><p>本页冻结副本，仅作说明依据。SHA-256：'+sha(original)+'</p><pre>'+lines+'</pre></html>',encoding='utf-8')

def persistence(bench):
    data,weather,check=prepare_data()
    assert not check['mismatches'],check
    assert check['hashes']==bench['input_hashes'], 'Benchmark/data hashes differ'
    by_window={}
    for item in bench['input_window_registry']:
        team=item['team'];start=datetime.fromisoformat(item['start_utc']);key=team+'|'+start.isoformat()
        assert item['input_eligibility']['eligible']
        first=observation_to_state(data[team][start])
        initial={'temperature_c':first.air_temperature_c,'relative_humidity_pct':first.diagnostics['relative_humidity_pct'],'co2_ppm':first.co2_ppm}
        errors={m:[] for m in FIELDS}
        for i in range(1,25):
            target=observation_to_state(data[team][start+timedelta(minutes=i*5)])
            actual={'temperature_c':target.air_temperature_c,'relative_humidity_pct':target.diagnostics['relative_humidity_pct'],'co2_ppm':target.co2_ppm}
            for m in FIELDS:errors[m].append(initial[m]-actual[m])
        by_window[key]={'status':'completed','metrics':{}}
        for mins in [15,30,60,120]:
            n=mins//5
            by_window[key]['metrics'][f'{mins}min']={m:{'n':n,'rmse':math.sqrt(math.fsum(x*x for x in errors[m][:n])/n)} for m in FIELDS}
    pooled={h:{m:pool(list(by_window.values()),h,m) for m in FIELDS} for h in ['15min','30min','60min','120min']}
    return dict(method='Keep each window-start observed T/RH/CO2 constant for all 24 future points. No rolling update, no model simulation, no fit. Same 60 manifested windows and prefix pooling as T6.',scope='New descriptive arithmetic for this document, not independent validation or an archived T6 model run.',data_hashes=check['hashes'],windows=by_window,pooled=pooled)

def main():
    OUT.mkdir(parents=True,exist_ok=True);EVIDENCE.mkdir(parents=True,exist_ok=True)
    bench=read(ROOT/f'docs/results/{BENCH}.json')
    frozen={};records=[]
    def freeze(p):
        rel=p.relative_to(ROOT).as_posix()
        if rel in frozen:return frozen[rel]
        dest=EVIDENCE/(rel.replace('/','__'))
        shutil.copy2(p,dest)
        view=dest.with_name(dest.name+'.html');source_view(p,view)
        href='data/v1-evidence/'+view.name
        records.append(dict(source=rel,frozen='data/v1-evidence/'+dest.name,view=href,sha256=sha(p)))
        frozen[rel]=href
        return href
    all_code=sorted({p for module in MODULES for p in module['sources']}|{'greenhouse_digital_twin/calibration/runtime_parameters.py','greenhouse_digital_twin/calibration/parameter_registry.py','experiments/run_minimum_model_frozen_windows_t6.py','experiments/profile_thermal_storage_t5.py'})
    for p in all_code:freeze(ROOT/p)
    for stem in REPORTS:
        freeze(ROOT/f'docs/results/{stem}.json')
        report=ROOT/f'docs/reports/{stem}.md'
        if report.exists():freeze(report)
    freeze(ROOT/'docs/data_manifest.json')
    registry=default_registry().to_dict();runtime=asdict(simulator_parameters_from_registry())
    assert {x['name'] for x in registry['parameters']}==set(PARAM_LABELS)
    assert len(registry['parameters'])==78
    calibrated=sum(x['calibrated'] for x in registry['parameters']);assert calibrated==0
    counts=Counter(x['status'] for x in registry['parameters'])
    for name,obj in [('runtime-profile',runtime),('registry',registry)]:
        (EVIDENCE/f'{name}.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
    naive=persistence(bench)
    (EVIDENCE/'same-window-persistence.json').write_text(json.dumps(naive,ensure_ascii=False,indent=2),encoding='utf-8')
    results=bench['results_by_model_and_window'];m0=results['M0'];assert len(m0)==60 and all(x['status']=='completed' for x in m0.values())
    keys=[k for k,v in results['M4'].items() if v['status']=='completed'];assert len(keys)==55
    matched={model:{h:{m:pool([windows[k] for k in keys],h,m) for m in FIELDS} for h in ['15min','30min','60min','120min']} for model,windows in results.items()}
    baseline={h:{m:v['pooled_rmse'] for m,v in ms.items()} for h,ms in bench['pooled_metrics']['M0'].items()}
    for h in baseline:
        for m in FIELDS:assert abs(baseline[h][m]-pool(list(m0.values()),h,m))<1e-10
    runtime_provenance=bench['runtime_provenance']
    hash_map=runtime_provenance.get('runtime_source_sha256',runtime_provenance.get('source_sha256',{}))
    # Provenance schema is explicitly inspected, not guessed as a freshness verdict.
    if not hash_map:
        for k,v in runtime_provenance.items():
            if isinstance(v,dict) and any(str(x).endswith('.py') for x in v):hash_map=v;break
    drift=[p for p,digest in hash_map.items() if p.startswith(('greenhouse_digital_twin/','experiments/')) and (not (ROOT/p).exists() or sha(ROOT/p)!=digest)]
    assert hash_map,'Missing runtime source hashes'
    now=datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')
    payload=dict(schema='v1-reader-guide-v1',built_at=now,benchmark=BENCH,baseline=baseline,matched=matched,persistence=naive['pooled'],labels=LABELS,common_windows=55,total_windows=60,registry=registry,runtime=runtime,source_drift_from_test=drift,source_files=records,window_scores={k:v['metrics'] for k,v in m0.items()},failed_m4=[k for k,v in results['M4'].items() if v['status']!='completed'])
    chapters=[]
    chapters.append(section('start','先知道 V1 到底是什么','01 / 阅读入口',
        '<p class="lead">V1 是一个用于研究的温室计算器：给它起始状态、天气和设备运行情况，它就按明确公式计算后面的温度、湿度、CO₂，以及简化的光、植物和根区变化。</p>'
        +callout('现在最重要的结论','它在当前固定窗口对照中优于复杂整合版，适合保留作历史回放参照。但它仍含大量未校准先验，也没有因此成为能可靠预测未来、优化产量或控制真实温室的数字孪生。','warning')
        +'<div class="three"><div><b>会算什么</b><p>一个室内温度、一个空气含湿比、一个 CO₂ 浓度；光按当步输入算；根区和植物作简化反馈。</p></div><div><b>为什么比较简单</b><p>不分别求玻璃、叶片、地板和上层空气的温度。把复杂过程压缩进有效热容量、换气和经验系数。</p></div><div><b>“简单”不等于全是实测</b><p>参数少也可能有补偿误差。数据初始化值只是有数据依据的起点，仍需正式辨识和验证。</p></div></div>'
        +table(['你看到的名称','本页具体指什么'],[['V1 软件','当前工作区中兼容 V1 的单区气候、设备、根区、作物和外围功能。'],['M0 测试配置','由 default_registry() 构造，旧通风/旧供热映射，额外结构关闭；主测试内部步长为 5 秒。'],['V1 扩展或候选','代码里可以有额外蓄热、共享通风、两区 CO₂ 等；本页主公式只解释默认 M0，不把关闭候选说成已启用。']])
        +'<h3>先看一眼实际成绩</h3>'+table(['前两小时内的综合误差','V1 完整60窗','保持起点读数不变'],[[label,f'{baseline["120min"][m]:.{places}f} {unit}',f'{naive["pooled"]["120min"][m]:.{places}f} {unit}'] for m,(label,unit,places) in FIELDS.items()])
        +'<p>误差越小越好。V1 温度只略优于保持原值，湿度和 CO₂ 反而更差。因此它目前是参照基线，尚未展示全面优于朴素方法的能力。评分方法、窗口范围与完整对照见<a href="#results">实际成绩</a>。</p>'
        +'<p class="small">阅读顺序：先看构成图与两种运行方式 → 阅读每个模块 → 看成绩及朴素基线 → 按需要查询参数和原始依据。公式中“默认”均指本页冻结的注册配置。</p>'))
    diagram='''<div class="system-map" aria-label="V1 模块关系图">
      <div class="map-top"><div>室外天气<span>温度 · 湿度 · 辐射 · 风</span></div><div>设备运行<span>供热 · 窗 · 幕 · 灯 · CO₂ · 灌溉</span></div></div>
      <p class="arrow">↓ 输入经过单位与语义换算 ↓</p>
      <div class="map-core"><p>温室内部 · 一个混合空气区</p><div><a href="#heat">热量账 → 温度</a><a href="#water">水分账 → 含湿比 → RH</a><a href="#co2">气体账 → CO₂</a></div></div>
      <p class="arrow">↕ 蒸腾带水与潜热 · 光影响吸收与生长 ↕</p>
      <div class="map-bottom"><a href="#light">太阳 / 幕 / LED<span>给出入射光和热</span></a><a href="#crop">植物<span>生物量 ↔ 叶面积</span></a><a href="#root">根区水桶<span>供水 → 水分胁迫</span></a></div>
      <p class="small">外围：规则控制器可以读取状态再发动作；可选校正器可读取测量纠偏。主测试走历史设备边界，没有使用逐步校正。</p></div>'''
    chapters.append(section('structure','各部分怎样连接','02 / 构成与关系',diagram+
        table(['保留的量','白话解释','怎样得到'],[['T：空气温度','温室整体有多热','热量收支积分'],['w：空气含湿比','每公斤干空气带多少水','水分收支积分；RH 从 T、w 换算'],['c：CO₂ 浓度','空气中 CO₂ 有多少','气体源汇积分'],['I：室内入射光','太阳和灯照进来的光','当前输入直接计算，不是独立积分状态'],['θ、B、L','根区含水、生物量、叶面积','简化储水/生长更新，缺测时使用明确先验'],['管温与动作记忆','设备走到了什么位置','命令路径计算；历史回放使用已记录设备结果']])
        +'<h3>一个动作，通常不只影响一项结果</h3><div class="chains"><p><b>开窗</b> → 改变热交换、水交换、气体交换 → 温湿度和 CO₂ 都可能变；方向取决于室内外差异。</p><p><b>开灯</b> → 增加入射光和模型热负荷 → 改变温度、光合消耗和生长 → LAI 再影响吸光与蒸腾。</p><p><b>拉幕</b> → 降低太阳入射，同时改变围护散热 → 可能保温，也可能减少白天得热。</p><p><b>浇水</b> → 改变根区水分 → 影响蒸腾 → 同时影响空气水分和潜热。</p></div>'))
    chapters.append(section('modes','有两种运行方式，成绩不能混读','03 / 运行边界',
        '<div class="two"><article class="mode"><p class="eyebrow">本页主成绩使用</p><h3>历史设备输出回放</h3><p>起始室内测量 → 真实历史天气＋发布设备结果 → 物理公式 → 后续计算状态 → 与记录比较。</p><p>不重建当时下了什么命令，不模拟那层设备响应。每窗只直接初始化一次，不在窗内把室内状态拉回实测。</p></article><article class="mode"><p class="eyebrow">软件另有此功能</p><h3>规则控制闭环</h3><p>目标设定 → 简单规则发命令 → 设备限幅/响应 → 气候计算 → 状态反馈 → 再发命令。</p><p>这是自己写的透明控制基线，不是 AGC 团队原控制器。这里没有给出它优于现场策略的分数。</p></article></div>'
        +callout('还有一层容易忽略的信息依赖','历史天气和设备运行结果都是后来已经知道的记录；供热代理还由实测管温/室温推导。因此，“没有逐步状态纠偏”不等于所有后续测量信息都被隔绝，更不等于真实上线预测。','warning')
        +'<h3>一次 5 分钟计算，内部做了什么？</h3><ol class="steps"><li><b>读取边界：</b>拿到这一段天气、窗幕灯位、供热代理、CO₂ 剂量和灌溉时长。</li><li><b>换算输入：</b>区分热功率、光强、气体质量和水量；保留来源与假设。</li><li><b>切成小步：</b>本次测试用 5 秒，5 分钟共 60 小步；软件注册默认是 30 秒。</li><li><b>算源汇：</b>通风、光、热、蒸腾、凝结、施气与吸收；求温度、含湿比、CO₂ 的新值。</li><li><b>更新反馈：</b>根区水量、简化生物量与 LAI，留到后续小步使用。</li><li><b>记录结果：</b>输出状态、来源、通量、限幅与余额诊断；用下一条记录评分。</li></ol>'))
    modules=[]
    for i,module in enumerate(MODULES,1):
        eq=''.join(f'<div class="equation"><h4>{esc(name)}</h4><p class="formula">{esc(formula)}</p><p>{esc(explanation)}</p></div>' for name,formula,explanation in module['equations'])
        refs=' · '.join(f'<a href="{frozen[p]}">{esc(Path(p).name)}</a>' for p in module['sources'])
        modules.append(f'''<article class="module" id="{module['id']}"><div class="module-title"><span>{i:02d}</span><div><p class="eyebrow">{module['tag']}</p><h3>{module['title']}</h3></div></div>
        <p class="plain">{module['plain']}</p><p class="io">{module['io']}</p>{eq}
        {callout('代入数字，理解量级',module['example'],'example')}
        <div class="two"><div><h4>参数怎样选的</h4><p>{module['params']}</p><h4>怎样影响其他部分</h4><p>{module['interaction']}</p></div><div><h4>现在有怎样的结果</h4><p>{module['evidence']}</p><h4>还不能说明什么</h4><p>{module['limit']}</p></div></div>
        <details><summary>查看这部分的代码依据</summary><p>{refs}</p><p class="small">打开的是本页构建时冻结的可读副本。完整源码身份与结果范围见末尾证据区。</p></details></article>''')
    chapters.append(section('modules','逐个拆开：原理、公式、参数、交互与现状','04 / 十个部分','<p>每部分先用白话解释，再列当前公式。<b>这些是代码正在计算的关系；写出公式本身不等于该关系已在 AGC 上验证。</b></p>'+''.join(modules)))
    rows=[]
    for h,ms in baseline.items():rows.append([h.replace('min',' 分钟'),*(f"{ms[m]:.{FIELDS[m][2]}f}" for m in FIELDS),str(60*int(h[:-3])//5),'60/60'])
    score=table(['累计评分范围','温度 RMSE °C','RH RMSE 百分点','CO₂ RMSE ppm','每项计分点数','完成窗口'],rows)
    persistence_rows=[]
    for h in baseline:
        for m,(label,unit,places) in FIELDS.items():
            b=baseline[h][m];p=naive['pooled'][h][m]
            persistence_rows.append([h.replace('min',' 分钟'),label,f'{b:.{places}f}',f'{p:.{places}f}',f'{(b/p-1)*100:+.1f}%'])
    winners=[FIELDS[m][0] for m in FIELDS if baseline['120min'][m]<naive['pooled']['120min'][m]]
    worse=[FIELDS[m][0] for m in FIELDS if baseline['120min'][m]>=naive['pooled']['120min'][m]]
    naive_summary='前两小时汇总中，V1 比“保持起点不变”误差更小的项目：'+('、'.join(winners) or '没有')+'；误差更大的或持平的项目：'+('、'.join(worse) or '没有')+'。'
    results_body='<p class="lead">首先看 V1 自己的完整 60 窗成绩。下面再问两个不同的问题：它比复杂版如何？它比“什么也不算，保持原值”如何？</p>'
    results_body+=callout('这轮试验具体怎么做','6 个隔间 × 10 个预先固定的日历起点 = 60 个两小时窗口。每窗有 24 个五分钟转移。真实历史天气与设备结果已知，起点室内观测初始化；窗口内无直接室内状态校正。所有队伍和日期曾用于项目开发，因此仍是内部历史检查。')
    results_body+='<h3>完整 60 窗：V1 的误差随评分范围怎样变化</h3>'+score
    results_body+='<p>“120 分钟”是把前 5、10、…、120 分钟的误差合在一起，<b>不是只看第 120 分钟的终点误差</b>。15/30/60/120 分钟的样本互相包含，不是独立重复试验。</p>'
    results_body+=callout('RMSE 应该怎样读','RMSE = √[Σ(计算值−记录值)² / 计分点数]。它对大偏差更敏感，保留原单位；不是准确率，也不是置信区间。分数 1.55°C 不代表每一次恰好偏 1.55°C，更不代表“95% 的误差都在此范围”。')
    results_body+='<div class="controls"><label>查看哪种结果 <select id="result-metric">'+''.join(f'<option value="{m}">{label}（{unit}）</option>' for m,(label,unit,_) in FIELDS.items())+'</select></label><label>评分范围 <select id="result-horizon">'+''.join(f'<option value="{i}min"'+(' selected' if i==120 else '')+f'>前 {i} 分钟内</option>' for i in [15,30,60,120])+'</select></label></div><div id="result-chart" aria-live="polite">'+bar_chart([('V1 完整60窗',baseline['120min']['temperature_c']),('保持起点不变',naive['pooled']['120min']['temperature_c'])],'°C','同一批60窗，越短越好；两者都从零画起。')+'</div>'
    results_body+='<h3>加一道更基本的检验：是否胜过保持原值？</h3><p>例如起点 20°C，就让后面两小时一直报 20°C；湿度、CO₂ 同理。这里<b>不每五分钟重新读取起点</b>，并非一步滚动基线。本页只读取同一批原始记录做算术，没有重跑 V1 或拟合参数。</p>'+callout('本页新增的同窗算术结果',naive_summary,'warning')+table(['累计范围','变量','V1 RMSE','保持起点不变 RMSE','V1 相对误差变化'],persistence_rows)+'<p class="small">相对变化=(V1/保持原值−1)×100%；正数更差，负数更好。不同变量单位各自读。未做独立统计显著性或实际控制价值判定；朴素方法也不是实际预测验收标准。</p>'
    compare_rows=[[LABELS[model],*(f'{matched[model]["120min"][m]:.{FIELDS[m][2]}f}' for m in FIELDS),'55/60' if model=='M4' else '60/60'] for model in LABELS]
    results_body+='<h3>再与复杂模型比较：必须用共同成功的 55 窗</h3>'+table(['配置','温度 °C','RH 百分点','CO₂ ppm','原60窗中完成'],compare_rows)+'<p>这张表所有误差都只用同一批共同 55 窗；完成数另列原始 60 窗覆盖。因此它与上面的 V1 完整 60 窗数字不同。复杂整合版另外 5 窗失败不能从评价中消失。</p>'+callout('结论的准确表述','V1 在这批配置的对照中优于复杂整合版；加入聚合蓄热与 V1 基本持平。这个相对优势既不能证明 V1 所有机制正确，也不能证明它比所有简单预测方法都好。','warning')
    chapters.append(section('results','结果到底怎样：三种角度一起看','05 / 真正的成绩',results_body))
    teams=sorted({k.split('|')[0] for k in m0})
    teams_rows=[[t,'10/10',*(f'{pool([v for k,v in m0.items() if k.startswith(t+"|")],"120min",m):.{FIELDS[m][2]}f}' for m in FIELDS)] for t in teams]
    worst=sorted(m0,key=lambda k:m0[k]['metrics']['120min']['temperature_c']['rmse'],reverse=True)[:5]
    worstrows=[[esc(k.replace('|',' · ')),*(f'{m0[k]["metrics"]["120min"][m]["rmse"]:.{FIELDS[m][2]}f}' for m in FIELDS)] for k in worst]
    heat_rows=[]
    for t in teams:
        cells=[]
        for k in [x for x in m0 if x.startswith(t+'|')]:
            v=m0[k]['metrics']['120min']['temperature_c']['rmse'];cells.append(f'<td style="--level:{min(1,v/4.5):.3f}" title="{esc(k)}：{v:.3f}°C">{v:.2f}</td>')
        heat_rows.append('<tr><th scope="row">'+t+'</th>'+''.join(cells)+'</tr>')
    starts=bench['window_design']['starts_utc'];dateheads=[datetime.fromisoformat(x).strftime('%m-%d %Hh') for x in starts]
    heatmap='<div class="table-wrap"><table class="heatmap"><thead><tr><th>隔间 / UTC起点</th>'+''.join('<th>'+x+'</th>' for x in dateheads)+'</tr></thead><tbody>'+''.join(heat_rows)+'</tbody></table></div>'
    chapters.append(section('variation','平均数之外：哪些时段更难','06 / 覆盖与差异',
        '<p>60 窗全部跑完，只说明这批窗口没有中止。它不是 100% 准确率。各隔间和各时段的误差可能不同，不应该只看一个总数。</p>'+table(['隔间','完成','温度 RMSE °C','RH RMSE 百分点','CO₂ RMSE ppm'],teams_rows)
        +'<h3>60 个窗口的温度误差地图</h3><p class="small">每格是该窗口前两小时内的温度 RMSE（°C），颜色越深误差越大。颜色统一按 0～4.5°C 标度，超过上端饱和，精确数值保留；时间使用 UTC，不是北京时间。</p>'+heatmap
        +'<h3>按温度误差排序，最差的 5 窗</h3>'+table(['隔间 · 窗口 UTC 起点','温度 °C','RH 百分点','CO₂ ppm'],worstrows)
        +'<p>这是温度排序，不能把它当成湿度或 CO₂ 的最差名单。我们只展示已有逐窗汇总；没有把这些汇总数编造成连续预测曲线。1,440 个计分点在窗口内相关，也不等于 1,440 次独立试验。</p>'))
    ablation=read(ROOT/'docs/results/agc_t7_v1_placeholder_flux_ablation_20261020_r1.json')
    ablationrows=[]
    aliases={'M0_V1_baseline':'旧检查中的 V1','M0_no_irrigation_duration_to_mass':'关闭时长→供水','M0_no_crop_transpiration_or_CO2_uptake':'关闭蒸腾＋CO₂吸收','M0_no_LED_heat_partition':'关闭灯热分配','M0_no_screen_thermal_attenuation':'关闭幕布热损折减','M0_all_four_placeholder_effects_off':'四组效应同时关闭'}
    for key,data in ablation['summaries'].items():
        ms=data.get('120min',data.get('pooled_metrics',{}).get('120min',{}))
        if not ms:
            for val in data.values():
                if isinstance(val,dict) and '120min' in val:ms=val['120min'];break
        assert ms,(key,list(data))
        ablationrows.append([aliases[key],*(f'{ms[m]["rmse"]:.{FIELDS[m][2]}f}' for m in FIELDS)])
    chapters.append(section('evidence','每部分做到哪一步，哪些仍没有答案','07 / 证据分层',
        table(['部分','目前已经具备','缺少什么确认'],[['核心气候','明确收支公式、60 窗无直接纠偏的条件回放','独立未来预测、多变量正式验收、各源汇单独真值'],['通风','窗位/风速/温差经验映射；湿度独立增益','实际换气量、窗面积和系数辨识'],['供热','区间派生代理优先，管温代理回退','独立热量计、循环泵/流量/供回水等完整依据'],['光与幕','输入到入射光、太阳热和折减关系','同窗 PAR 成绩、独立光学与灯效率校准'],['蒸腾/凝结','水质量与潜热耦合、空气饱和处理','独立蒸腾量、表面凝结量与位置'],['CO₂','剂量换算、通风交换、简化消耗','真实施放时序、有效混合、作物吸收'],['根区/植物','有界水桶与简化 LAI/生物量反馈','水量和内部状态真值、实际果实产量/品质'],['设备/控制','限幅响应、规则反馈与可选校正','原命令响应识别、真实策略和现场控制收益']])
        +'<h3>关闭某些机制，结果会不会变？</h3><p>下面是 <b>10 月 20 日保存的占位机制敏感性</b>，用同 60 窗、5 秒内部步长。它保留为历史诊断，不冒充今天所有代码分支重新验证。关闭过程只是模型算例，不表示现场确实没有该过程。</p>'+table(['历史情景','温度 RMSE °C','RH RMSE 百分点','CO₂ RMSE ppm'],ablationrows)
        +'<p>这些设置对当前两小时气候输出的影响有大有小，还会出现某项变好、另一项变差。<b>没有明显影响可能意味着短窗不敏感、输入太弱或过程被其他假设遮蔽，不能直接认定模块无用或参数正确。</b></p>'
        +callout('初始化先验也属于模型假设','缺测时填入 LAI=1、生物量 0.05 kg/m²、根区含水 0.15。主测试每窗起点会填；历史全连续段回放审计重建了 18 个有效初始化段，会在段断开后再次填入。18 是另一套历史全段审计分母，不是本页 60 窗中断了 18 次。','warning')
        +'<h3>V1 暂时不承担的任务</h3>'+bullets(['不能从当前成绩推出全年能耗、采收鲜重、品质或利润可靠。','没有完整 EC/pH、养分、果实分配与成熟模型。','没有默认多温度节点、玻璃表面凝结与完整辐射网络；可选候选必须另标。','主测试没有确认设定值→真实控制器→设备的完整链，也没有证明接入现场安全有效。','没有为本轮结果给出独立外部测试、预注册实际改善阈值或正式统计置信区间。'])))
    parameter_rows=[]
    for item in registry['parameters']:
        name=item['name'];role,note=parameter_role(name);status={'placeholder':'先验 / 占位','data_initialized':'数据初始化','diagnostic_boundary':'诊断边界','calibrated':'已校准'}[item['status']]
        parameter_rows.append([f'<b>{PARAM_LABELS[name]}</b><code>{name}</code>',f'{item["value"]:.9g}<br><small>{esc(item["unit"])}</small>',status,esc(role),f'{esc(note)}<details><summary>登记来源与范围</summary><p>{esc(item["source"])}</p><p>{esc(item["evidence"])}</p><p>注册范围：{item["lower_bound"]}～{item["upper_bound"]}；作用域：{esc(item["scope"])}。范围是软件登记边界，不是统计置信区间。</p></details>'])
    chapters.append(section('parameters','参数是怎样设计的：全部 78 项可查','08 / 参数与配置',
        f'<p>以下直接读取当前 <code>default_registry()</code>，不是手写一份可能与运行配置不同的表。本次共 <b>78 项：{counts["data_initialized"]} 项数据初始化，{counts["placeholder"]} 项先验/占位，正式 calibrated=True 为 {calibrated} 项。</b>基础物性也被保守登记为占位，这不表示物性定律有误，而是没有把 AGC 场景校准凭空算作完成。</p>'
        +'<div class="three"><div><b>物性与单位换算</b><p>空气密度、比热、潜热、气压等来自工程先验。它们帮助保证量纲明确，也受有效体积等场景假设影响。</p></div><div><b>结构与设备先验</b><p>有效热容量、围护热损、通风系数、幕布折减、流率和响应时间。它们需要场景约束，不能因“参数在范围内”就认定真实。</p></div><div><b>数据初始化</b><p>光映射、太阳得热、湿度增益、剂量映射等有早期数据诊断依据。但没有完成正式联合校准与独立验收。</p></div></div>'
        +callout('一处默认值很容易看错','直接调用 ClimateParameters() 时 heat_emission_gain=1；通过默认注册表构造的本页 M0 则为 0，因此室外长波通量默认不贡献室内热。说明 V1 必须交代“怎么构造配置”，不能只抄类定义。')
        +'<label class="search-label" for="parameter-search">查找参数（中文名称、英文名、用途）<input id="parameter-search" type="search" placeholder="例如：通风、thermal、CO₂、先验"></label><p id="parameter-count" aria-live="polite">显示 78 / 78 项</p><div id="parameter-table">'+table(['参数','默认数值 / 单位','证据状态','主回放中的作用','如何理解'],parameter_rows)+'</div><p id="parameter-empty" hidden>没有匹配项，可清空搜索重新查看。</p>'
        +'<h3>还有一些配置不是这 78 个注册数值</h3>'+table(['配置或初值','当前默认','本页主测试'],[['内部步长','30 秒','改为 5 秒；外部记录间隔 300 秒'],['供热边界','优先发布派生代理','同默认；不能与管温回退叠加'],['额外热结构 / 作用模型','结构 disabled，通风/供热/幕均 legacy','保持默认；可选候选不算入 M0'],['室外 CO₂','420 ppm 假设','不是天气传感器真值'],['CO₂ 区间分配 / 状态码门控','uniform / false','同默认'],['初始 LAI / 生物量 / 根区水分','缺测填 1 / 0.05 kg/m² / 0.15','每窗起点明确初始化'],['规则目标 / 校正增益','19°C / 22°C / 800 ppm / RH85%；校正增益 0.25','规则控制器和逐步校正未启用']])
        +'<p>完整嵌套配置可下载：<a href="data/v1-evidence/runtime-profile.json">软件默认运行配置 JSON</a> · <a href="data/v1-evidence/registry.json">78 项注册表 JSON</a>。结构候选虽然保存在软件配置中，关闭时不应画成正在工作的温室内部节点。</p>'))
    source_rows=[]
    for stem,label in REPORTS.items():
        report=f'docs/reports/{stem}.md';data=f'docs/results/{stem}.json'
        source_rows.append([esc(label),f'<a href="{frozen.get(report,frozen[data])}">可读说明</a> · <a href="{frozen[data]}">完整结果</a>',esc(stem)])
    drift_text='本页构建时，所检查的项目运行源码哈希与主测试记录一致。' if not drift else '本页构建时发现与主测试记录不同的源码：'+esc('、'.join(drift))+'。公式按本页冻结代码解释，成绩仅属于已记录测试配置；不得当成变更后重新验证。'
    chapters.append(section('sources','依据、可复核性与使用边界','09 / 版本身份',
        f'<p>本页构建时间：<b>{now}</b>。主成绩固定读取 <code>{BENCH}</code>，不是每次打开页面自动读取“最新”文件。本页不重跑模型、不拟合参数、不修改原始数据与运行代码。</p>'+callout('代码身份检查',drift_text,'note' if not drift else 'warning')
        +table(['依据','打开冻结副本','结果标识'],source_rows)
        +'<p>本页新增的“保持起点不变”结果保存在 <a href="data/v1-evidence/same-window-persistence.json">同窗朴素基线 JSON</a>；这里只用现有原始数据进行逐窗算术，7 个输入 CSV 的哈希与主测试及 manifest 匹配。模型结果保持原样。</p>'
        +'<p>可下载本页 <a href="data/v1-guide-audit.json">来源哈希与构建清单</a>。代码证据在每个模块末尾可直接阅读；网页主体、图表数据、公式和参数均已内嵌，无需联网。证据副本随离线包提供。</p>'
        +'<h3>现在怎样使用 V1 更合适</h3>'+bullets(['把它作为可追踪的历史回放和候选比较基准，保留原配置与原结果。','使用同一批时间窗、相同输入、相同初态与步长比较候选；把失败、分母和所有输出一起列出。','先检查字段语义、信息可得性与朴素基线，再谈新增机制是否有预测收益。','新增模块需要明确数据约束和稳定收益；不能用更多公式、更多参数或更多通过检查代替实际准确度。'])
        +'<p class="closing">可以把 V1 理解为一本能逐项查账的温室草稿账本：账目结构已经有了，部分数字仍是假设，成绩也需要与简单参照和真实任务要求一起判断。</p>'))
    toc=[('start','V1 是什么'),('structure','构成与关系'),('modes','两种运行方式'),('modules','十部分原理公式'),('results','实际成绩'),('variation','隔间与时段差异'),('evidence','做到什么程度'),('parameters','全部参数'),('sources','依据与版本')]
    nav=''.join(f'<a href="#{id}"><small>{i:02d}</small>{title}</a>' for i,(id,title) in enumerate(toc,1))
    template=(ASSETS/'v1-template.html').read_text(encoding='utf-8')
    values={'{{STYLE}}':(ASSETS/'v1.css').read_text(encoding='utf-8'),'{{SCRIPT}}':(ASSETS/'v1.js').read_text(encoding='utf-8'),'{{NAV}}':nav,'{{CONTENT}}':''.join(chapters),'{{DATE}}':now[:10],'{{PARAMCOUNT}}':str(len(registry['parameters'])),'{{DATA}}':json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')}
    for token,value in values.items():assert token in template;template=template.replace(token,value)
    assert '{{' not in template
    (OUT/'v1.html').write_text(template,encoding='utf-8')
    audit=dict(schema='v1-reader-guide-audit-v1',built_at=now,html_sha256=sha(OUT/'v1.html'),source_files=records,source_drift_from_test=drift,registry_counts=dict(counts),calibrated=calibrated,modules=len(MODULES),windows=60,common_windows=55,input_hashes=naive['data_hashes'],baseline_arithmetic_method=naive['method'],interpretation='Document provenance/arithmetic checks only, not independent model validation.')
    for name in ['registry.json','runtime-profile.json','same-window-persistence.json']:
        audit.setdefault('derived_files',[]).append(dict(path='data/v1-evidence/'+name,sha256=sha(EVIDENCE/name)))
    (OUT/'data/v1-guide-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    pack()
    print(json.dumps(dict(path=str(OUT/'v1.html'),bytes=(OUT/'v1.html').stat().st_size,modules=len(MODULES),parameters=78,source_files=len(records),source_drift=drift,persistence_120min=naive['pooled']['120min'],V1_120min=baseline['120min']),ensure_ascii=False))

def pack():
    with zipfile.ZipFile(ROOT/'docs/site/v1-guide-offline.zip','w',zipfile.ZIP_DEFLATED) as z:
        paths=[OUT/'v1.html',OUT/'data/v1-guide-audit.json',*EVIDENCE.glob('*')]
        validation=OUT/'v1-validation.json'
        if validation.exists():paths.append(validation)
        for p in paths:z.write(p,p.relative_to(OUT).as_posix())
        z.writestr('README.txt','打开 v1.html 即可阅读，无需联网。data/v1-evidence 保存冻结代码和结果依据。主成绩来自已记录的 60 窗内部条件回放；本页并非独立预测或现场控制验收。\n')
    with zipfile.ZipFile(ROOT/'docs/site/v1-guide-offline.zip') as z:assert z.testzip() is None

if __name__=='__main__':main()
