"""Package the current explanation and report only checks from this build."""
import json
from datetime import datetime,timezone
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/site/model-explained'

def main():
    validation=json.loads((OUT/'validation.json').read_text(encoding='utf-8'))
    assert validation['passed'],'Static artifact checks must pass before packaging.'
    data=json.loads((OUT/'data/explanation.json').read_text(encoding='utf-8'))
    c=validation['counts'];revision=data['revision'];gate=revision['live_gate']
    browser_path=OUT/'browser_validation_20261020.json'
    browser=json.loads(browser_path.read_text(encoding='utf-8')) if browser_path.exists() else None
    if browser and browser.get('html_sha256')!=validation['html_sha256']:browser=None
    browser_text=('本次页面的浏览器检查已记录：'+json.dumps(browser,ensure_ascii=False)) if browser else '本次生成尚未记录匹配此HTML哈希的浏览器检查；不沿用旧版本交互检查作为本次证明。'
    report=f"""# 温室模型 HTML 更新检查记录

检查时间：{datetime.now(timezone.utc).isoformat()}；正文生成：{data['meta']['built_at_utc']}。
版本：{data['meta']['version']}。B8捕获仍为 {data['meta']['status']['captured_at_utc']}；本次只读时效核查为 {revision['evaluated_at_utc']}。这两个时点不能混为一谈。

## 更新与范围

完整页和三册包含 {c['chapters']} 章、{c['modules']} 个模块、{c['runtime_files']} 个运行文件、{c['formula_statements']} 条源码算式/更新语句、{c['parameters']} 条参数/配置记录、{c['selected_results']} 份选定结果和 {c['result_catalog']} 项顶层结果索引。
相对旧说明书新增 {len(revision['source_changes']['added'])} 个运行文件，变化 {len(revision['source_changes']['changed'])} 个。新增候选均有明确归属、中文说明和冻结源文件。

新增T1–T3数据边界与输入支持，T4的M0–M4比较配置登记，T5的100组聚合热储能剖面损失，以及后续六队全日步长检查、初值与水账证据。历史预测图和简单基线保留。
T5保留确定性损失、r3未验证VAR(1)工作似然和残差审计，并标出3维残差/3×2导出矩阵的不一致；没有正式统计置信区间或默认参数变更。M0–M4没有公平性能排名。reference全日失败没有删去或补零。

## 自动核查

本次 {len(validation['checks'])} 项静态检查全部通过；详情见 validation.json。核查内嵌/独立数据、源码与冻结哈希、参数身份、结果绑定、原始数据、合成轨迹/恢复、B8实时源码时效、最新失败项和非晋级边界。
HTML SHA-256：{validation['html_sha256']}。
这些是交付物与证据一致性检查，不是科学预测验证。

## 浏览器与离线

{browser_text}
核心正文与图表没有外部脚本、样式或运行时网络依赖。完整冻结JSON与源文件在同目录。超大原始记录内嵌摘要、链接完整冻结文件，页面明确标注。
未冻结的历史结果只保留目录和哈希，其原文件链接需要完整工作区。没有声称在内置浏览器完成file协议双击验证，也没有本次逐页PDF验证。

## 模型边界

ready={gate['ready']}；模型 {gate['model_status']} / {gate['promotion_status']}。
本次只读准入阻止条件：{'; '.join(gate['blockers'])}。
新生成的15分钟合成轨迹仍非AGC校准或预测成绩。未修改温室运行源码、参数默认、原始数据、B8旧捕获或晋级规则。前版说明书已另存于 docs/site/archives。
"""
    (OUT/'validation_report.md').write_text(report,encoding='utf-8')
    (ROOT/'docs/reports/agc_html_explanation_validation.md').write_text(report,encoding='utf-8')
    (OUT/'README.md').write_text('# 更新版说明书\n\n完整入口 index.html；三册为 part-1-overview.html、part-2-models.html、part-3-results.html。\n\n2026-10-20更新。核心正文/图表离线内嵌；查看完整冻结源码/结果时保留data目录。历史与当前证据分开，状态不是实时自动刷新。源码/参数数量见coverage.json，当前检查见validation_report.md。\n',encoding='utf-8')
    manifest=json.loads((OUT/'source_manifest.json').read_text(encoding='utf-8'))
    files={OUT/p for p in ['index.html','README.md','source_manifest.json','coverage.json','validation.json','validation_report.md']}
    files.update(OUT/s['frozen'] for s in manifest['sources'] if s.get('frozen'))
    files.update((OUT/'data').glob('*.json'));files.update((OUT/'assets').glob('*'))
    files.update((OUT/'previews').glob('*20261020*.png'))
    if browser:files.add(browser_path)
    bundle=ROOT/'docs/site/model-explained-offline.zip'
    with ZipFile(bundle,'w',ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(files):
            if p.is_file():z.write(p,Path('model-explained')/p.relative_to(OUT))
    with ZipFile(bundle) as z:assert z.testzip() is None
    print(json.dumps(dict(bundle=str(bundle),files=len(files),bytes=bundle.stat().st_size)))

if __name__=='__main__':main()
