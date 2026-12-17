> 此版本被 [r2](agc_b2_resource_interval_time_semantics_20260929_r2.md) 取代：r2 显式要求计数器复位策略，并对“端点单调但复位语义未知”的区间 fail closed。保留 r1 作为迭代审计记录。

# B2 资源累计量区间与时间语义审计

## 结论

新增的高层累计计数器换算把区间量、采样时间和可用时间分开表达，并对跨午夜计数器下降采用 fail-closed 处理。合成审计通过：单调计数器样例得到 5 分钟增量；下降样例保留区间边界，但 `value=null`，不把复位后的读数当作完整区间增量；可用时间未知时保持 `null`。

本审计使用合成样例，不判断 AGC 发布字段是否按日复位，也不证明任何 0/5/10/20/30 分钟延迟是实测值。区间边界约定由调用方显式传入；物理发生时间对于累计区间量保持未知。

## 语义合同

| 输入/条件 | 输出行为 | 证据边界 |
|---|---|---|
| 当前累计值 ≥ 前值 | 输出两次读数之差 | 仅当计数器单调且时间顺序有效 |
| 当前累计值 < 前值 | `value=null`，记录复位/下降未解析 | 不知道复位时刻和计数器上限，无法还原完整区间增量 |
| 当前样本时间 | 记录为 `sample_time` 与 `interval_end` | 不自动等同于物理发生时间或控制器可读时间 |
| `available_time` 未提供 | 序列化为 `null` | 不假定零延迟 |
| 0/5/10/20/30 分钟 | 仅构造可复现的延迟情景 | 不是 AGC 逐记录延迟分布 |

低层 `counter_delta()` 为保持兼容仍返回复位后的当前读数，但现在明确标注覆盖状态为 `partial_after_reset_full_interval_unknown`。跨样本归属应使用新的 `cumulative_counter_pair_to_metered_interval()`，而不应仅依据低层数值结果。

## 验证与交付

- `tests/test_v2b_geometry_resources.py` 和 `tests/test_unified_audit_feature.py`：15 项通过。
- 合成审计 JSON：[`agc_b2_resource_interval_time_semantics_20260929_r1.json`](../results/agc_b2_resource_interval_time_semantics_20260929_r1.json)
- 可复跑脚本：[`audit_b2_resource_interval_time_semantics.py`](../../experiments/audit_b2_resource_interval_time_semantics.py)
- 新合同对 `MeteredObservation` 增加 `physical_time`、`sample_time`、`available_time`；现有适配器以发布行时间作为样本时间，但物理时间和可用时间仍未知，除非调用方明确提供。

该工作推进了 B2 的区间/累计语义和时间边界，不关闭 B0 全字段权限与延迟证据问题，也不改变 V1 默认路径。全局状态保持 `experimental / hold`。
