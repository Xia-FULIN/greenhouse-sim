# B0 未映射字段候选语义审计

## 结果

对已发布但尚未进入本地规范映射的 63 个字段进行了保守候选分类：29 个 `measurement`、3 个 `physical_output`、10 个 `setpoint`、10 个 `vip`、11 个仍为 `unknown`。

分类只使用字段名后缀和 `channel_info.json` 的类型元数据，未修改 `schema_map.json`，未赋予写入权限，未补造可用时间、区间边界或面积基准。所有字段的 `write_authority` 保持 `unresolved`，运行时映射全部禁止自动采用。

## 解释边界

例如以 `_setpoint` 或 `_vip` 结尾的字段可以作为候选语义，但这不等于官方已经确认其控制权限或 VIP 定义；`physical_output` 候选也不等于原始命令回读。静态参数、累计量、区间量和异常字段仍需结合官方文档版本、原始控制日志或发布者说明确认。

机器可读结果：`docs/results/agc_b0_unmapped_field_candidate_semantics_audit_20260920.json`。

模型状态继续为 `experimental`，晋级状态继续为 `hold`。
