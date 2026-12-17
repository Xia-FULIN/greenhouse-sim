# AGC P1 参数可辨识性边界审查（现有数据）

审查编号：`agc_p1_parameter_identifiability_boundary_20261021_r1`  
状态：只读汇总既有证据；未重拟合、未重跑模拟。候选保持 `experimental / hold`。

## 结论

现有数据不支持把共享通风几何参数或未观测热节点作为已辨识的 AGC 参数进入默认模型。当前可保留的最小回放参考仍是冻结 V1/M0；这只是用途限定的工程选择，不是物理唯一性结论。结构参数有限网格上的近等价只说明当前目标和扫描范围无法区分这些组合，不能当作 Raue 式统计置信区间。

## 参数与状态裁决

| 参数/状态 | 证据分类 | 当前证据 | 处理决定 |
|---|---|---|---|
| gross_floor_area_m2 | documented_geometry | Official AGC technical-document geometry; use only with its stated area basis. | May be fixed as documented geometry; do not conflate floor area with effective air volume. |
| effective_air_volume_m3_m2 | latent_not_separately_identified | No authoritative full-volume observation in the registered parameter matrix; ventilation output also depends on effective opening/flow terms. | Do not fit jointly with opening area and discharge/resistance terms from climate outputs alone; use bounded scenario or report effective exchange only. |
| shared_airflow_effective_area_multiplier | boundary_limited_scenario_not_physical_estimate | Profile grid=[0.05, 0.1, 0.25, 0.5, 1.0, 2.0]; current selection records the optimum at the lower tested boundary and selected assessment errors are not an envelope over equivalent candidates. | Keep as scenario only. Do not interpret the selected multiplier as actual vent area, Cd, insect-screen resistance, leakage, or ACH. |
| structure_capacity_air_coupling_outdoor_coupling_input_fraction | not_separately_identified_on_tested_grid | P1 lumped grid has 375 analyst-designed combinations; reported near-optimal envelopes are descriptive and cover broad scanned ranges. | Keep lumped state out of default. Retain only a labeled scenario unless a frozen, permitted evaluation shows stable multi-output/decision utility. |
| T_structure_initial_state | initialization_sensitive_latent | Existing initialization sensitivity is a scenario perturbation, not an observation of structure temperature; T6 initializes indoor states from observations only. | Do not tune a per-window hidden initial state. If retained, declare initialization policy and propagate a range. |
| T_glass_T_top_T_canopy_T_floor_T_screen | unobserved_states_scenario_only | No direct AGC measurements for these nodes are registered; current M4 is a multi-mechanism integrated branch and cannot isolate each node's contribution. | Do not estimate or promote from current data. Keep only literature-prior scenarios if a specific use requires them; otherwise omit from the recommended kernel. |
| shared_airflow_and_lumped_structure_joint_response | not_independently_attributed | M3 profiles airflow conditional on fixed structure parameters; no joint free profile or equivalent-candidate held-out response envelope is stored. | No joint calibration. Preserve separate scenario axes or simplify to M0 for current replay use. |

## 为什么目前不报告正式剖面似然区间

已有 P1 热结构 profile 使用条件高斯 VAR(1) 工作误差模型，但残差分布、时间相关与分块稳定性尚未验证。故不使用似然比阈值、不称置信区间、不将最佳网格点解释为参数估计。可报告的仅是有限扫描范围上的描述性目标剖面与情景响应。

## 停止增加复杂度门槛

新增状态/参数只有在以下条件同时满足时才考虑进入推荐配置：现有观测能约束它或它被明确标为固定先验情景；在预先冻结的内部留出上带来超过预先定义实际意义门槛的联合多步/决策收益；对合理初态和边界扰动稳健；收益足以抵偿额外状态初始化、运行维护和失败风险。任一条件不满足时，退回 M0 或把机理保留为情景，不推断其物理上不存在。

## 尚缺证据

- A defensible observation-error and temporal-dependence model before formal likelihood-ratio profile intervals can be reported.
- A held-out response envelope across near-equivalent parameter combinations; current profile files contain selected-candidate held-out results only.
- A predeclared practical-improvement threshold. Since the existing windows were already exposed, any further current-data result remains an internal retrospective check, not an independent test.

## 来源完整性

本报告逐项保存了支撑 JSON 的 SHA-256。现有 profile 记录的输入清单匹配状态见同目录机器结果；哈希证明文件身份，不证明数据独立、参数可辨识或方程正确。
