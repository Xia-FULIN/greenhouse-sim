"""Split the frozen explanation, without refreshing the model or its evidence."""
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/site/model-explained'
PARTS = [
    ('part-1-overview.html', '第一册 · 总览与运行原理', ['guide', 'dataset', 'map', 'loop', 'basics', 'numerics']),
    ('part-2-models.html', '第二册 · 模块建模与参数', ['devices', 'heat', 'light', 'air', 'water', 'rootzone', 'crop', 'observe', 'parameters']),
    ('part-3-results.html', '第三册 · 结果图册与模型比较', ['results', 'compare', 'evidence']),
]
GROUPS = dict(dataset=['data','geometry','weather'], loop=['modes'],
    devices=['controller','constraints','windows','screens','heating','led','co2dose','fog','irrigation','resources'],
    heat=['thermal','longwave'],light=['shortwave'],air=['ventilation','mixing'],
    water=['psychro','transpiration','condensation'],rootzone=['root','management'],
    crop=['growth','vanthoor'],observe=['sensors','estimation'],parameters=['calibration'],
    numerics=['kernel','runtime'],results=['validation'])

def encode_compact(data):
    """Intern repeated long strings; decode restores every original field exactly."""
    counts = Counter()
    def count(v):
        if isinstance(v, str): counts[v] += 1
        elif isinstance(v, list):
            for x in v: count(x)
        elif isinstance(v, dict):
            assert '$s' not in v, 'Reserved encoding key collision'
            for x in v.values(): count(x)
    count(data)
    pool = [s for s, n in counts.items() if n > 1 and len(s.encode('utf-8')) > 36]
    indexes = {s:i for i,s in enumerate(pool)}
    def pack(v):
        if isinstance(v,str) and v in indexes: return {'$s':indexes[v]}
        if isinstance(v,list): return [pack(x) for x in v]
        if isinstance(v,dict): return {k:pack(x) for k,x in v.items()}
        return v
    packed = dict(strings=pool, payload=pack(data))
    def unpack(v):
        if isinstance(v,list): return [unpack(x) for x in v]
        if isinstance(v,dict): return pool[v['$s']] if set(v)=={'$s'} else {k:unpack(x) for k,x in v.items()}
        return v
    assert unpack(packed['payload']) == data
    return json.dumps(packed,ensure_ascii=False,separators=(',',':'),allow_nan=False).replace('<','\\u003c')

def split_app(original):
    js = original
    def replace(old,new):
        nonlocal js
        assert old in js, old[:100]
        js = js.replace(old,new)
    replace("const D=JSON.parse(document.getElementById('explanation-data').textContent);", """const encoded=JSON.parse(document.getElementById('explanation-data').textContent);
function unpack(v){if(Array.isArray(v))return v.map(unpack);if(v&&typeof v==='object'){if(Object.keys(v).length===1&&'$s' in v)return encoded.strings[v.$s];return Object.fromEntries(Object.entries(v).map(([k,x])=>[k,unpack(x)]))}return v}
const D=unpack(encoded.payload);""")
    replace("${tag(paras.length+'条参数/字段')}", "${tag(D.split.parameter_counts[m.id]+'条参数/字段')}")
    replace('${moduleResult(m)}<details class="technical', '${D.split.part===3?moduleResult(m):`<p class="result-jump"><a class="primary" href="part-3-results.html#result-${m.id}">去第三册查看这个模块的结果与证据 →</a></p>`}<details class="technical')
    replace('${paras.length} 条', '${D.split.parameter_counts[m.id]} 条')
    replace("case 'results':return", "case 'results':return")
    replace('<div id="result-lab"></div>${cards(id)}`;', '<div id="result-lab"></div><h3 id="module-results-gallery">逐模块结果图册</h3><p>32个模块按原理章节的顺序逐一列出；每个面板保留原有数据、单位、来源与证据边界。点击模块名称可回到建模说明。</p>${D.modules.filter(m=>m.id!==\'validation\').map(m=>`<details class="module-card" id="result-${m.id}" data-search="${esc(m.name+\' \'+m.analogy+\' \'+m.method)}"><summary><div><span class="module-title">${esc(m.name)}</span><span class="module-deck">${esc(m.analogy)}</span></div></summary><div class="module-body"><a href="#module-${m.id}" data-module="${m.id}">查看建模原理与参数 →</a>${note(esc(m.limits),true)}${moduleResult(m)}</div></details>`).join(\'\')}${cards(id)}`;')
    replace('[18,\'阅读章节\']', '[D.chapters.length,\'本册章节\']')
    replace('statusOverview();\nfunction configurationView', "if($('#status-overview'))statusOverview();\nfunction configurationView")
    replace("configurationView();$('#configuration-view').addEventListener('change',configurationView);", "if($('#configuration-view')){configurationView();$('#configuration-view').addEventListener('change',configurationView)}")
    replace('renderStory();\nfunction stopStory', "if($('#story'))renderStory();\nfunction stopStory")
    replace("$('#story-next').addEventListener", "$('#story-next')?.addEventListener")
    replace("$('#story-play').addEventListener", "$('#story-play')?.addEventListener")
    replace("humidityDemo();$('#temperature-slider').addEventListener('input',humidityDemo);", "if($('#temperature-slider')){humidityDemo();$('#temperature-slider').addEventListener('input',humidityDemo)}")
    replace("['parameter-search','parameter-module','parameter-kind','parameter-sort'].forEach", "if($('#parameter-module')){const selectedModule=new URLSearchParams(location.search).get('module');if(M[selectedModule])$('#parameter-module').value=selectedModule;}\n['parameter-search','parameter-module','parameter-kind','parameter-sort'].filter(id=>$('#'+id)).forEach")
    replace('}));renderParameters();', "}));if($('#parameter-table'))renderParameters();")
    replace("$('#parameter-summary').innerHTML=", "if($('#parameter-summary'))$('#parameter-summary').innerHTML=")
    replace("$('#convergence-chart').innerHTML=", "if($('#convergence-chart'))$('#convergence-chart').innerHTML=")
    replace("}));drawLab();", "}));if($('#result-lab'))drawLab();")
    replace("renderCompare();$('#compare-search').oninput=renderCompare;", "if($('#compare-search')){renderCompare();$('#compare-search').oninput=renderCompare;}")
    replace("$('#reference-anchors').innerHTML=", "if($('#reference-anchors'))$('#reference-anchors').innerHTML=")
    replace("renderSources();$('#source-search').oninput=renderSources;", "if($('#source-search')){renderSources();$('#source-search').oninput=renderSources;}")
    replace("renderResultCatalog();$('#result-search').oninput=()=>{resultPage=0;renderResultCatalog()};$('#result-select-filter').onchange=()=>{resultPage=0;renderResultCatalog()};", "if($('#result-search')){renderResultCatalog();$('#result-search').oninput=()=>{resultPage=0;renderResultCatalog()};$('#result-select-filter').onchange=()=>{resultPage=0;renderResultCatalog()};}")
    for name in ['parameter-export','source-export','result-export']:
        replace("$('#"+name+"').onclick=", "if($('#"+name+"'))$('#"+name+"').onclick=")
    replace("if(a){let target=$('#module-'+a.dataset.module);target.open", "if(a&&$('#module-'+a.dataset.module)){let target=$('#module-'+a.dataset.module);target.open")
    replace("document.addEventListener('click',e=>{\n const a=", "document.addEventListener('click',e=>{\n const resultLink=e.target.closest('a[href^=\"#result-\"]');if(resultLink){const id=resultLink.getAttribute('href').slice(1),wrapper=document.getElementById(id),target=id==='result-validation'?document.getElementById('module-validation'):wrapper;if(target){target.open=true;target.hidden=false;requestAnimationFrame(()=>target.scrollIntoView({block:'start'}))}}\n const a=")
    replace("if(p){$('#parameter-module').value", "if(p&&!$('#parameter-module')){location.href='part-2-models.html?module='+encodeURIComponent(p.dataset.parameterModule)+'#parameters';return}if(p){$('#parameter-module').value")
    replace("$('#backtop').onclick=()=>{location.hash='map'};", "$('#backtop').onclick=()=>{location.href=D.split.chapter_pages.map+'#map'};")
    replace("if(id.startsWith('module-'))", "if(id.startsWith('module-')||id.startsWith('result-'))")
    replace("target.open=true;target.hidden=false}requestAnimationFrame", "target.open=true;target.hidden=false;if(id==='result-validation')document.getElementById('module-validation').open=true}requestAnimationFrame")
    replace('window.addEventListener(\'hashchange\',openHash);openHash();', """function fixLinks(){document.querySelectorAll('a[href^="#"]').forEach(a=>{const id=a.getAttribute('href').slice(1);let file=id.startsWith('module-')?D.split.module_pages[id.slice(7)]:D.split.chapter_pages[id];if(file&&file!==D.split.file)a.setAttribute('href',file+'#'+id)});}
fixLinks();new MutationObserver(fixLinks).observe(document.getElementById('main'),{subtree:true,childList:true});
window.addEventListener('hashchange',openHash);openHash();""")
    replace('href="#module-${m.id}">打开结果面板 →', 'href="#result-${m.id}">打开结果面板 →')
    replace('每个模块的原理章节都有独立结果/证据面板。此处提供完整图册索引', '下方集中展示各模块的独立结果/证据面板。此处提供完整图册索引')
    replace('data-module="${m.id}" href="#result-${m.id}">打开结果面板', 'href="#result-${m.id}">打开结果面板')
    # Validation retains its own full module explanation and the 32nd result panel.
    replace('${cards(id)}`;\n case \'compare\'', '<div id="result-validation">${cards(id)}</div>`;\n case \'compare\'')
    return js

def main():
    protected = [OUT/'index.html', OUT/'data/explanation.json', OUT/'assets/app.js']
    original_hashes = {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in protected}
    full = json.loads((OUT/'data/explanation.json').read_text(encoding='utf-8'))
    js = split_app((OUT/'assets/app.js').read_text(encoding='utf-8'))+'\n'+(OUT/'assets/revision.js').read_text(encoding='utf-8')
    (OUT/'assets/split-app.js').write_text(js,encoding='utf-8')
    chapter_pages = {ch:file for file,_,chapters in PARTS for ch in chapters}
    module_pages = {m:chapter_pages[ch] for ch,mods in GROUPS.items() for m in mods}
    assert set(chapter_pages)=={c[0] for c in full['chapters']}
    assert set(module_pages)=={m['id'] for m in full['modules']}
    template = (OUT/'assets/template.html').read_text(encoding='utf-8')
    css = (OUT/'assets/style.css').read_text(encoding='utf-8') + """
.volume-nav{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 30px;padding:16px 0;border-bottom:1px solid #bdcdb8}.volume-nav a{padding:9px 14px;border:1px solid #bdcdb8;border-radius:4px;font-size:13px}.volume-nav a[aria-current=page]{background:#184b3d;color:#fff}.volume-nav .original-link{border:none;color:#61716a}.volume-note{font-size:13px;color:#61716a;margin:0 0 20px}.result-jump{margin:22px 0}.book-footer{margin-top:40px}@media print{.volume-nav{display:none}}@media(max-width:820px){.volume-nav a{flex:1;min-width:140px}.hero h1{font-size:38px}}
"""
    report = dict(schema='model-explained-three-parts-v1', original_hashes=original_hashes, parts=[], checks=[])
    for number,(file,title,chapters) in enumerate(PARTS,1):
        data=deepcopy(full)
        data['chapters']=[c for c in full['chapters'] if c[0] in chapters]
        data['split']=dict(part=number,file=file,chapter_pages=chapter_pages,module_pages=module_pages,
            parameter_counts={m['id']:sum(p['module']==m['id'] for p in full['parameters']) for m in full['modules']})
        if number!=2: data['parameters']=[];data['live_v1_registry']=[]
        if number!=3:
            convergence='agc_b1_third_day_six_team_fine_step_convergence_20261003_r1.json'
            data['results']={name:full['results'][name] for name in [convergence,full['revision']['latest_results']['convergence']]} if number==1 else {}
            data['observations']={}
            data['comparisons']=[];data['glossary']=[];data['references']=[];data['docs']={}
            data['synthetic']={k:full['synthetic'][k] for k in ['runtime_fingerprint']}
            data['synthetic']['trace']=[]
            # Retain exact source text for the modules explained in this volume.
            local_modules={m for ch in chapters for m in GROUPS.get(ch,[])}
            data['sources']=[s for s in full['sources'] if s['module'] in local_modules]
        nav='<nav class="volume-nav" aria-label="三册说明书">'+''.join(f'<a href="{f}"'+(' aria-current="page"' if f==file else '')+f'>{t}</a>' for f,t,_ in PARTS)+'<a class="original-link" href="index.html">原完整说明书 ↗</a></nav>'
        page=template.replace('/* INLINE_STYLE */',css).replace('/* INLINE_APP */',js).replace('/* INLINE_DATA */',encode_compact(data))
        page=page.replace('<title>温室，怎样被计算 · AGC模型说明书</title>',f'<title>{title} · AGC模型说明书</title>')
        page=page.replace('<div class="hero">',nav+'<p class="volume-note">同一份冻结说明书的三册拆分版。参数、公式、图表和证据按主题分配；顶部可切换，模块间可直接跳转。</p><div class="hero">',1)
        headings=['从整体运行，<br>看懂<span>温室闭环。</span>', '把每个模块，<br>拆到<span>原理与参数。</span>', '沿着每一张图，<br>核对<span>结果与证据。</span>']
        page=page.replace('看懂每一个模块，<br>再看懂<span>整个温室。</span>',headings[number-1])
        page=page.replace('一座温室 · 三种物质账 · 一个完整闭环',title)
        if number==2:page=page.replace('href="#map" class="primary">从温室剖面开始 ↗','href="#devices" class="primary">从设备与控制开始 ↗')
        if number==3:page=page.replace('href="#map" class="primary">从温室剖面开始 ↗','href="#module-results-gallery" class="primary">查看32个模块结果 ↗')
        page=page.replace('<footer>',nav+'<footer>',1)
        (OUT/file).write_text(page,encoding='utf-8')
        report['parts'].append(dict(file=file,title=title,chapters=chapters,bytes=(OUT/file).stat().st_size,sha256=sha256((OUT/file).read_bytes()).hexdigest()))
    # Independently decode the actual written HTMLs, rather than only checking inputs.
    delivered=[]
    for file,_,_ in PARTS:
        encoded=json.loads(re.search(r'<script id="explanation-data" type="application/json">(.*?)</script>',(OUT/file).read_text(encoding='utf-8'),re.S)[1])
        def decode(v):
            if isinstance(v,list):return [decode(x) for x in v]
            if isinstance(v,dict):return encoded['strings'][v['$s']] if set(v)=={'$s'} else {k:decode(x) for k,x in v.items()}
            return v
        delivered.append(decode(encoded['payload']))
    assert [c for d in delivered for c in d['chapters']] == [c for _,_,chs in PARTS for c in full['chapters'] if c[0] in chs]
    assert sum(len(d['chapters']) for d in delivered)==len(full['chapters'])==18
    assert all(d['modules']==full['modules'] and d['meta']==full['meta'] for d in delivered)
    assert delivered[1]['parameters']==full['parameters'] and len(full['parameters'])==full['coverage']['parameter_row_count']
    assert delivered[1]['live_v1_registry']==full['live_v1_registry']
    assert delivered[2]['results']==full['results'] and len(full['results'])==full['coverage']['selected_result_count']
    assert delivered[2]['sources']==full['sources'] and len(full['sources'])==full['coverage']['runtime_file_count']
    for key in ['synthetic','observations','result_catalog','references','docs','comparisons','glossary']:
        assert delivered[2][key]==full[key], key
    report['checks'].append('written HTML data independently decoded and compared against frozen original')
    for p in protected:assert sha256(p.read_bytes()).hexdigest()==original_hashes[str(p.relative_to(ROOT))]
    for s in full['sources']:assert (OUT/s['frozen']).is_file()
    for r in full['result_catalog']:
        if r.get('frozen'):assert (OUT/r['frozen']).is_file()
    report['checks']+=['18 original chapters assigned exactly once','32 module principles assigned exactly once',
        '32 result panels concentrated in volume 3',f"{len(full['parameters'])} parameter records preserved in volume 2",
        f"{len(full['results'])} selected result objects preserved in volume 3",f"{len(full['sources'])} frozen sources and result links exist",
        'all compact encodings round-trip exactly','original HTML, original payload and app unchanged']
    (OUT/'split_validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    (OUT/'THREE_PARTS_README.md').write_text('# 三册说明书\n\n'+ '\n'.join(f'- [{t}]({f})' for f,t,_ in PARTS)+'\n\n每册核心正文与图表离线内嵌，顶部互相切换。源码和原始证据在 data/evidence；保留目录结构。原完整 HTML 未修改。此拆分沿用原始冻结时点，不表示模型已刷新。\n',encoding='utf-8')
    archive=ROOT/'docs/site/model-explained-three-parts.zip'
    with ZipFile(archive,'w',ZIP_DEFLATED,compresslevel=9) as z:
        files=[OUT/f for f,_,_ in PARTS]+[OUT/'split_validation.json',OUT/'THREE_PARTS_README.md',OUT/'coverage.json',OUT/'source_manifest.json']
        manifest=json.loads((OUT/'source_manifest.json').read_text(encoding='utf-8'))
        files+=[OUT/s['frozen'] for s in manifest['sources'] if s.get('frozen')]
        files+=[OUT/'data'/f for f in ['parameters.json','runtime_sources.json','results_index.json','synthetic_process.json']]
        # Include original and original check report for the visible archive link.
        files += [OUT/'index.html',OUT/'validation_report.md',OUT/'validation.json']
        files += list(OUT.glob('*validation_20261020.json'))+list((OUT/'previews').glob('*20261020*.png'))
        for p in sorted(set(files)):
            if p.is_file():z.write(p,'model-explained/'+str(p.relative_to(OUT)).replace('\\','/'))
    with ZipFile(archive) as z:assert z.testzip() is None
    print(json.dumps(dict(parts=report['parts'],zip_bytes=archive.stat().st_size,checks=report['checks']),ensure_ascii=True,indent=2))

if __name__=='__main__':main()
