# 水力管路候选参数溯源状态增量审计（2026-10-01）

## 结论

2026-09-19 的 B0/B3 可选候选闭合审计将 `candidate_hydronic_pipe` 的活动参数列为“未登记”。这条记录对当时检查的共享配置/参数索引仍有意义，但不能作为当前 B7 运行清单的完整描述：冻结的 2026-09-30 Mugrow B7 pilot 结果在 `configuration_and_prior_registry.hydronic_parameters.parameter_bindings` 中逐项记录了 **16 个**管路候选绑定，单位、面积基准、运行值、来源、上游版本、证据等级、校准状态、可辨识性、先验范围状态、默认策略、初始化策略和 fallback 均有字段。

这只关闭“该 pilot 的运行级参数是否显式留痕”这一审计切片，不关闭全局参数索引与运行字段的统一注册，也不证明方程或参数适合 AGC。参数仍是显式情景值：**14 项为 analyst scenario，全部 16 项均标记 `not_AGC_calibrated`**。只有管路热容量有显式数值上下界，且配置明确声明该范围不是统计先验/后验区间；其余数值项声明没有已验证范围。不得把这些值改称 GreenLight/Greenhouses 默认值或 AGC 标定结果。

## 精确范围

16 项由 2 个凝结模型字段、8 个管路/传热标量字段和 6 个辐射目标因子组成。凝结模型选择为 `disabled`，凝结传质系数为 `null`；凝结水质量和潜热通量因此未在此 pilot 中启用。

来源版本记录为 GreenLight commit `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f` 与 Greenhouses Modelica Library commit `89ae0e8097eb0751abce2013d304fa5f9c09b885`；本地管路凝结线性候选单独标记 `local_candidate_v1; no upstream equation claimed`。外部项目只支持方程结构/组件边界参考，不支持 AGC 参数值。

| 证据问题 | 当前结论 |
|---|---|
| pilot 是否逐字段保存 16 个管路绑定 | 是；3 项回归测试验证名称集合、必需元数据字段和凝结关闭状态 |
| 是否属于 AGC 测量或校准 | 否；16/16 为 `not_AGC_calibrated` |
| 是否允许作为 V1 默认值 | 否；14 个活动物理情景值仅允许显式候选配置，2 个凝结字段明确禁用或需显式激活 |
| 是否补齐公共参数索引的精确模型字段映射 | 否；既有 reconciliation 将部分相近字段标记为 `related_hydronic_field_separate_candidate_formulation`，不能把近似别名当作等价绑定 |
| 是否验证了管路模型预测性能 | 否；本审计只验证配置溯源，不验证方程、参数、守恒或预测精度 |

## 可复核证据

- 冻结 pilot：[JSON](../results/agc_v2_b7_free_run_pilot_mugrow_20260930_r12.json)，SHA-256 `6e7a5b75b4073628f61c1a0171b17ea7eb8ce90f7c7ad7c73ac7108022d8f656`。
- 当前多节点参数 crosswalk：[JSON](../knowledge_base/parameter_evidence/v2_multinode_b7_runtime_reconciliation_20260930_r2.json)，SHA-256 `ff187b4a4d459281a0cf1d373af6826a7e669d9abaf0557d4747e823ea58ffea`。
- 冻结配置生成器：[run_v2_b7_free_run_agc_pilot.py](../../experiments/run_v2_b7_free_run_agc_pilot.py)，SHA-256 `1e340ee04d7474bdfb870267d9f3163a8002b272c40fbe942b56fccf81f5fe50`。
- 参数方程/配置接口：[hydronic_pipe.py](../../greenhouse_digital_twin/climate/hydronic_pipe.py)，SHA-256 `b450ca8294c2bc19342a5a65ea7853bffc9b7c5ae4fd68c5dcd3c1f86fd06aa9`。
- 回归合同：[test_b0_b7_hydronic_parameter_provenance.py](../../tests/test_b0_b7_hydronic_parameter_provenance.py)。

## 后续缺口

1. 将运行级参数绑定与统一源注册表建立明确 crosswalk；每个映射标记 `exact`、`derived`、`related_not_equivalent` 或 `unavailable`，不要只凭相似名称匹配。
2. 如提出文献数值先验，逐项记录原方程中的面积基准、几何换算和适用温室；没有可辩护范围时继续保留未知，不用 pilot 情景值制造先验。
3. 管路凝结候选要单独验证表面温度代理与水膜状态缺失的影响；当前关闭状态不能用于声称该机制已接入或验证。

总体状态仍为 `model_status=experimental`、`promotion_status=hold`。本审计不改变默认模型、方程、参数或 B7 正在运行的代码路径。
