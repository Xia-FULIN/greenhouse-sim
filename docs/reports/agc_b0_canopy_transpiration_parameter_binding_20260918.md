# B0 参数追溯增量：冠层蒸腾

## 结果

把 V2 候选冠层蒸腾的 21 个数值参数逐项接入显式来源绑定：本次审计总计 **96** 个运行参数显式绑定（短波 21、共享通风 10、多节点热湿 44、冠层蒸腾 21）。机器审计为 [agc_b0_candidate_config_traceability_20260918_r4.json](../results/agc_b0_candidate_config_traceability_20260918_r4.json)，参数索引为 [agc_b0_unified_parameter_index_20260918_r2.json](../results/agc_b0_unified_parameter_index_20260918_r2.json)。此前 r3 与旧索引均保留，未覆盖。

## 证据与边界

- 本地参数字段、运行值和单位来自候选组件配置；来源方程逐式对照固定版本的 Greenhouses-Library `MV_CanopyTranspiration.mo`、Vanthoor (2011) 第 8 章以及 GreenLight 归档的方程注册表。这里登记的是来源映射，不表示上游代码被复制或其运行结果被直接接入。
- 21 个值均没有被称作 AGC 实测/校准值。现有观测不能识别冠层温度、气孔阻力与蒸腾的独立贡献；注册表对低/高范围明确标记为“统计先验/验证范围不可得”，不从文献单点值伪造概率区间。
- 蒸腾 VPD 阻力上限有明确来源差异：候选采用 Greenhouses-Library 活跃方程的 3.8；GreenLight 归档方程登记了 5.8。该选择是可审计的方程版本选择，不是 AGC 证据裁决。
- `pressure_pa=101325` 单独标为分析者的环境压力假设，不归因于上游模型或 AGC。
- 状态仍为 `experimental`、`promotion_status=hold`；补齐溯源只提高审计闭合度，不构成模型验证、参数辨识或晋级依据。

## 尚未闭合

候选组合的参数追溯仍为部分闭合。作物过程、加热管、其他执行器及一部分场景参数仍未逐项显式绑定；字段名/参数族匹配不能替代真实来源绑定。隐藏冠层状态也没有对应 AGC 温度观测，后续只能报告先验敏感性和外部可观测量预测，不宣称其状态已被辨识。
