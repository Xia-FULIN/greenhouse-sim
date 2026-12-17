# 共享通风近等价面积情景：当前源码复核

将旧分析中预先选出的两个尺度0.05/0.1固定不变，在同一组三队×十个已暴露窗口上用当前源码复跑。60/60组合完成；逐窗口×时距×输出指标及整体终态/RMSE差统计与旧结果精确一致。7个数据输入与manifest匹配，127个加载源码哈希匹配当前工作区。未重新选择尺度或搜索新的参数。

这只补强来源时效和可复现性，不增加独立性。0.05是六点扫描下界，不是已辨识的AGC有效面积或换气率；倍率也无法分开真实窗口面积、流量系数、防虫网阻力、泄漏和有效空气体积。天气及实测执行器输出是条件输入，M1−V1不是开窗动作因果效应。

| 核查 | 结果 |
|---|---|
| same_frozen_scale_set | 通过 |
| same_fixed_window_candidate_keys | 通过 |
| all_current_runs_complete | 通过 |
| same_run_statuses | 通过 |
| same_per_window_multioutput_horizon_metrics_exact | 通过 |
| same_aggregate_terminal_response_exact | 通过 |
| same_aggregate_rmse_delta_exact | 通过 |
| all_timeseries_inputs_match_manifest | 通过 |
| all_current_loaded_source_hashes_match | 通过 |
| candidate_not_promoted | 通过 |

决策不变：同一质量流驱动热、水汽与CO₂交换的守恒结构可继续作为候选机制；M1当前几何/倍率不升为默认，物理通风强度仅作边界明确的情景。模型 `experimental / hold`。

旧结果：`docs/results/agc_t6_shared_airflow_response_equivalence_20261020_r2.json`；当前源码结果：`docs/results/agc_t6_shared_airflow_response_equivalence_20261021_r1.json`；机器审计：`docs/results/agc_t6_shared_airflow_current_source_reconciliation_20261021_r1.json`。
