# B0 语义冲突注册审计刷新（2026-09-20）

本版本是对 2026-09-19 字段快照的刷新，不覆盖历史审计文件。当前代码与注册表状态为：

- `irrigation_duration_observed`：`measurement`；
- `drainage_volume_l_m2`：`measurement`；
- `co2_dosing_mass_kg_m2`：注册表仍为 `unknown`，因为发布字段的剂量单位、区间边界和累计/区间含义仍未闭合；
- 三个字段的 `conflict_status` 均保持 `document_version_or_interval_semantics_open`。

该审计只证明未决语义被显式注册并 fail-closed，不证明官方含义已经确认，也不授权将观测字段写入控制命令或物理通量。模型状态保持 `experimental`，晋级状态保持 `hold`。

机器可读证据：[agc_b0_semantic_conflict_registration_audit_20260920.json](../results/agc_b0_semantic_conflict_registration_audit_20260920.json)
