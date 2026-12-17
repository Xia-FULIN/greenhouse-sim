# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T16:27:56.113492+00:00`
- 已完成起点：`3/24`
- 已覆盖团队：`agrifusion`（共 1/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`2b456a0d7a12299d66482d8a12ba35d678e3e9616d7a738992d1f71f2420b67d`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 3 | -117.2692 | 117.2692 | 16.0000 | +101.2692 |
| 5m | par_umol_m2_s | 3 | -50.4122 | 50.4122 | 10.3333 | +40.0789 |
| 5m | relative_humidity_pct | 3 | -2.0344 | 3.1335 | 1.6000 | +1.5335 |
| 5m | temperature_c | 3 | -1.3292 | 1.3292 | 0.2333 | +1.0958 |
| 30m | co2_ppm | 3 | -282.2572 | 282.2572 | 26.6667 | +255.5906 |
| 30m | par_umol_m2_s | 3 | -39.7793 | 39.7793 | 11.6667 | +28.1127 |
| 30m | relative_humidity_pct | 3 | -20.4473 | 20.4473 | 1.2333 | +19.2139 |
| 30m | temperature_c | 3 | -1.5785 | 1.5785 | 0.2000 | +1.3785 |
| 60m | co2_ppm | 3 | -283.7086 | 283.7086 | 19.3333 | +264.3753 |
| 60m | par_umol_m2_s | 3 | -21.0708 | 21.0708 | 27.6667 | -6.5959 |
| 60m | relative_humidity_pct | 3 | -24.5182 | 24.5182 | 1.2333 | +23.2848 |
| 60m | temperature_c | 3 | -1.5933 | 1.5933 | 0.4000 | +1.1933 |
| 6h | co2_ppm | 3 | -95.6751 | 95.6751 | 236.3333 | -140.6582 |
| 6h | par_umol_m2_s | 3 | +0.0000 | 0.0000 | 51.3333 | -51.3333 |
| 6h | relative_humidity_pct | 3 | -32.4951 | 32.4951 | 6.4000 | +26.0951 |
| 6h | temperature_c | 3 | -0.1059 | 0.2789 | 3.8000 | -3.5211 |
| 24h | co2_ppm | 3 | -279.8754 | 279.8754 | 75.6667 | +204.2088 |
| 24h | par_umol_m2_s | 3 | -43.6350 | 43.6350 | 49.6667 | -6.0317 |
| 24h | relative_humidity_pct | 3 | -35.3666 | 35.3666 | 8.0667 | +27.3000 |
| 24h | temperature_c | 3 | -0.0360 | 0.1074 | 0.9000 | -0.7926 |

## 按已完成团队分别统计

每个 `n` 为该队已完成起点端点数；团队之间不合并。

| 团队 | 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---|---:|---:|---:|---:|---:|
| agrifusion | 5m | co2_ppm | 3 | -117.2692 | 117.2692 | 16.0000 | +101.2692 |
| agrifusion | 5m | par_umol_m2_s | 3 | -50.4122 | 50.4122 | 10.3333 | +40.0789 |
| agrifusion | 5m | relative_humidity_pct | 3 | -2.0344 | 3.1335 | 1.6000 | +1.5335 |
| agrifusion | 5m | temperature_c | 3 | -1.3292 | 1.3292 | 0.2333 | +1.0958 |
| agrifusion | 30m | co2_ppm | 3 | -282.2572 | 282.2572 | 26.6667 | +255.5906 |
| agrifusion | 30m | par_umol_m2_s | 3 | -39.7793 | 39.7793 | 11.6667 | +28.1127 |
| agrifusion | 30m | relative_humidity_pct | 3 | -20.4473 | 20.4473 | 1.2333 | +19.2139 |
| agrifusion | 30m | temperature_c | 3 | -1.5785 | 1.5785 | 0.2000 | +1.3785 |
| agrifusion | 60m | co2_ppm | 3 | -283.7086 | 283.7086 | 19.3333 | +264.3753 |
| agrifusion | 60m | par_umol_m2_s | 3 | -21.0708 | 21.0708 | 27.6667 | -6.5959 |
| agrifusion | 60m | relative_humidity_pct | 3 | -24.5182 | 24.5182 | 1.2333 | +23.2848 |
| agrifusion | 60m | temperature_c | 3 | -1.5933 | 1.5933 | 0.4000 | +1.1933 |
| agrifusion | 6h | co2_ppm | 3 | -95.6751 | 95.6751 | 236.3333 | -140.6582 |
| agrifusion | 6h | par_umol_m2_s | 3 | +0.0000 | 0.0000 | 51.3333 | -51.3333 |
| agrifusion | 6h | relative_humidity_pct | 3 | -32.4951 | 32.4951 | 6.4000 | +26.0951 |
| agrifusion | 6h | temperature_c | 3 | -0.1059 | 0.2789 | 3.8000 | -3.5211 |
| agrifusion | 24h | co2_ppm | 3 | -279.8754 | 279.8754 | 75.6667 | +204.2088 |
| agrifusion | 24h | par_umol_m2_s | 3 | -43.6350 | 43.6350 | 49.6667 | -6.0317 |
| agrifusion | 24h | relative_humidity_pct | 3 | -35.3666 | 35.3666 | 8.0667 | +27.3000 |
| agrifusion | 24h | temperature_c | 3 | -0.0360 | 0.1074 | 0.9000 | -0.7926 |

## 执行器输出误差（独立于环境状态误差）

这里的基线是起点实际输出保持，不是另一个控制器。单位沿用各执行器数据字段（通常为百分比）。

| 团队 | 时距 | 执行器 | n | 候选偏差 | 候选 MAE | 起点输出保持 MAE | 候选−基线 |
|---|---|---|---:|---:|---:|---:|---:|
| agrifusion | 5m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 5m | energy_screen_position_pct | 3 | +0.1667 | 0.1667 | 0.0000 | +0.1667 |
| agrifusion | 5m | led_activation_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 5m | roof_leeward_opening_pct | 3 | +1.6000 | 3.9333 | 1.8000 | +2.1333 |
| agrifusion | 5m | roof_windward_opening_pct | 3 | -0.8667 | 4.8667 | 2.8333 | +2.0333 |
| agrifusion | 30m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 30m | energy_screen_position_pct | 3 | +0.1667 | 0.1667 | 0.0000 | +0.1667 |
| agrifusion | 30m | led_activation_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 30m | roof_leeward_opening_pct | 3 | -0.2000 | 0.2000 | 2.0667 | -1.8667 |
| agrifusion | 30m | roof_windward_opening_pct | 3 | -0.0333 | 0.0333 | 0.0000 | +0.0333 |
| agrifusion | 60m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 60m | energy_screen_position_pct | 3 | +0.1667 | 0.1667 | 0.0000 | +0.1667 |
| agrifusion | 60m | led_activation_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 60m | roof_leeward_opening_pct | 3 | -0.2000 | 0.2000 | 2.0667 | -1.8667 |
| agrifusion | 60m | roof_windward_opening_pct | 3 | -0.0333 | 0.0333 | 0.0000 | +0.0333 |
| agrifusion | 6h | blackout_screen_position_pct | 3 | +0.1000 | 0.1000 | 94.7000 | -94.6000 |
| agrifusion | 6h | energy_screen_position_pct | 3 | +0.1667 | 0.1667 | 0.0000 | +0.1667 |
| agrifusion | 6h | led_activation_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 6h | roof_leeward_opening_pct | 3 | -41.2333 | 41.2333 | 38.9667 | +2.2667 |
| agrifusion | 6h | roof_windward_opening_pct | 3 | -0.0333 | 0.0333 | 0.0000 | +0.0333 |
| agrifusion | 24h | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 24h | energy_screen_position_pct | 3 | -35.9333 | 35.9333 | 29.9000 | +6.0333 |
| agrifusion | 24h | led_activation_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 24h | roof_leeward_opening_pct | 3 | -4.6333 | 4.6333 | 2.3667 | +2.2667 |
| agrifusion | 24h | roof_windward_opening_pct | 3 | -3.2667 | 3.2667 | 3.2333 | +0.0333 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 1 | 145.9795 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 1 | 18.3344 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 1 | 4.6907 |
| 5m | candidate_action_change | changed | temperature_c | 1 | 1.4069 |
| 5m | candidate_action_change | unchanged | co2_ppm | 2 | 102.9141 |
| 5m | candidate_action_change | unchanged | par_umol_m2_s | 2 | 66.4511 |
| 5m | candidate_action_change | unchanged | relative_humidity_pct | 2 | 2.3549 |
| 5m | candidate_action_change | unchanged | temperature_c | 2 | 1.2903 |
| 5m | observed_action_change | changed | co2_ppm | 2 | 111.5214 |
| 5m | observed_action_change | changed | par_umol_m2_s | 2 | 40.4140 |
| 5m | observed_action_change | changed | relative_humidity_pct | 2 | 3.1697 |
| 5m | observed_action_change | changed | temperature_c | 2 | 1.5308 |
| 5m | observed_action_change | unchanged | co2_ppm | 1 | 128.7649 |
| 5m | observed_action_change | unchanged | par_umol_m2_s | 1 | 70.4085 |
| 5m | observed_action_change | unchanged | relative_humidity_pct | 1 | 3.0611 |
| 5m | observed_action_change | unchanged | temperature_c | 1 | 0.9259 |
| 5m | solar_regime | sunlit | co2_ppm | 3 | 117.2692 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 3 | 50.4122 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 3 | 3.1335 |
| 5m | solar_regime | sunlit | temperature_c | 3 | 1.3292 |
| 30m | candidate_action_change | changed | co2_ppm | 1 | 285.6830 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 1 | 28.0139 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 1 | 18.7094 |
| 30m | candidate_action_change | changed | temperature_c | 1 | 1.8120 |
| 30m | candidate_action_change | unchanged | co2_ppm | 2 | 280.5443 |
| 30m | candidate_action_change | unchanged | par_umol_m2_s | 2 | 45.6620 |
| 30m | candidate_action_change | unchanged | relative_humidity_pct | 2 | 21.3162 |
| 30m | candidate_action_change | unchanged | temperature_c | 2 | 1.4618 |
| 30m | observed_action_change | changed | co2_ppm | 2 | 284.2570 |
| 30m | observed_action_change | changed | par_umol_m2_s | 2 | 42.4841 |
| 30m | observed_action_change | changed | relative_humidity_pct | 2 | 20.3632 |
| 30m | observed_action_change | changed | temperature_c | 2 | 1.6895 |
| 30m | observed_action_change | unchanged | co2_ppm | 1 | 278.2576 |
| 30m | observed_action_change | unchanged | par_umol_m2_s | 1 | 34.3698 |
| 30m | observed_action_change | unchanged | relative_humidity_pct | 1 | 20.6154 |
| 30m | observed_action_change | unchanged | temperature_c | 1 | 1.3566 |
| 30m | solar_regime | sunlit | co2_ppm | 3 | 282.2572 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 3 | 39.7793 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 3 | 20.4473 |
| 30m | solar_regime | sunlit | temperature_c | 3 | 1.5785 |
| 60m | candidate_action_change | changed | co2_ppm | 1 | 262.4070 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 1 | 16.7763 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 1 | 22.4189 |
| 60m | candidate_action_change | changed | temperature_c | 1 | 1.5768 |
| 60m | candidate_action_change | unchanged | co2_ppm | 2 | 294.3594 |
| 60m | candidate_action_change | unchanged | par_umol_m2_s | 2 | 23.2180 |
| 60m | candidate_action_change | unchanged | relative_humidity_pct | 2 | 25.5678 |
| 60m | candidate_action_change | unchanged | temperature_c | 2 | 1.6015 |
| 60m | observed_action_change | changed | co2_ppm | 2 | 266.4557 |
| 60m | observed_action_change | changed | par_umol_m2_s | 2 | 23.0240 |
| 60m | observed_action_change | changed | relative_humidity_pct | 2 | 25.2572 |
| 60m | observed_action_change | changed | temperature_c | 2 | 1.4469 |
| 60m | observed_action_change | unchanged | co2_ppm | 1 | 318.2144 |
| 60m | observed_action_change | unchanged | par_umol_m2_s | 1 | 17.1645 |
| 60m | observed_action_change | unchanged | relative_humidity_pct | 1 | 23.0401 |
| 60m | observed_action_change | unchanged | temperature_c | 1 | 1.8860 |
| 60m | solar_regime | sunlit | co2_ppm | 3 | 283.7086 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 3 | 21.0708 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 3 | 24.5182 |
| 60m | solar_regime | sunlit | temperature_c | 3 | 1.5933 |
| 6h | candidate_action_change | changed | co2_ppm | 3 | 95.6751 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 3 | 0.0000 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 3 | 32.4951 |
| 6h | candidate_action_change | changed | temperature_c | 3 | 0.2789 |
| 6h | observed_action_change | changed | co2_ppm | 3 | 95.6751 |
| 6h | observed_action_change | changed | par_umol_m2_s | 3 | 0.0000 |
| 6h | observed_action_change | changed | relative_humidity_pct | 3 | 32.4951 |
| 6h | observed_action_change | changed | temperature_c | 3 | 0.2789 |
| 6h | solar_regime | low_or_dark | co2_ppm | 3 | 95.6751 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 3 | 0.0000 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 3 | 32.4951 |
| 6h | solar_regime | low_or_dark | temperature_c | 3 | 0.2789 |
| 24h | candidate_action_change | changed | co2_ppm | 3 | 279.8754 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 3 | 43.6350 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 3 | 35.3666 |
| 24h | candidate_action_change | changed | temperature_c | 3 | 0.1074 |
| 24h | observed_action_change | changed | co2_ppm | 3 | 279.8754 |
| 24h | observed_action_change | changed | par_umol_m2_s | 3 | 43.6350 |
| 24h | observed_action_change | changed | relative_humidity_pct | 3 | 35.3666 |
| 24h | observed_action_change | changed | temperature_c | 3 | 0.1074 |
| 24h | solar_regime | sunlit | co2_ppm | 3 | 279.8754 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 3 | 43.6350 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 3 | 35.3666 |
| 24h | solar_regime | sunlit | temperature_c | 3 | 0.1074 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes cover 1 of 6 teams: agrifusion. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r20.json`
