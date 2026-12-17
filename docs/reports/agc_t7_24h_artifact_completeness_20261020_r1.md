# T7 24小时结果产物完整性审计（r1）

只读审计现有 JSON；未运行温室模型。

- 产物完整性：`incomplete`
- 数据清单哈希匹配：`True`
- V2完成团队：6/6；仅有有限轨迹布尔标记：6/6
- V2 24小时多输出RMSE齐全：0/6；状态范围齐全：0/6
- V1 RMSE/状态范围齐全：6/6 / 6/6

| 团队 | V1 RMSE/范围 | V2完成 | V2有限轨迹布尔值 | V2 24h RMSE | V2状态范围 | 缺失证据 |
|---|---|---|---|---|---|---|
| agrifusion | True/True | True | True | False | False | v2_24h_rmse, v2_state_ranges_and_raw_trace |
| ideas | True/True | True | True | False | False | v2_24h_rmse, v2_state_ranges_and_raw_trace |
| mugrow | True/True | True | True | False | False | v2_24h_rmse, v2_state_ranges_and_raw_trace |
| reference | True/True | True | True | False | False | v2_24h_rmse, v2_state_ranges_and_raw_trace |
| tomatonuts | True/True | True | True | False | False | v2_24h_rmse, v2_state_ranges_and_raw_trace |
| trigger | True/True | True | True | False | False | v2_24h_rmse, v2_state_ranges_and_raw_trace |

## 解释

结果文件记录了 V2 完成状态和有限轨迹布尔值，但没有持久化 V2 RMSE、状态范围或原始轨迹；因此不能独立支持 24 小时预测误差或状态边界符合性结论。

`finite_trace_fields=true` 是运行时产生的汇总布尔值；当前保存的 JSON 未保留逐时轨迹本身，无法事后复核其覆盖字段/时间点，也不能由该布尔值推出状态范围在物理边界内。完成 288/288 区间只证明运行器报告完成，不等价于状态范围审计或预测质量通过。

本审计不补造缺失指标、不重跑全天、不修改原始 JSON 或模型。依据当前约束，24小时 V2 预测误差与状态范围门保持未完成；后续若获准开展同类长回放，必须先把 horizon RMSE、逐状态范围及有限性检查范围纳入保存契约，再运行。模型继续 `experimental / hold`。
