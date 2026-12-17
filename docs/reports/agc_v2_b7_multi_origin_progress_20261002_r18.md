# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T16:03:54.566788+00:00`
- 已完成起点：`1/24`
- 已覆盖团队：`agrifusion`（共 1/6 个）
- 起点列表：`agrifusion/origin_1`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`ee3b3e63aaa3a55c232a856618745e1957ab2024bf1304c9274e0a0453dab6bf`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 1 | -145.9795 | 145.9795 | 8.0000 | +137.9795 |
| 5m | par_umol_m2_s | 1 | -18.3344 | 18.3344 | 5.0000 | +13.3344 |
| 5m | relative_humidity_pct | 1 | -4.6907 | 4.6907 | 0.0000 | +4.6907 |
| 5m | temperature_c | 1 | -1.4069 | 1.4069 | 0.2000 | +1.2069 |
| 30m | co2_ppm | 1 | -285.6830 | 285.6830 | 7.0000 | +278.6830 |
| 30m | par_umol_m2_s | 1 | -28.0139 | 28.0139 | 5.0000 | +23.0139 |
| 30m | relative_humidity_pct | 1 | -18.7094 | 18.7094 | 2.5000 | +16.2094 |
| 30m | temperature_c | 1 | -1.8120 | 1.8120 | 0.3000 | +1.5120 |
| 60m | co2_ppm | 1 | -262.4070 | 262.4070 | 23.0000 | +239.4070 |
| 60m | par_umol_m2_s | 1 | -16.7763 | 16.7763 | 7.0000 | +9.7763 |
| 60m | relative_humidity_pct | 1 | -22.4189 | 22.4189 | 2.1000 | +20.3189 |
| 60m | temperature_c | 1 | -1.5768 | 1.5768 | 0.1000 | +1.4768 |
| 6h | co2_ppm | 1 | -67.6631 | 67.6631 | 283.0000 | -215.3369 |
| 6h | par_umol_m2_s | 1 | +0.0000 | 0.0000 | 25.0000 | -25.0000 |
| 6h | relative_humidity_pct | 1 | -32.0000 | 32.0000 | 5.2000 | +26.8000 |
| 6h | temperature_c | 1 | +0.1844 | 0.1844 | 3.0000 | -2.8156 |
| 24h | co2_ppm | 1 | -206.2486 | 206.2486 | 186.0000 | +20.2486 |
| 24h | par_umol_m2_s | 1 | -61.9770 | 61.9770 | 110.0000 | -48.0230 |
| 24h | relative_humidity_pct | 1 | -33.4262 | 33.4262 | 20.3000 | +13.1262 |
| 24h | temperature_c | 1 | +0.1071 | 0.1071 | 2.5000 | -2.3929 |

## 按已完成团队分别统计

每个 `n` 为该队已完成起点端点数；团队之间不合并。

| 团队 | 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---|---:|---:|---:|---:|---:|
| agrifusion | 5m | co2_ppm | 1 | -145.9795 | 145.9795 | 8.0000 | +137.9795 |
| agrifusion | 5m | par_umol_m2_s | 1 | -18.3344 | 18.3344 | 5.0000 | +13.3344 |
| agrifusion | 5m | relative_humidity_pct | 1 | -4.6907 | 4.6907 | 0.0000 | +4.6907 |
| agrifusion | 5m | temperature_c | 1 | -1.4069 | 1.4069 | 0.2000 | +1.2069 |
| agrifusion | 30m | co2_ppm | 1 | -285.6830 | 285.6830 | 7.0000 | +278.6830 |
| agrifusion | 30m | par_umol_m2_s | 1 | -28.0139 | 28.0139 | 5.0000 | +23.0139 |
| agrifusion | 30m | relative_humidity_pct | 1 | -18.7094 | 18.7094 | 2.5000 | +16.2094 |
| agrifusion | 30m | temperature_c | 1 | -1.8120 | 1.8120 | 0.3000 | +1.5120 |
| agrifusion | 60m | co2_ppm | 1 | -262.4070 | 262.4070 | 23.0000 | +239.4070 |
| agrifusion | 60m | par_umol_m2_s | 1 | -16.7763 | 16.7763 | 7.0000 | +9.7763 |
| agrifusion | 60m | relative_humidity_pct | 1 | -22.4189 | 22.4189 | 2.1000 | +20.3189 |
| agrifusion | 60m | temperature_c | 1 | -1.5768 | 1.5768 | 0.1000 | +1.4768 |
| agrifusion | 6h | co2_ppm | 1 | -67.6631 | 67.6631 | 283.0000 | -215.3369 |
| agrifusion | 6h | par_umol_m2_s | 1 | +0.0000 | 0.0000 | 25.0000 | -25.0000 |
| agrifusion | 6h | relative_humidity_pct | 1 | -32.0000 | 32.0000 | 5.2000 | +26.8000 |
| agrifusion | 6h | temperature_c | 1 | +0.1844 | 0.1844 | 3.0000 | -2.8156 |
| agrifusion | 24h | co2_ppm | 1 | -206.2486 | 206.2486 | 186.0000 | +20.2486 |
| agrifusion | 24h | par_umol_m2_s | 1 | -61.9770 | 61.9770 | 110.0000 | -48.0230 |
| agrifusion | 24h | relative_humidity_pct | 1 | -33.4262 | 33.4262 | 20.3000 | +13.1262 |
| agrifusion | 24h | temperature_c | 1 | +0.1071 | 0.1071 | 2.5000 | -2.3929 |

## 执行器输出误差（独立于环境状态误差）

这里的基线是起点实际输出保持，不是另一个控制器。单位沿用各执行器数据字段（通常为百分比）。

| 团队 | 时距 | 执行器 | n | 候选偏差 | 候选 MAE | 起点输出保持 MAE | 候选−基线 |
|---|---|---|---:|---:|---:|---:|---:|
| agrifusion | 5m | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 5m | energy_screen_position_pct | 1 | +0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 5m | led_activation_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 5m | roof_leeward_opening_pct | 1 | +8.3000 | 8.3000 | 2.3000 | +6.0000 |
| agrifusion | 5m | roof_windward_opening_pct | 1 | +6.0000 | 6.0000 | 0.0000 | +6.0000 |
| agrifusion | 30m | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 30m | energy_screen_position_pct | 1 | +0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 30m | led_activation_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 30m | roof_leeward_opening_pct | 1 | -0.2000 | 0.2000 | 6.2000 | -6.0000 |
| agrifusion | 30m | roof_windward_opening_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 60m | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 60m | energy_screen_position_pct | 1 | +0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 60m | led_activation_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 60m | roof_leeward_opening_pct | 1 | -0.2000 | 0.2000 | 6.2000 | -6.0000 |
| agrifusion | 60m | roof_windward_opening_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 6h | blackout_screen_position_pct | 1 | +0.1000 | 0.1000 | 94.7000 | -94.6000 |
| agrifusion | 6h | energy_screen_position_pct | 1 | +0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 6h | led_activation_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 6h | roof_leeward_opening_pct | 1 | -44.6000 | 44.6000 | 38.2000 | +6.4000 |
| agrifusion | 6h | roof_windward_opening_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 24h | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 24h | energy_screen_position_pct | 1 | -0.1000 | 0.1000 | 89.7000 | -89.6000 |
| agrifusion | 24h | led_activation_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 24h | roof_leeward_opening_pct | 1 | -13.5000 | 13.5000 | 7.1000 | +6.4000 |
| agrifusion | 24h | roof_windward_opening_pct | 1 | -9.7000 | 9.7000 | 9.7000 | +0.0000 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 1 | 145.9795 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 1 | 18.3344 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 1 | 4.6907 |
| 5m | candidate_action_change | changed | temperature_c | 1 | 1.4069 |
| 5m | observed_action_change | changed | co2_ppm | 1 | 145.9795 |
| 5m | observed_action_change | changed | par_umol_m2_s | 1 | 18.3344 |
| 5m | observed_action_change | changed | relative_humidity_pct | 1 | 4.6907 |
| 5m | observed_action_change | changed | temperature_c | 1 | 1.4069 |
| 5m | solar_regime | sunlit | co2_ppm | 1 | 145.9795 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 1 | 18.3344 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 1 | 4.6907 |
| 5m | solar_regime | sunlit | temperature_c | 1 | 1.4069 |
| 30m | candidate_action_change | changed | co2_ppm | 1 | 285.6830 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 1 | 28.0139 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 1 | 18.7094 |
| 30m | candidate_action_change | changed | temperature_c | 1 | 1.8120 |
| 30m | observed_action_change | changed | co2_ppm | 1 | 285.6830 |
| 30m | observed_action_change | changed | par_umol_m2_s | 1 | 28.0139 |
| 30m | observed_action_change | changed | relative_humidity_pct | 1 | 18.7094 |
| 30m | observed_action_change | changed | temperature_c | 1 | 1.8120 |
| 30m | solar_regime | sunlit | co2_ppm | 1 | 285.6830 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 1 | 28.0139 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 1 | 18.7094 |
| 30m | solar_regime | sunlit | temperature_c | 1 | 1.8120 |
| 60m | candidate_action_change | changed | co2_ppm | 1 | 262.4070 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 1 | 16.7763 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 1 | 22.4189 |
| 60m | candidate_action_change | changed | temperature_c | 1 | 1.5768 |
| 60m | observed_action_change | changed | co2_ppm | 1 | 262.4070 |
| 60m | observed_action_change | changed | par_umol_m2_s | 1 | 16.7763 |
| 60m | observed_action_change | changed | relative_humidity_pct | 1 | 22.4189 |
| 60m | observed_action_change | changed | temperature_c | 1 | 1.5768 |
| 60m | solar_regime | sunlit | co2_ppm | 1 | 262.4070 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 1 | 16.7763 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 1 | 22.4189 |
| 60m | solar_regime | sunlit | temperature_c | 1 | 1.5768 |
| 6h | candidate_action_change | changed | co2_ppm | 1 | 67.6631 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 1 | 0.0000 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 1 | 32.0000 |
| 6h | candidate_action_change | changed | temperature_c | 1 | 0.1844 |
| 6h | observed_action_change | changed | co2_ppm | 1 | 67.6631 |
| 6h | observed_action_change | changed | par_umol_m2_s | 1 | 0.0000 |
| 6h | observed_action_change | changed | relative_humidity_pct | 1 | 32.0000 |
| 6h | observed_action_change | changed | temperature_c | 1 | 0.1844 |
| 6h | solar_regime | low_or_dark | co2_ppm | 1 | 67.6631 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 1 | 0.0000 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 1 | 32.0000 |
| 6h | solar_regime | low_or_dark | temperature_c | 1 | 0.1844 |
| 24h | candidate_action_change | changed | co2_ppm | 1 | 206.2486 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 1 | 61.9770 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 1 | 33.4262 |
| 24h | candidate_action_change | changed | temperature_c | 1 | 0.1071 |
| 24h | observed_action_change | changed | co2_ppm | 1 | 206.2486 |
| 24h | observed_action_change | changed | par_umol_m2_s | 1 | 61.9770 |
| 24h | observed_action_change | changed | relative_humidity_pct | 1 | 33.4262 |
| 24h | observed_action_change | changed | temperature_c | 1 | 0.1071 |
| 24h | solar_regime | sunlit | co2_ppm | 1 | 206.2486 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 1 | 61.9770 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 1 | 33.4262 |
| 24h | solar_regime | sunlit | temperature_c | 1 | 0.1071 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes cover 1 of 6 teams: agrifusion. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r18.json`
