# B1 Reference 10 月 15 日：0.0625/0.125 秒局部步长诊断

生成时间（UTC）：2026-10-06T23:02:50.863346+00:00

使用回顾性天气和实际执行器输入，对同一 Reference 窗口作 0.0625/0.125 秒内部步长比较；隐藏顶部空气湿度仍采用登记的主空气初值代理。本结果只诊断数值步长敏感性，不是独立留出或预测验证。

| 步长 (s) | 状态 | 已处理区间 | 失败时间 UTC | 边界 / 节点 | RH fraction | 上限 |
|---:|---|---:|---|---|---:|---:|
| 0.0625 | StateBoundaryError | 10 | 2024-10-15T00:50:00+00:00 | relative_humidity / top_air | 1.050001623 | 1.050 |
| 0.125 | StateBoundaryError | 10 | 2024-10-15T00:50:00+00:00 | relative_humidity / top_air | 1.050004171 | 1.050 |

比较器全部检查通过：False；原因检查：`{"both_steps_completed": false, "shared_boundary_timestamps": false, "finite_trajectory_metrics": false, "all_thermal_nodes_within_limit": false, "indoor_humidity_within_limit": false, "top_air_humidity_within_limit": false, "indoor_co2_within_limit": false, "flux_balance_bounded_at_both_steps": false}`。

## 解释边界

如果 0.0625 秒仍越过 105% RH 守卫，即使越界量减小，也仍是失败；若此局部窗口未越界，也不等于整日稳定或多团队通过。不得裁剪 RH/水汽或提高边界来制造通过。

该回放不能判定隐藏顶部空气湿度先验是否正确，也不辨识玻璃凝结系数。保持 `experimental/hold`。

复现命令：`python experiments/run_b1_oct15_reference_substep_00625_diagnostic.py`。
机器结果：[agc_b1_oct15_reference_substep_00625_diagnostic_20261007_r1.json](../results/agc_b1_oct15_reference_substep_00625_diagnostic_20261007_r1.json)。
