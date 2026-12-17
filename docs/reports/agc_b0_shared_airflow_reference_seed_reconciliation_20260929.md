# B0 共享通风上游种子参数溯源核对

日期：2026-09-29  
模型：共享通风 candidate；`experimental / hold`  
机器可读逐项记录：[`source evidence overlay`](../knowledge_base/parameter_evidence/v2_shared_airflow_reference_seed_reconciliation_20260929.json)

## 结论

Greenhouses Modelica Library 与 GreenLight 在通风方程结构和三个参数值上相互印证，但 leakage 系数不是同值。四个上游种子已补做逐行来源版本和字段语义核对；它们仍是参考模型参数，不是 AGC 测量、AGC 参数先验分布或校准结果。所有上游种子作为 AGC 默认值的许可均为 `false`；仅可在显式、可追指纹的实验情景中运行。

| 参数 | 单位/面积基准 | Greenhouses-Library `89ae0e8` | GreenLight `e796d6d` | 本地模型字段/状态 |
|---|---|---:|---:|---|
| `vent_height_m` | m；面积基准不适用 | 0.68 | 0.68（Vanthoor 2011 Table 8.2 Netherlands） | `ventilation_parameters.vent_height_m`；运行几何仍未知，需显式配置 |
| `discharge_coefficient` | 无量纲；面积基准不适用 | 0.75 | 0.75（`cDgh`；screen correction 另算） | `ventilation_parameters.discharge_coefficient`；Python dataclass 默认 0.75，仅 candidate 默认 |
| `wind_pressure_coefficient` | 无量纲；面积基准不适用 | 0.09 | 0.09（`cWgh`；screen correction 另算） | `ventilation_parameters.wind_pressure_coefficient`；Python dataclass 默认 0.09，仅 candidate 默认 |
| `leakage_velocity_factor` | 无量纲；面积基准不适用 | 1.5×10⁻⁴ | 1.0×10⁻⁴（Vanthoor 2011 Table 8.2 Netherlands） | `ventilation_parameters.leakage_velocity_factor`；V2 generator 要求显式值；两个参考值不组成 AGC 区间 |

系数单位依据公式：泄漏体积流率按地面积归一后为 m³ m⁻² s⁻¹（即 m s⁻¹）；`max(0.25 m s⁻¹, wind_speed)` 乘以泄漏因子，因此该因子无量纲。地面积归一化属于有效通风率公式，不意味着以上几何长度和系数自身有 floor-area 分母。

## 源和公式对照

- 固定 Greenhouses Library 文件 `NaturalVentilationRate_2.mo` 的默认参数为 `C_d=0.75`、`C_w=0.09`、`eta_RfFlr=0.1`、`h_vent=0.68 m`、`c_leakage=1.5e-4`。屋顶自然通风式把风压和温差浮力放入平方根，并以屋顶开度和最大屋顶通风面积/地面积比例缩放；泄漏另加。
- 固定 GreenLight Vanthoor 2011 Netherlands 参数文件给出 `cDgh=0.75`、`cWgh=0.09`、`hVent=0.68 m`、`cLeakage=1e-4`、`aRoof=1.4e3 m²`、`aFlr=1.4e4 m²`，即比值 `aRoof/aFlr=0.1`（由两面积数值相除；该 JSON 对 `aRoof` 的 unit 标记为 `-`，需把此单位元数据缺陷保留在溯源中），且注明该配置没有侧墙通风。方程来自 Eq. 8.65；泄漏形式为 Eq. 8.71。屏幕修正系数分别影响 `cD`、`cW`。
- 两者是可比较的模型/参数实现，不是彼此独立的 AGC 实验验证。Greenhouses Library 的例子定位为典型 Venlo 番茄温室设计值；GreenLight 文件描述 Vanthoor Netherlands 温室。不得把其中任一几何、泄漏参数或屏幕处理直接宣称为 AGC 实况。
- Greenhouses Library 源文件对 Boulard–Baille 年份存在内部引用差异：`NaturalVentilationRate_2.mo` 文本称 1995，`docs/flows.rst` 对默认模型称 1993。保持此冲突，不在本报告裁决。GreenLight 对应公式另有明确 Vanthoor 2011 Eq. 8.65 来源。
- AGC 本地比赛文档确认迎风/背风屋顶窗及防虫网，但没有给出可直接代入的逐窗有效开口面积、网阻修正和通风流量测量。AGC 的双屋顶窗面积分项和屏幕联动是本地候选拓展，不是上游公式原样复制。

## 当前代码边界和风险

本地 `NaturalVentilationParameters` 在 dataclass 层将 `discharge_coefficient`、`wind_pressure_coefficient` 默认设为 0.75/0.09；这两个值可以作为显式 candidate 配置默认，但不得被叫作 AGC 默认。`leakage_velocity_factor` 默认 `None`。V2 `SharedAirflowFluxGenerator.compute` 原本会拒绝缺失泄漏因子；核对同时发现较低层 helper 与非默认 V1 candidate 有单位不一致的 fallback。

本轮已作窄修复：`shared_airflow_output` 在缺失 dimensionless `leakage_velocity_factor` 时返回无流量结果，不再替代为 `leakage_coefficient_m_s`；`natural_ventilation_output` 在缺该因子时保留 legacy ventilation 输出，并标记 fallback reason code 2；非默认 V1 shared-airflow 分支保留原基础通风输出并添加状态码 `fallback_missing_parameter=2`。V2 仍由严格的 `FluxContractError` 阻止缺参运行。V1 默认 `legacy` 路径及其 equations 未更改。

这项改动只关闭“错误单位字段被当成无量纲系数”的代码路径，不解决 GreenLight / Greenhouses Library 泄漏参考值分歧，也不证明 fallback 气候结果物理充分。已完成候选通风、P1 通量及 B0 缺口登记相关测试（34 passed）；并以新文件 [`V1 frozen replay audit r2`](../results/agc_b1_v1_default_replay_current_audit_20260929_r2.json) 重跑六团队冻结对照：42 个冻结字段均 exact、无差异，未写入历史回放产物。此结果只确认 V1 默认回放兼容，不证明候选模型物理充分或预测通过。

## 参数身份与证据状态

机器记录覆盖原 2026-09-17 审计中的 entries `[3]`, `[5]`, `[6]`, `[7]`；将面积基准、runtime `explicit_value`、参考值、行级 source version、证据级别、校准状态、辨识状态、先验状态、默认策略、初始化和 fallback 语义分开记录。单点参考值不是统计先验；当前 AGC 辨识状态为未证明，不能写成“不可辨识定理”，所以记为未评估/未知。

本次只通过增量 overlay 追加溯源，不修改 2026-09-17 历史结果、V1 默认方程或参数值。将 overlay 输入原 B0 缺口登记生成器后，原 3,387 个未登记字段出现降为 3,335；52 项由证据转成 `present`、`explicit_unknown_or_unavailable` 或 `explicit_not_applicable`，剩余 3,335 项仍待逐条解决。当前 [`gap register r6`](../results/agc_b0_parameter_metadata_gap_register_20260929_r6.json) 仍有 282/286 来源记录未完全闭合；4 条共享通风来源行无剩余元数据字段缺项。此处的“行完整”只表示来源/语义字段完整，不代表参数正确、可校准或已被 AGC 验证。

## 固定来源与本地门槛

- Greenhouses-Library: commit `89ae0e8097eb0751abce2013d304fa5f9c09b885`；Clear BSD 系列许可，归档 `LICENSE` 哈希由 source registry 固定。
- GreenLight: commit `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f`；Clear BSD License，归档 `LICENSE.txt` 哈希由 source registry 固定。
- 本地 reference archive verifier 返回 `VERIFY OK`。本工作只摘录参数/方程事实和重写接口语义，未复制上游代码。
- 下一步要分别跑泄漏参考情景 1.0e-4 与 1.5e-4，使用同一组显式几何、相同天气/执行器和冻结留出日期；先评估有效通风组合与参数相关性，不能以温湿度或 CO₂的同向拟合改善证明泄漏参数的因果正确性。

结论状态：**来源溯源已补；参考参数取舍和量纲 fallback 风险未关闭；共享通风 remains `candidate/experimental`, promotion `hold`。**
