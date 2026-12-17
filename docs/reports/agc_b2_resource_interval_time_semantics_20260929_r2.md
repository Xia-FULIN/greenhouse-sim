> 此版本被 [r3](agc_b2_resource_interval_time_semantics_20260929_r3.md) 取代；r3 要求证据等级显式传入，避免合成算例被误标为实测推导。

# B2 资源累计量区间与时间语义审计（r2）

## 结论

累计计数器不能仅凭两个递增端点就自动假设“期间没有发生复位后又追上前值”。新接口只有在调用方明确声明 `reset_policy="never_resets"` 且端点单调时才输出差分；对于 `daily_reset`、`reset_possible` 或 `unknown`，区间值保持 `null`。端点下降时同样不推算跨复位总量，因为复位发生时刻和计数器范围/行为没有证据。

合成审计通过：明确的无复位情景 `10→15` 得到 5；跨午夜样例 `1435→0` 未解析；复位语义未知的递增端点也未解析。5 个可用时间情景（0/5/10/20/30 分钟）仅验证时间字段接口，不代表 AGC 延迟事实。

## 时间与区间约定

| 字段 | r2 行为 | 未推断内容 |
|---|---|---|
| `interval_start/end` | 保留两次累计读数的样本边界 | 调用方需声明边界约定 |
| `sample_time` | 记录区间末次读数的采样时间 | 不自动代表物理过程发生时间 |
| `physical_time` | 区间累计量保持 `null` | 不把区间总量伪装成瞬时发生量 |
| `available_time` | 只有调用方提供证据才填写 | 未知不等于零延迟 |
| `counter_reset_policy` | 作为必需的转换假设保留 | AGC 具体发布计数器复位规则仍待核实 |

旧版低层 `counter_delta()` 为兼容仍返回复位后的当前读数，但 `coverage_status` 明确为 `partial_after_reset_full_interval_unknown`。将其结果用于完整区间耗量会漏掉复位前部分。新业务换算应使用 `cumulative_counter_pair_to_metered_interval()`。

## 验证和证据边界

- 合成审计涵盖递增、跨午夜下降、复位策略未知、显式可用时间及未知可用时间。
- `tests/test_v2b_geometry_resources.py` 与 `tests/test_unified_audit_feature.py`、V2 合同和快照回归均通过（详见本轮测试输出）。
- 机器结果：[`agc_b2_resource_interval_time_semantics_20260929_r2.json`](../results/agc_b2_resource_interval_time_semantics_20260929_r2.json)
- 可复跑实验：[`audit_b2_resource_interval_time_semantics.py`](../../experiments/audit_b2_resource_interval_time_semantics.py)

本项推进 B2 的区间/累计换算与时间语义；不关闭 B0 的字段权限、官方单位和 AGC 实际复位规则问题，不改变 V1 默认路径。模型保持 `experimental / hold`。
