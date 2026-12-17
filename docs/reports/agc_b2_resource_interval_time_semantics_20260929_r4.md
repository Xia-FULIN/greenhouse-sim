# B2 资源累计量区间与时间语义审计（r4）

累计计数器只有在调用方明确声明 `reset_policy="never_resets"` 且两次读数单调时才产生区间差分。对 `daily_reset`、`reset_possible` 或 `unknown`，以及任何观测到的计数器下降，区间值均保持 `null`；边界和末次采样时间仍保留。区间边界约定、复位策略和证据等级均由调用方显式传入。

合成审计通过：无复位情景 `10→15` 得到 5；跨午夜 `1435→0` 未解析；复位策略未知但端点单调的情况也未解析。所有合成读数均标为 `synthetic_contract_probe`。0/5/10/20/30 分钟可用时间仅为接口情景，不是 AGC 延迟事实。

`MeteredObservation` 现在支持独立的 `physical_time`、`sample_time`、`available_time` 和 `counter_reset_policy` 字段。AGC 发布行时间只用作样本时间；物理时间、可用时间未知时维持 `null`。新增测试还确认旧版位置参数中的 source/evidence 次序保持兼容。

验证结果：资源换算、语义适配器、V2 合同和快照相关测试 **82 项通过**。脚本、测试和实现文件 SHA-256 均记录在机器结果中：[审计 JSON](../results/agc_b2_resource_interval_time_semantics_20260929_r4.json)。[可复跑脚本](../../experiments/audit_b2_resource_interval_time_semantics.py)。当前工作区哈希快照为 [r85](../results/agc_b0_current_snapshot_20260929_r85.json)，包含 647 个源文件和 24/24 匹配的数据文件。

此项只推进 B2 资源区间和时间语义，不确认 AGC 计数器复位规则，不关闭全字段权限/可用时间缺口，不改变 V1 默认路径。模型仍为 `experimental / hold`。
