# P1 聚合结构近等价参数响应：当前源码复核

## 结论

在不重新选择参数、不改窗口、不增加数据的条件下，用当前工作区源码重新运行了原先固定的 67 组近等价 P1 参数×12 个评估窗口。新旧两次的804个组合全部完成；每个组合、每个时距/输出的指标以及总体响应/RMSE差摘要均精确一致。新运行涉及的加载源码哈希全部匹配当前工作区，输入数据哈希全部匹配 manifest。

这修复的是来源时效与可复现性，不提升证据独立性：窗口与数据此前已暴露；P1−V1仍是相同天气/实测执行器输入下的条件差，不是因果动作响应、正式似然区间或隐藏温度状态辨识。67组的0.1%训练目标带是描述性情景集合，不是统计置信集合。

| 核查项 | 结果 |
|---|---|
| same_fixed_candidate_window_keys | 通过 |
| candidate_parameter_count_unchanged | 通过 |
| all_candidate_windows_completed | 通过 |
| same_statuses | 通过 |
| same_per_candidate_horizon_metrics_exact | 通过 |
| same_aggregate_response_summaries_exact | 通过 |
| same_aggregate_rmse_delta_summaries_exact | 通过 |
| all_current_data_hashes_match_manifest | 通过 |
| all_current_loaded_source_hashes_match | 通过 |
| model_not_promoted | 通过 |

参数组间的末态变化方向和多输出误差仍存在混合或近零响应，单个网格最优值不能代表已辨识的AGC参数。决定不变：聚合结构只作先验范围明确的情景，不进默认，不在同一窗口上加密网格；候选 `experimental / hold`。

输入：`docs/results/agc_t5_lumped_structure_response_equivalence_20261020_r4.json`；当前源码重跑：`docs/results/agc_t5_lumped_structure_response_equivalence_20261021_r1.json`。机器结果：`docs/results/agc_t5_lumped_structure_current_source_reconciliation_20261021_r1.json`。
