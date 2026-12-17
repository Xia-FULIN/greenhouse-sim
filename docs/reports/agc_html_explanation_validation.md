# 温室模型 HTML 更新检查记录

检查时间：2026-10-20T02:32:11.003872+00:00；正文生成：2026-10-20T02:31:01.249980+00:00。
版本：source-backed-explanation-20261020。B8捕获仍为 2026-10-08T08:46:34.857798+00:00；本次只读时效核查为 2026-10-20T02:31:00.970765+00:00。这两个时点不能混为一谈。

## 更新与范围

完整页和三册包含 18 章、32 个模块、127 个运行文件、925 条源码算式/更新语句、2506 条参数/配置记录、93 份选定结果和 2421 项顶层结果索引。
相对旧说明书新增 5 个运行文件，变化 26 个。新增候选均有明确归属、中文说明和冻结源文件。

新增T1–T3数据边界与输入支持，T4的M0–M4比较配置登记，T5的100组聚合热储能剖面损失，以及后续六队全日步长检查、初值与水账证据。历史预测图和简单基线保留。
T5保留确定性损失、r3未验证VAR(1)工作似然和残差审计，并标出3维残差/3×2导出矩阵的不一致；没有正式统计置信区间或默认参数变更。M0–M4没有公平性能排名。reference全日失败没有删去或补零。

## 自动核查

本次 35 项静态检查全部通过；详情见 validation.json。核查内嵌/独立数据、源码与冻结哈希、参数身份、结果绑定、原始数据、合成轨迹/恢复、B8实时源码时效、最新失败项和非晋级边界。
HTML SHA-256：0d499fa59b29e1e1ccf724b72aa944e8996e68c6b181dfc4b58b4cfb08d1d7d5。
这些是交付物与证据一致性检查，不是科学预测验证。

## 浏览器与离线

本次页面的浏览器检查已记录：{"checked_at_utc": "2026-10-20T02:31:40.765Z", "method": "headless Edge, fresh isolated test profile, localhost", "html_sha256": "0d499fa59b29e1e1ccf724b72aa944e8996e68c6b181dfc4b58b4cfb08d1d7d5", "pages": [{"file": "index.html", "sections": 18, "principles": 32, "results": 32, "broken": [], "sha256": "0d499fa59b29e1e1ccf724b72aa944e8996e68c6b181dfc4b58b4cfb08d1d7d5"}, {"file": "part-1-overview.html", "sections": 6, "principles": 6, "results": 0, "broken": [], "sha256": "db46493f97ea9e72af47dc4f7a70bdc1dd8cee44dff0c464b7279fbf1ff29c9b"}, {"file": "part-2-models.html", "sections": 9, "principles": 25, "results": 0, "broken": [], "sha256": "df9882354f3a89de49c7276408241c7be5ae548c2a562a589c9d933419370435"}, {"file": "part-3-results.html", "sections": 3, "principles": 1, "results": 32, "broken": [], "sha256": "6728d8ed8f12f91455ed81fcf2bafd247ab59d41972405b1dee08c54c9d39bf1"}], "errors": [], "checks": ["four pages render without missing chapters or local anchors", "all 32 principles/results preserved", "latest loss, working likelihood, residual ACF and failure panels render", "candidate parameter filtering and cross-volume module navigation work", "historical, synthetic, prediction and crop-history views work", "comparison filter works", "390px overview has no page overflow"], "mobile": {"viewport": 390, "document": 390}, "passed": true}
核心正文与图表没有外部脚本、样式或运行时网络依赖。完整冻结JSON与源文件在同目录。超大原始记录内嵌摘要、链接完整冻结文件，页面明确标注。
未冻结的历史结果只保留目录和哈希，其原文件链接需要完整工作区。没有声称在内置浏览器完成file协议双击验证，也没有本次逐页PDF验证。

## 模型边界

ready=False；模型 experimental / hold。
本次只读准入阻止条件：b5_parameter_validation=not_passed; b6_state_estimation_validation=research_candidate; b7_predictive_validation=not_passed; model_status=experimental; promotion_status=hold; authoritative_source_freshness=stale_or_invalid(3)。
新生成的15分钟合成轨迹仍非AGC校准或预测成绩。未修改温室运行源码、参数默认、原始数据、B8旧捕获或晋级规则。前版说明书已另存于 docs/site/archives。
