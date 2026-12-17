# B1 Reference 10 月 15 日：0.125/0.25 秒当前源码边界诊断

生成时间（UTC）：2026-10-06T01:55:41.987846+00:00

在当前源码与既有 10 月 15 日 Reference 失败时段相同的条件下，对比 0.125 s 与 0.25 s。使用回顾性天气和实际执行器输入；只选择 Reference 隔间，不是独立留出，也不是预测验证。隐藏顶部空气湿度仍采用登记的主空气初值代理。

| 步长 (s) | 状态 | 已处理区间 | 失败时间 UTC | 边界 / 节点 | RH fraction | 上限 |
|---:|---|---:|---|---|---:|---:|
| 0.125 | StateBoundaryError | 10 | 2024-10-15T00:50:00+00:00 | relative_humidity / top_air | 1.050004171 | 1.050 |
| 0.25 | StateBoundaryError | 10 | 2024-10-15T00:50:00+00:00 | relative_humidity / top_air | 1.050004013 | 1.050 |

登记比较通过：False；原因检查：`{"both_steps_completed": false, "shared_boundary_timestamps": false, "finite_trajectory_metrics": false, "all_thermal_nodes_within_limit": false, "indoor_humidity_within_limit": false, "top_air_humidity_within_limit": false, "indoor_co2_within_limit": false, "flux_balance_bounded_at_both_steps": false}`。

## 边界

更小步长若仅将越界量变小但仍触发 RH 边界，不能算通过；若没有触发，也只说明该局部固定步长场景继续推进，仍需评估后续区间及六队完整窗口。不得以裁剪 RH/水汽或改大 105% 上限替代物理诊断。

结果不辨识玻璃凝结系数，也不验证隐藏顶部空气湿度先验；候选保持 `experimental/hold`。

复现命令：`python experiments/run_b1_oct15_reference_finer_step_diagnostic.py`。
机器结果：[agc_b1_oct15_reference_finer_step_diagnostic_20261006_r2.json](../results/agc_b1_oct15_reference_finer_step_diagnostic_20261006_r2.json)。
