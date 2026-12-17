# V2 B1 多节点固定步长稳定性矩阵（当前源码复核）

运行时间：`2026-09-18T18:47:24.090843+00:00`  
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

完成运行的守恒账本闭合：`True`。不使用状态裁剪或自适应步长；拒绝表示给定 Euler 子步违反库存边界。该矩阵仅说明列出的合成初态/参数情景，不提供 AGC 安全步长或隐藏状态验证。

## 失败账本归因

35 个拒绝格均为 `water-mass update crossed zero`，不是 CO₂库存失败：首个越界节点为 `top_air` 的 29 格、`indoor_air` 的 6 格。错误信息中的机制出现次数为 `screen.interzone_air_exchange` 35 次，另有 13 格同时包含 `phase_change.glass_condensation.top_air`。计数允许同一失败含多个贡献机制，不能相加为失败格数。

这说明此次拒绝由空气区水汽局部库存正性约束触发，主导交换记录指向幕间交换；部分 top-air 失败还受玻璃凝结同步影响。内部节点交换及其凝结边界必须按现有中央库存账本一起看，不能把 35 格说成温室总水量不守恒。完成格的边界账本仍闭合。失败时已记录节点初始库存、净变化率、Euler 正性上限、方向、机制 ID 与凝结贡献，机器细节在 JSON 对应 `failure` 字段。

增加的中间交换系数 `0.001` 是分析者情景点，不是 AGC 先验均值；在原三个状态组里，低/中/高系数的接受步长集合相同。两个新增的非对称幕/反向梯度组合中，低与中情景接受到 20 s，而高系数情景的 20 s 被拒绝、10 s 完成。由于新增组合同时改变幕位、上下空气状态和外界条件，不能将此差别单独归因为某一个因素。下一版应对这些因素做受控因子组合，并扩展到有依据的流量先验范围；目前不得把 10 s 或任何其它点宣称为通用安全上限。

## 源码版本

- `experiments\run_v2_b1_multinode_stability_matrix.py`: `7d89702c71955f4b7cc719fb423462a23fa5d1533e40e2f4f6fcb1dcf17192a3`
- `experiments\run_v2_b1_multinode_timestep_convergence.py`: `aed137ae6fc90e9ffda5b68d339937f3134c768a974a5fd8711068f818064fc6`
- `greenhouse_digital_twin\climate\multinode_thermal.py`: `7f2f5bd274ae7e31b9adbc68e2f339dedf31b4d6664c26b63ae83c69a74bafcd`
- `greenhouse_digital_twin\climate\conservation_solver.py`: `9f97c64412db22e6b21f84683f4f8db5c27b1ee20d791376b9d99ba5a3998d9e`

与历史结果的差异应结合这些源码哈希解释；旧产物未覆盖。流量系数与隐藏状态仍为分析者情景，不是 AGC 校准量。
