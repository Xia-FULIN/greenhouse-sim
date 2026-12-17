> 此版本被 [r4](agc_b2_resource_interval_time_semantics_20260929_r4.md) 取代，以更新序列化合同的兼容性检查和输入源码哈希。

# B2 资源累计量区间与时间语义审计（r3）

## 结论

资源计数器区间转换现在要求调用方同时显式给出计数器复位策略与证据等级。只有 `reset_policy="never_resets"` 且端点单调时才产生数值差分；对 `daily_reset`、`reset_possible` 或 `unknown`，区间值保持 `null`。计数器下降时保留区间和采样边界，但不猜测跨复位的增量。

合成审计通过：无复位情景 `10→15` 得到 5；跨午夜 `1435→0` 未解析；复位策略未知的单调端点也未解析。所有案例都显式标记 `synthetic_contract_probe`。0/5/10/20/30 分钟是时间字段接口情景，不是 AGC 延迟测量。

## 时间与证据语义

| 字段 | 行为 | 未推断内容 |
|---|---|---|
| `interval_start/end` | 保留两次累计读数样本边界 | 边界约定需调用方声明 |
| `sample_time` | 记录区间末次读数采样时间 | 不等同于过程发生时间或可用时间 |
| `physical_time` | 累计区间量保持 `null` | 不把区间量写成瞬时物理事件 |
| `available_time` | 仅在明确提供时记录 | 未知不等同零延迟 |
| `counter_reset_policy` | 跟随结果记录 | AGC 字段的实际复位行为待证 |
| `evidence_level` | 必须由调用方提供 | 合成情景不会默认伪装成 measured |

低层兼容函数 `counter_delta()` 在计数器下降时仍提供复位后的读数，但通过 `coverage_status=partial_after_reset_full_interval_unknown` 标明不完整。完整区间转换使用 `cumulative_counter_pair_to_metered_interval()`。

## 验证与交付

- 资源换算、语义适配器、V2 合同和快照相关测试：**81 项通过**。
- 合成审计结果：[`agc_b2_resource_interval_time_semantics_20260929_r3.json`](../results/agc_b2_resource_interval_time_semantics_20260929_r3.json)
- 可复跑审计：[audit_b2_resource_interval_time_semantics.py](../../experiments/audit_b2_resource_interval_time_semantics.py)
- 当前工作区 SHA-256 快照：[agc_b0_current_snapshot_20260929_r84.json](../results/agc_b0_current_snapshot_20260929_r84.json)

该工作推进 B2 的资源区间和时间语义合同；不确认 AGC 实际计数器复位规则，不关闭 B0 的全字段权限/可用时间缺口，也不改变 V1 默认模型。状态仍是 `experimental / hold`。
