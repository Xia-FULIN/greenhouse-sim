# V2 B1 多节点固定步长稳定性矩阵（当前源码复核）

运行时间：`2026-09-19T02:07:05.558915+00:00`  
状态：`synthetic numerical stress test`; `model_status=experimental`; `promotion_status=hold`。

## 覆盖与结果

矩阵覆盖 15 个合成状态/幕位×流量先验条件、150 个固定步长运行（每次 3600 s）。完成 115 次，显式拒绝 35 次。

| 场景 | 流量先验端点 | 完成步长 (s) | 拒绝步长 (s) |
|---|---|---|---|
| screens_open_warm_dry_top_large_co2_gradient | low_reference_anchor | 0.25, 0.5, 1 | 2, 2.5, 3, 4, 5, 10, 20 |
| screens_open_warm_dry_top_large_co2_gradient | intermediate_analysis_scenario | 0.25, 0.5, 1 | 2, 2.5, 3, 4, 5, 10, 20 |
| screens_open_warm_dry_top_large_co2_gradient | high_analyst_prior_endpoint | 0.25, 0.5, 1 | 2, 2.5, 3, 4, 5, 10, 20 |
| screens_partial_cold_humid_top_large_co2_gradient | low_reference_anchor | 0.25, 0.5, 1, 2, 2.5, 3 | 4, 5, 10, 20 |
| screens_partial_cold_humid_top_large_co2_gradient | intermediate_analysis_scenario | 0.25, 0.5, 1, 2, 2.5, 3 | 4, 5, 10, 20 |
| screens_partial_cold_humid_top_large_co2_gradient | high_analyst_prior_endpoint | 0.25, 0.5, 1, 2, 2.5, 3 | 4, 5, 10, 20 |
| screens_closed_near_equilibrium | low_reference_anchor | 0.25, 0.5, 1, 2, 2.5, 3, 4, 5, 10, 20 | 无 |
| screens_closed_near_equilibrium | intermediate_analysis_scenario | 0.25, 0.5, 1, 2, 2.5, 3, 4, 5, 10, 20 | 无 |
| screens_closed_near_equilibrium | high_analyst_prior_endpoint | 0.25, 0.5, 1, 2, 2.5, 3, 4, 5, 10, 20 | 无 |
| energy_open_blackout_closed_cold_humid_top | low_reference_anchor | 0.25, 0.5, 1, 2, 2.5, 3, 4, 5, 10, 20 | 无 |
| energy_open_blackout_closed_cold_humid_top | intermediate_analysis_scenario | 0.25, 0.5, 1, 2, 2.5, 3, 4, 5, 10, 20 | 无 |
| energy_open_blackout_closed_cold_humid_top | high_analyst_prior_endpoint | 0.25, 0.5, 1, 2, 2.5, 3, 4, 5, 10 | 20 |
| energy_closed_blackout_open_warm_humid_high_co2_top | low_reference_anchor | 0.25, 0.5, 1, 2, 2.5, 3, 4, 5, 10, 20 | 无 |
| energy_closed_blackout_open_warm_humid_high_co2_top | intermediate_analysis_scenario | 0.25, 0.5, 1, 2, 2.5, 3, 4, 5, 10, 20 | 无 |
| energy_closed_blackout_open_warm_humid_high_co2_top | high_analyst_prior_endpoint | 0.25, 0.5, 1, 2, 2.5, 3, 4, 5, 10 | 20 |

完成运行的守恒账本闭合：`True`。不使用状态裁剪或自适应步长；拒绝表示给定 Euler 子步违反库存边界。每次拒绝同时保留 `failure_diagnostics`，可机器读取越界节点、显式 Euler 正性上限和主导机制。该矩阵仅说明列出的合成初态/参数情景，不提供 AGC 安全步长或隐藏状态验证。

## 源码版本

- `experiments\run_v2_b1_multinode_stability_matrix.py`: `7d89702c71955f4b7cc719fb423462a23fa5d1533e40e2f4f6fcb1dcf17192a3`
- `experiments\run_v2_b1_multinode_timestep_convergence.py`: `8f15b6ef19faf16b5ee43e5414dffb2b32d433da6ecb7194749abe91c81abe8f`
- `greenhouse_digital_twin\climate\multinode_thermal.py`: `2d83c85231f8335ebb3d1dabc66fd4b6d10ff0d1c144d9102c1cc31dc35af770`
- `greenhouse_digital_twin\climate\conservation_solver.py`: `d7ef585d2082a9ee46c8dc2d1116f89fb2ca5b3dbf870407bfc7d96ad9e08024`

与历史结果的差异应结合这些源码哈希解释；旧产物未覆盖。流量系数与隐藏状态仍为分析者情景，不是 AGC 校准量。
