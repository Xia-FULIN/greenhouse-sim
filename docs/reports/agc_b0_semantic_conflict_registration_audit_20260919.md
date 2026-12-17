# AGC 未确认语义注册审计（2026-09-19）

本轮没有裁决官方文档版本冲突，而是修正“未确认字段仍显示为 clear”的可审计性问题。

以下三个字段现在同时出现在语义注册层和 schema 映射层，并明确标记为开放语义：

- `energy/co2_dosage`：质量单位存在，但区间/累计语义和可用边界未确认；
- `compartment/water_supply/water_flow_duration`：暂标为 `unknown`，不自动解释为命令、单次灌水量或瞬时流量；
- `compartment/water_drain/water_volume`：保留注册表与旧映射之间的类型差异，并标记为文档版本/区间语义开放。

审计只证明这些冲突已被显式记录并 fail-closed，不代表它们已经得到官方裁决。

机器结果：[JSON](../results/agc_b0_semantic_conflict_registration_audit_20260919.json)。
