# B0：V2 多节点热参数参考证据对账（r1）

日期：2026-09-29  
状态：9 条热结构参考参数完成逐行元数据对账；B0 未关闭。所有数值继续是候选参考或敏感性情景，不是 AGC 校准值、V2 默认值或统计置信区间。

## 本轮做了什么

将 [`parameter_registry_v2_thermal_priors.json`](../parameter_registry_v2_thermal_priors.json) 的 9 条记录逐行连接到本地 [`MultiNodeThermalParameters`](../../greenhouse_digital_twin/climate/multinode_thermal.py) 或 [`HydronicPipeParameters`](../../greenhouse_digital_twin/climate/hydronic_pipe.py) 字段。核对项包括字段存在性、来源描述、引用版本、面积基准、AGC 校准状态、可辨识性、初始状态边界和运行回退。新增可复跑生成器 [`build_v2_thermal_prior_metadata_overlay.py`](../../experiments/build_v2_thermal_prior_metadata_overlay.py)、定向测试和[机器可读 overlay](../knowledge_base/parameter_evidence/v2_thermal_prior_metadata_reconciliation_20260929_r1.json)。

GreenLight 与 Greenhouses Library 的固定引用仓库经 `python tools/reference_kb.py verify` 校验为 `VERIFY OK`。参考仓库只支持相应方程/组件/参考值出处，不替代 AGC 的几何、材料、状态测量或校准证据。

## 参考事实与本地解释

| 参数族 | 固定参考中可追溯的内容 | 仍不能转成 AGC 本地运行值的原因 |
|---|---|---|
| 幕上空气体积 | GreenLight 荷兰表格可导出 0.4 m 屏上高度；Greenhouses `Air_Top` 要求调用方提供高度，无默认值 | 屏高、平面面积比和幕上有效体积缺 AGC 几何确认；0.4 m 仅是参考点 |
| 玻璃容量 | Greenhouses `Cover.mo` 给出密度/比热/1 mm 默认厚度，并说明常见 4 mm；GreenLight 荷兰表格采用 4 mm。由此导出的 2,184–8,736 J·m⁻²-cover·K⁻¹ 是模型定义差异形成的跨度 | 不能视为统计区间；AGC 玻璃构造、斜屋面覆盖面积比未知。上游 GreenLight 还将内外玻璃分作两个状态，而本地候选是一个节点，不能直接合并其容量 |
| 冠层容量 | `Cap_leaf=1,200 J·m⁻²-leaf·K⁻¹` 在两个参考中一致 | 本地每地面面积容量依赖时变 LAI 与叶面积基准；AGC 的有效 LAI/投影面积换算不足 |
| 节能幕容量 | GreenLight 与 Greenhouses 组件给出的密度、比热、厚度推得约 `126 J·m⁻²-screen·K⁻¹` | 转成本地 floor-area basis 需要幕面积/地面面积比及真实材料；目前未知 |
| 遮光幕容量 | GreenLight 扩展中的材料量可推得参考点 `126 J·m⁻²-screen·K⁻¹` | Greenhouses Library 无对应专用 blackout-screen 组件；AGC 材料与有效面积比未知 |
| 地面与土壤 | GreenLight 荷兰参考地面层推得 `40,480 J·m⁻²·K⁻¹`；土壤体积热容锚点为 `1.73 MJ·m⁻³·K⁻¹` | 参考均质板不等于比赛温室的台架、盆、基质和裸地组合；本地单土壤节点的有效层深是假设 |
| 幕布空气流系数 | 两项目有相应的幕间交换方程/接口，固定参考值约 `5×10⁻⁵` | GreenLight 的温度指数单位标注与 Greenhouses `AirThroughScreen` 文档的 `K⁻⁰·⁶⁶` 量纲约定存在差异；保留冲突，不静默换算。幕面、缝隙和开度亦未由 AGC 独立辨识 |
| 管道凝结传质系数 | 本地注册项明确是 analyst-defined 候选，没有声称上游有同一管道系数 | 没有 AGC 管壁温度、冷凝液/湿润证据；默认关闭，缺系数时省略管道凝结水和潜热通量 |

以上参考点均不自动进入本地运行配置。尤其应区分每平方米幕布/玻璃/叶片的参考容量与每平方米温室地面的状态容量；所需面积比或 LAI 未知时，移植关系仍是候选映射。

## 差距索引变化与验收状态

基于同一 B0 全局审计 r3 与扩展 overlay 重建[缺口索引 r12](../results/agc_b0_parameter_metadata_gap_register_20260929_r12.json)：被分类状态由 2,437 增至 2,525；未登记字段出现由 950 降至 862；含至少一项未登记字段的记录由 95 降至 86；当前无未登记字段的记录由 191 增至 200。此差异只覆盖元数据状态分类，不能解释为物理量已补齐或参数获得辨识。

- 热参考参数 overlay 的定向回归及此前 V1 场景/元数据测试：`9 passed`。
- pinned reference knowledge base：`VERIFY OK`。
- 源码快照：[r111](../results/agc_b0_current_snapshot_20260929_r111.json)，674 个运行/测试源码文件已纳入哈希；发布数据 24/24 与既有 manifest 匹配。快照记录定向测试证据，不声称本轮运行全仓测试。
- 数据、运行方程、V1 默认、V2 参数、基线和验收阈值均未修改。
- `model_status=experimental`，`promotion_status=hold`；完整 B0–B8 目标继续开放。

## 复现

```powershell
python -m experiments.build_v2_thermal_prior_metadata_overlay `
  --output docs\knowledge_base\parameter_evidence\v2_thermal_prior_metadata_reconciliation_20260929_r2.json
python -m experiments.build_b0_parameter_metadata_gap_register `
  --input docs\results\agc_b0_all_registry_metadata_completeness_20260929_r3.json `
  --output docs\results\agc_b0_parameter_metadata_gap_register_20260929_r13.json `
  --evidence-overlay docs\knowledge_base\parameter_evidence\v2_thermal_prior_metadata_reconciliation_20260929_r1.json
python -m pytest tests\test_b0_v2_thermal_prior_metadata_overlay.py tests\test_b0_v1_parameter_metadata_overlay.py tests\test_b0_v1_scenario_bound_audit.py tests\test_scenario_registry.py -q
python tools\reference_kb.py verify
```

版本化输出拒绝覆盖既有 overlay、缺口索引与基线快照。
