# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T16:15:54.445453+00:00`
- 已完成起点：`2/24`
- 已覆盖团队：`agrifusion`（共 1/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`851016a9e5fa1273dabe2840cf3673553aa9c798899710a56be0eb6b63c862e5`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 2 | -137.3722 | 137.3722 | 22.5000 | +114.8722 |
| 5m | par_umol_m2_s | 2 | -44.3715 | 44.3715 | 12.5000 | +31.8715 |
| 5m | relative_humidity_pct | 2 | -3.8759 | 3.8759 | 0.1500 | +3.7259 |
| 5m | temperature_c | 2 | -1.1664 | 1.1664 | 0.1000 | +1.0664 |
| 30m | co2_ppm | 2 | -281.9703 | 281.9703 | 9.0000 | +272.9703 |
| 30m | par_umol_m2_s | 2 | -31.1919 | 31.1919 | 11.0000 | +20.1919 |
| 30m | relative_humidity_pct | 2 | -19.6624 | 19.6624 | 1.3500 | +18.3124 |
| 30m | temperature_c | 2 | -1.5843 | 1.5843 | 0.2000 | +1.3843 |
| 60m | co2_ppm | 2 | -290.3107 | 290.3107 | 19.0000 | +271.3107 |
| 60m | par_umol_m2_s | 2 | -16.9704 | 16.9704 | 21.0000 | -4.0296 |
| 60m | relative_humidity_pct | 2 | -22.7295 | 22.7295 | 1.8000 | +20.9295 |
| 60m | temperature_c | 2 | -1.7314 | 1.7314 | 0.1500 | +1.5814 |
| 6h | co2_ppm | 2 | -82.3945 | 82.3945 | 266.5000 | -184.1055 |
| 6h | par_umol_m2_s | 2 | +0.0000 | 0.0000 | 39.5000 | -39.5000 |
| 6h | relative_humidity_pct | 2 | -30.9290 | 30.9290 | 6.3500 | +24.5790 |
| 6h | temperature_c | 2 | +0.1298 | 0.1298 | 2.8500 | -2.7202 |
| 24h | co2_ppm | 2 | -262.4400 | 262.4400 | 111.0000 | +151.4400 |
| 24h | par_umol_m2_s | 2 | -41.1060 | 41.1060 | 69.0000 | -27.8940 |
| 24h | relative_humidity_pct | 2 | -29.7208 | 29.7208 | 11.2500 | +18.4708 |
| 24h | temperature_c | 2 | +0.0406 | 0.0664 | 1.3000 | -1.2336 |

## 按已完成团队分别统计

每个 `n` 为该队已完成起点端点数；团队之间不合并。

| 团队 | 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---|---:|---:|---:|---:|---:|
| agrifusion | 5m | co2_ppm | 2 | -137.3722 | 137.3722 | 22.5000 | +114.8722 |
| agrifusion | 5m | par_umol_m2_s | 2 | -44.3715 | 44.3715 | 12.5000 | +31.8715 |
| agrifusion | 5m | relative_humidity_pct | 2 | -3.8759 | 3.8759 | 0.1500 | +3.7259 |
| agrifusion | 5m | temperature_c | 2 | -1.1664 | 1.1664 | 0.1000 | +1.0664 |
| agrifusion | 30m | co2_ppm | 2 | -281.9703 | 281.9703 | 9.0000 | +272.9703 |
| agrifusion | 30m | par_umol_m2_s | 2 | -31.1919 | 31.1919 | 11.0000 | +20.1919 |
| agrifusion | 30m | relative_humidity_pct | 2 | -19.6624 | 19.6624 | 1.3500 | +18.3124 |
| agrifusion | 30m | temperature_c | 2 | -1.5843 | 1.5843 | 0.2000 | +1.3843 |
| agrifusion | 60m | co2_ppm | 2 | -290.3107 | 290.3107 | 19.0000 | +271.3107 |
| agrifusion | 60m | par_umol_m2_s | 2 | -16.9704 | 16.9704 | 21.0000 | -4.0296 |
| agrifusion | 60m | relative_humidity_pct | 2 | -22.7295 | 22.7295 | 1.8000 | +20.9295 |
| agrifusion | 60m | temperature_c | 2 | -1.7314 | 1.7314 | 0.1500 | +1.5814 |
| agrifusion | 6h | co2_ppm | 2 | -82.3945 | 82.3945 | 266.5000 | -184.1055 |
| agrifusion | 6h | par_umol_m2_s | 2 | +0.0000 | 0.0000 | 39.5000 | -39.5000 |
| agrifusion | 6h | relative_humidity_pct | 2 | -30.9290 | 30.9290 | 6.3500 | +24.5790 |
| agrifusion | 6h | temperature_c | 2 | +0.1298 | 0.1298 | 2.8500 | -2.7202 |
| agrifusion | 24h | co2_ppm | 2 | -262.4400 | 262.4400 | 111.0000 | +151.4400 |
| agrifusion | 24h | par_umol_m2_s | 2 | -41.1060 | 41.1060 | 69.0000 | -27.8940 |
| agrifusion | 24h | relative_humidity_pct | 2 | -29.7208 | 29.7208 | 11.2500 | +18.4708 |
| agrifusion | 24h | temperature_c | 2 | +0.0406 | 0.0664 | 1.3000 | -1.2336 |

## 执行器输出误差（独立于环境状态误差）

这里的基线是起点实际输出保持，不是另一个控制器。单位沿用各执行器数据字段（通常为百分比）。

| 团队 | 时距 | 执行器 | n | 候选偏差 | 候选 MAE | 起点输出保持 MAE | 候选−基线 |
|---|---|---|---:|---:|---:|---:|---:|
| agrifusion | 5m | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 5m | energy_screen_position_pct | 2 | +0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 5m | led_activation_pct | 2 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 5m | roof_leeward_opening_pct | 2 | +4.0500 | 4.2500 | 1.1500 | +3.1000 |
| agrifusion | 5m | roof_windward_opening_pct | 2 | +2.9500 | 3.0500 | 0.0000 | +3.0500 |
| agrifusion | 30m | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 30m | energy_screen_position_pct | 2 | +0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 30m | led_activation_pct | 2 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 30m | roof_leeward_opening_pct | 2 | -0.2000 | 0.2000 | 3.1000 | -2.9000 |
| agrifusion | 30m | roof_windward_opening_pct | 2 | -0.0500 | 0.0500 | 0.0000 | +0.0500 |
| agrifusion | 60m | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 60m | energy_screen_position_pct | 2 | +0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 60m | led_activation_pct | 2 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 60m | roof_leeward_opening_pct | 2 | -0.2000 | 0.2000 | 3.1000 | -2.9000 |
| agrifusion | 60m | roof_windward_opening_pct | 2 | -0.0500 | 0.0500 | 0.0000 | +0.0500 |
| agrifusion | 6h | blackout_screen_position_pct | 2 | +0.1000 | 0.1000 | 94.7000 | -94.6000 |
| agrifusion | 6h | energy_screen_position_pct | 2 | +0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 6h | led_activation_pct | 2 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 6h | roof_leeward_opening_pct | 2 | -55.5500 | 55.5500 | 52.2500 | +3.3000 |
| agrifusion | 6h | roof_windward_opening_pct | 2 | -0.0500 | 0.0500 | 0.0000 | +0.0500 |
| agrifusion | 24h | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 24h | energy_screen_position_pct | 2 | -23.9500 | 23.9500 | 44.8500 | -20.9000 |
| agrifusion | 24h | led_activation_pct | 2 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 24h | roof_leeward_opening_pct | 2 | -6.8500 | 6.8500 | 3.5500 | +3.3000 |
| agrifusion | 24h | roof_windward_opening_pct | 2 | -4.9000 | 4.9000 | 4.8500 | +0.0500 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 1 | 145.9795 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 1 | 18.3344 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 1 | 4.6907 |
| 5m | candidate_action_change | changed | temperature_c | 1 | 1.4069 |
| 5m | candidate_action_change | unchanged | co2_ppm | 1 | 128.7649 |
| 5m | candidate_action_change | unchanged | par_umol_m2_s | 1 | 70.4085 |
| 5m | candidate_action_change | unchanged | relative_humidity_pct | 1 | 3.0611 |
| 5m | candidate_action_change | unchanged | temperature_c | 1 | 0.9259 |
| 5m | observed_action_change | changed | co2_ppm | 1 | 145.9795 |
| 5m | observed_action_change | changed | par_umol_m2_s | 1 | 18.3344 |
| 5m | observed_action_change | changed | relative_humidity_pct | 1 | 4.6907 |
| 5m | observed_action_change | changed | temperature_c | 1 | 1.4069 |
| 5m | observed_action_change | unchanged | co2_ppm | 1 | 128.7649 |
| 5m | observed_action_change | unchanged | par_umol_m2_s | 1 | 70.4085 |
| 5m | observed_action_change | unchanged | relative_humidity_pct | 1 | 3.0611 |
| 5m | observed_action_change | unchanged | temperature_c | 1 | 0.9259 |
| 5m | solar_regime | sunlit | co2_ppm | 2 | 137.3722 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 2 | 44.3715 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 2 | 3.8759 |
| 5m | solar_regime | sunlit | temperature_c | 2 | 1.1664 |
| 30m | candidate_action_change | changed | co2_ppm | 1 | 285.6830 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 1 | 28.0139 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 1 | 18.7094 |
| 30m | candidate_action_change | changed | temperature_c | 1 | 1.8120 |
| 30m | candidate_action_change | unchanged | co2_ppm | 1 | 278.2576 |
| 30m | candidate_action_change | unchanged | par_umol_m2_s | 1 | 34.3698 |
| 30m | candidate_action_change | unchanged | relative_humidity_pct | 1 | 20.6154 |
| 30m | candidate_action_change | unchanged | temperature_c | 1 | 1.3566 |
| 30m | observed_action_change | changed | co2_ppm | 1 | 285.6830 |
| 30m | observed_action_change | changed | par_umol_m2_s | 1 | 28.0139 |
| 30m | observed_action_change | changed | relative_humidity_pct | 1 | 18.7094 |
| 30m | observed_action_change | changed | temperature_c | 1 | 1.8120 |
| 30m | observed_action_change | unchanged | co2_ppm | 1 | 278.2576 |
| 30m | observed_action_change | unchanged | par_umol_m2_s | 1 | 34.3698 |
| 30m | observed_action_change | unchanged | relative_humidity_pct | 1 | 20.6154 |
| 30m | observed_action_change | unchanged | temperature_c | 1 | 1.3566 |
| 30m | solar_regime | sunlit | co2_ppm | 2 | 281.9703 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 2 | 31.1919 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 2 | 19.6624 |
| 30m | solar_regime | sunlit | temperature_c | 2 | 1.5843 |
| 60m | candidate_action_change | changed | co2_ppm | 1 | 262.4070 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 1 | 16.7763 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 1 | 22.4189 |
| 60m | candidate_action_change | changed | temperature_c | 1 | 1.5768 |
| 60m | candidate_action_change | unchanged | co2_ppm | 1 | 318.2144 |
| 60m | candidate_action_change | unchanged | par_umol_m2_s | 1 | 17.1645 |
| 60m | candidate_action_change | unchanged | relative_humidity_pct | 1 | 23.0401 |
| 60m | candidate_action_change | unchanged | temperature_c | 1 | 1.8860 |
| 60m | observed_action_change | changed | co2_ppm | 1 | 262.4070 |
| 60m | observed_action_change | changed | par_umol_m2_s | 1 | 16.7763 |
| 60m | observed_action_change | changed | relative_humidity_pct | 1 | 22.4189 |
| 60m | observed_action_change | changed | temperature_c | 1 | 1.5768 |
| 60m | observed_action_change | unchanged | co2_ppm | 1 | 318.2144 |
| 60m | observed_action_change | unchanged | par_umol_m2_s | 1 | 17.1645 |
| 60m | observed_action_change | unchanged | relative_humidity_pct | 1 | 23.0401 |
| 60m | observed_action_change | unchanged | temperature_c | 1 | 1.8860 |
| 60m | solar_regime | sunlit | co2_ppm | 2 | 290.3107 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 2 | 16.9704 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 2 | 22.7295 |
| 60m | solar_regime | sunlit | temperature_c | 2 | 1.7314 |
| 6h | candidate_action_change | changed | co2_ppm | 2 | 82.3945 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 2 | 0.0000 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 2 | 30.9290 |
| 6h | candidate_action_change | changed | temperature_c | 2 | 0.1298 |
| 6h | observed_action_change | changed | co2_ppm | 2 | 82.3945 |
| 6h | observed_action_change | changed | par_umol_m2_s | 2 | 0.0000 |
| 6h | observed_action_change | changed | relative_humidity_pct | 2 | 30.9290 |
| 6h | observed_action_change | changed | temperature_c | 2 | 0.1298 |
| 6h | solar_regime | low_or_dark | co2_ppm | 2 | 82.3945 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 2 | 0.0000 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 2 | 30.9290 |
| 6h | solar_regime | low_or_dark | temperature_c | 2 | 0.1298 |
| 24h | candidate_action_change | changed | co2_ppm | 2 | 262.4400 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 2 | 41.1060 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 2 | 29.7208 |
| 24h | candidate_action_change | changed | temperature_c | 2 | 0.0664 |
| 24h | observed_action_change | changed | co2_ppm | 2 | 262.4400 |
| 24h | observed_action_change | changed | par_umol_m2_s | 2 | 41.1060 |
| 24h | observed_action_change | changed | relative_humidity_pct | 2 | 29.7208 |
| 24h | observed_action_change | changed | temperature_c | 2 | 0.0664 |
| 24h | solar_regime | sunlit | co2_ppm | 2 | 262.4400 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 2 | 41.1060 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 2 | 29.7208 |
| 24h | solar_regime | sunlit | temperature_c | 2 | 0.0664 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes cover 1 of 6 teams: agrifusion. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r19.json`
