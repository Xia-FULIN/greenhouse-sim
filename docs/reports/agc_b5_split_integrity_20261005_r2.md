# B5 参数开发切分完整性审计

本审计只检查分区边界、角色隔离和数据行覆盖；不运行模型、不拟合或选择参数，也不计算验证指标。

当前切分：chronological per-team row-count split，校准比例 `70%`。各队截止时刻并不统一：

| 团队 | 校准截止 UTC |
|---|---|
| agrifusion | 2024-10-27T21:30:00+00:00 |
| mugrow | 2024-10-21T14:20:00+00:00 |
| tomatonuts | 2024-10-28T14:20:00+00:00 |

| 分区 | 行数 | 覆盖团队 |
|---|---:|---|
| calibration | 45890 | agrifusion, mugrow, tomatonuts |
| temporal_validation | 19669 | agrifusion, mugrow, tomatonuts |
| compartment_validation | 43226 | ideas, trigger |
| reference | 21181 | reference |

## 结论边界

完整性检查：`{'calibration_and_temporal_validation_disjoint_by_row_and_timestamp': True, 'compartment_validation_excludes_calibration_and_reference_teams': True, 'all_input_rows_accounted_for_exactly_once': True}`。但这是已发布且已被历史分析查看的数据，故 `untouched_final_holdout=false`；它只能作为回溯性开发切分，不能作为正式独立留出成功。
各队校准截止日因行数比例不同而不同；跨队比较时，共享天气/季节条件并未被一个共同日历界点锁定。未来需要在新数据或尚未查看的时间段到来前冻结共同日历界点和最终留出队列。

因此 B5 仍为 `not_passed`，模型仍为 `experimental / hold`。本审计不是参数后验、滞后因果识别或预测验证。

机器结果：[agc_b5_split_integrity_20261005_r2.json](../results/agc_b5_split_integrity_20261005_r2.json)。
