# V2 B1 多节点固定步长稳定性矩阵（当前源码复核）

运行时间：`2026-09-18T11:10:25.025028+00:00`
状态：`synthetic numerical stress test`; `model_status=experimental`; `promotion_status=hold`。

## 覆盖与结果

矩阵覆盖 6 个合成状态/幕位×流量先验条件、60 个固定步长运行（每次 3600 s）。完成 38 次，显式拒绝 22 次。

| 场景 | 流量先验端点 | 完成步长 (s) | 拒绝步长 (s) |
|---|---|---|---|
| screens_open_warm_dry_top_large_co2_gradient | low_reference_anchor | 0.25, 0.5, 1 | 2, 2.5, 3, 4, 5, 10, 20 |
| screens_open_warm_dry_top_large_co2_gradient | high_analyst_prior_endpoint | 0.25, 0.5, 1 | 2, 2.5, 3, 4, 5, 10, 20 |
| screens_partial_cold_humid_top_large_co2_gradient | low_reference_anchor | 0.25, 0.5, 1, 2, 2.5, 3 | 4, 5, 10, 20 |
| screens_partial_cold_humid_top_large_co2_gradient | high_analyst_prior_endpoint | 0.25, 0.5, 1, 2, 2.5, 3 | 4, 5, 10, 20 |
| screens_closed_near_equilibrium | low_reference_anchor | 0.25, 0.5, 1, 2, 2.5, 3, 4, 5, 10, 20 | 无 |
| screens_closed_near_equilibrium | high_analyst_prior_endpoint | 0.25, 0.5, 1, 2, 2.5, 3, 4, 5, 10, 20 | 无 |

完成运行的守恒账本闭合：`True`。不使用状态裁剪或自适应步长；拒绝表示给定 Euler 子步违反库存边界。该矩阵仅说明列出的合成初态/参数情景，不提供 AGC 安全步长或隐藏状态验证。

## 源码版本

- `experiments\run_v2_b1_multinode_stability_matrix.py`: `da6129b672956c9b67653ca15d52a4ee0019d70d4ba0d577edb3a6cdf0b03778`
- `experiments\run_v2_b1_multinode_timestep_convergence.py`: `aed137ae6fc90e9ffda5b68d339937f3134c768a974a5fd8711068f818064fc6`
- `greenhouse_digital_twin\climate\multinode_thermal.py`: `bbaec5a287b826a16836230e9cf67be43b2b25fe146d1110134eb8de10363e4f`
- `greenhouse_digital_twin\climate\conservation_solver.py`: `d28141c3595889f1b639d607f6917d4d5a7ad9569fe3009459c8d718c905b83a`

与历史结果的差异应结合这些源码哈希解释；旧产物未覆盖。流量系数与隐藏状态仍为分析者情景，不是 AGC 校准量。
