# B2 观测计量字段边界审计

本审计验证两个尚未完成官方语义确认的字段不会被错误接入 V2 瞬时执行器链：CO₂ 剂量计量值和灌溉水流时长。

结果：

- CO₂ 剂量不进入 `observed_output_to_v2_physical_states()`；
- 灌溉时长不进入 `observed_output_to_v2_physical_states()`；
- 兼容适配器中的灌溉时长标记为 `metered_observation` 和 `metered_interval`，并明确 `not_a_command`；
- CO₂ 实际状态仍作为观测到的设备输出保留，但不被解释为剂量标定或控制命令。
- 新增 `observed_output_to_metered_observations()`；对于 CO₂ 剂量、灌溉时长和排液量，调用方若不显式提供 `metered_interval` 或 `metered_cumulative` 语义，适配器会拒绝生成计量记录。

这项审计只证明“错误回灌已被阻断”，不证明 AGC 字段的正式区间/累计语义、CO₂ 阀门标定、灌溉单次体积、设备边界或面积分母。模型仍为 `experimental`，晋级状态仍为 `hold`。

机器结果：[agc_b2_observed_meter_boundary_audit_20260920.json](../results/agc_b2_observed_meter_boundary_audit_20260920.json)
