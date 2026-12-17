# AGC 候选配置参数追溯审计补充（2026-09-19）

## 审计结果

本次针对当前 `reference` 候选配置启用 LED opt-in 路径，构造配置但不推进状态：

- 配置叶字段：390；数值配置值：232；活动数值配置值：232；
- 活动数值未形成追溯元数据的数量：`0`；
- 显式组件参数绑定：142；情景输入绑定：16；
- 其余数值主要是已有绑定的镜像、空气容量派生值、先验范围端点或诊断回显，不应被计作独立可校准参数；
- 几何未知项仍有 5 项，未被静默补成 AGC 测量值。

机器结果：[agc_b0_candidate_config_traceability_20260919_r1.json](../results/agc_b0_candidate_config_traceability_20260919_r1.json)

## 证据边界

该审计只证明此明确构造配置的活动数值都能回溯到参数、情景输入或派生关系；审计状态仍为 `audit_only_partial_explicit_parameter_bindings_not_registry_closed`。它不证明外部先验适用于 AGC、不证明参数可辨识、不证明方程正确，也不覆盖所有实验配置。

当前候选继续保持 `model_status=experimental`、`promotion_status=hold`；V1 默认路径未改变。
