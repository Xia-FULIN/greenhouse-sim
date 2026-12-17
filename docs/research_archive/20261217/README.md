# 温室模型研究备份｜2026-12-17

**保留可复跑的实验，不接入默认运行。** 本目录与生产 Python/网页 JS 无调用关系。备份保存代码、逐点结果、单测和失败原因；不包含原始温室数据、任何账号或会话凭据，也不迁移外部模型代码。

- 基线为当日仓库 HEAD，完整提交号在 `manifest.json`；ZIP 额外保存本机两份有实验改动的 benchmark/网页数据构建脚本快照，仅作复现。
- 备份 ZIP 输出在本机 `outputs/research_backups/AGC_RESEARCH_20261217.zip`（生成目录本来就在 Git 忽略范围）；阅读、研究入口和逐文件哈希保留在项目内。恢复时先准备与 manifest 指定相同版本的**另一份** checkout，再覆盖 research 文件，不直接覆盖工作的 checkout。
- 备份包括派生指标及经筛选的点结果，不包含 `agc_editions_1_2_3/`、2024 官方 Timeseries 目录、2023 工作簿、源数据、浏览器或密钥。原始数据不变，可沿用本机数据路径；别把同名不同发布文件混用。

## 分类：以后从哪里重新开始

| 分类 | 备份内容 | 结论／启用边界 |
|---|---|---|
| 数据验收 | 第三届夏季天气时标门控、原始与纠偏回放、RH 逐点分解、主探头/Sigrow 換靶、证据缺口 | 天气修正只对文件哈希及对应官方夏季发布有效，不泛化到其他批次。传感器差是代表性证据，不是严格误差下限。 |
| 可继续验证 | 因果热储初始化 | 四批 24h 温度误差小幅下降；需要起报前的室温，不适用无历史的新棚。只改历史热储换热路径，耦合状态仍会响应。不要宣称三项都更好。 |
| 可继续验证 | 第四届停供 CO₂ 守恒积分及幕路径 | 非 Reference 67 舱小时 1h 原版 62.59→26.33 ppm；主要两队、外气和有效混合高度只作敏感性。不能用作裸棚漏风或全年 CO₂ 默认。 |
| 实验，不晋升 | 背/迎风换气＋浮升、幕上湿度与凝结分路、两者组合 | 组合夏季 T/RH/AH 三项改善，但第四届预试验三项退步；开窗单项冬季失败，强光 RH 的净效益不稳定。保留原参数、机制与失败记录，不加季节开关。 |
| 实验，不晋升 | 风随漏风对照、低流量水汽守恒、地面至玻璃长波、停热管能量守恒 | 风随规则不能直接替代固定 1.8；长波候选夏季有益但冬季退步；停热管修正有守恒价值，但基本未降低气候误差。 |
| 实验，不晋升 | 矮生番茄叶面积与冠层光截获 | 早期叶面积模型末期外推失败。光截获单项在两批的总体 AH 有收益，但强光湿度退步；不借用到不同作物。 |
| 失败/历史 | 短波光学单改、去掉雾化、去掉 NFT 蒸发、早期统一热包与夏季输出校正 | 记录为负对照，避免重复。天气纠偏之前的拟合不能再解释为物理证据。 |
| 可参考、不作真值 | Kassim 界面记录与准稳态对比、GreenLight/Modelica 与建筑说明、分项验证 | 稳态软件不判动态优劣；外部默认参数不替代独立观测。补足数据质量和观测边界比叠加无关方程重要。 |

**现在停止什么：** 不在同一夏季 56 点上继续调换气、蒸腾和结露系数，不把落选候选挂到生产条件分支，不把纯同批优秀评分当作跨时空预测。
**不补新数据也能做什么：** 用现有数据做起报状态重建、时标与仪表靶标检查、保守显式区间、短时分项及日期/舱留出验收。对于没有独立测量的通量，不承诺靠多建几个节点必然让参数可辨识。

## 复跑入口

从项目根运行。原 Windows 环境 Python 3.11.5，openpyxl 3.1.5，NumPy 1.26.4；附带代码以 Python 为主。确切的原始输入位置由脚本常量声明，默认 2023 气候 `challenge documents/ClimateTimeseries.xlsx` 及本机官方档案。两份 2023 作物工作簿另保存在本机 Git 忽略目录 `challenge documents/pretrial_reference_2023/`，与已验证原件哈希相同，不进入 ZIP。2023 预试验 4TU DOI `10.4121/e1ee9de9-6ce9-4502-a37c-34b5b1372bed.v1`；2024 正赛 `10.4121/fa102772-32db-4b30-bace-12f2016722ce.v1`；第三届 `10.4121/21960932.v1`。有格式变化先过数据验收，不默认位移。

    $env:PYTHONPATH=(Get-Location).Path
    python -B -m tools.agc4_co2_stopped_dose --self-test-only
    python -B -m tools.agc_causal_heat_store_init --only agc4 --output "$env:TEMP/agc4_causal.json"
    python -B -m tools.agc_venlo_active_geometry_candidate --output "$env:TEMP/agc_vent_geometry.json"
    python -B -m tools.agc_roof_plenum_candidate --output "$env:TEMP/agc_plenum.json"
    python -B -m tools.agc_vent_floor_sensitivity --output "$env:TEMP/agc_leakage.json"
    python -B -m tools.agc_geometry_plenum_exploratory --only agc3_exp2 --output "$env:TEMP/agc_combo_points.json"
    python -B -m tools.agc_rh_components --geometry docs/reports/AGC_VENLO_ACTIVE_GEOMETRY_CANDIDATE_20261217.json --joint docs/reports/AGC_GEOMETRY_PLENUM_POINTS_20261217.json --output "$env:TEMP/agc_rh_components.json"
    python -B -m tools.agc3_sensor_floor_audit --combined docs/reports/AGC_GEOMETRY_PLENUM_POINTS_20261217.json --output "$env:TEMP/agc_sensor_audit.json"

先读 `docs/reports/AGC_OPEN_MODEL_VALIDATED_ITERATIONS_20261217.md`（机制和分批次成绩），再读 `docs/reports/AGC_RH_OBSERVABILITY_STOP_GATE_20261217.md`（传感器、外部实验与停止条件）。研究候选默认不启用；恢复包也不会自动改变生产配置。可运行 `python -B -m tools.agc_research_archive verify` 检查 ZIP 全部文件的 CRC 与 SHA-256；已从基线 Git 快照加 ZIP 在隔离目录恢复，并通过闭窗 CO₂ 自检与 18 项无原始数据的研究单测。


## 不增加数据的独立复验

原脚本的结果全部逐批复现；每批以共享天气的起报日期为单位配对重抽样，另看整周、去掉任一日期和团队。下面仅使用过去一天的天气与设备动作作为之后的驱动，不读取未来观测；这仍是回顾式检查，不是上线的天气预报。

| 24h 室温 RMSE | 原起报 | 只用历史室温校正热储起报 | 同刻昨日的简单室温 |
|---|---:|---:|---:|
| 第三届夏季 56 点 | 2.325 | 2.271 | 1.787 |
| 第三届冬季 144 点 | 2.393 | 2.359 | 1.764 |
| 第四届预实验 244 点 | 2.501 | 2.397 | 1.213 |
| 第四届正赛非 Reference 294 点 | 2.087 | 2.074 | 1.958 |

四批合计 738 个起点，不是 738 个独立天气事件。同日起报聚类评估后，各批 24h 室温改善的区间都为负（单位 °C，不是相对百分比）；四批仍没有追平简单预测，RH 与绝对湿度的变化也不一致。起报估计因此保留为可选研究候选，不是默认上线提案。故意篡改未来室内值不改变任何预报，是额外的防泄漏检查。复跑: `python -B -m tools.agc_causal_heat_store_robustness --help`；逐日期结果和逐点预测均收录在包内。

生菜跨季的负结果也单独保留：在四组严格夏季对象上 MAE 54.8 vs 常数 124.7 g/株，但反方向转移在冬季五组变成 128.1 vs 53.3 g/株，九组汇总并未胜出。不要重复用其中一个方向的好看结果修改作物默认。
