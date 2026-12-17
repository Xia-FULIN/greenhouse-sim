# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T02:25:00.967657+00:00`
- 已完成起点：`6/24`
- 已覆盖团队：`agrifusion, ideas`（共 2/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2`
- 运行指纹：`2c4c7c7608c90be40fe2c7b98b2f6e2c8adfe642406369fb73fd2a6a4de7a135`
- 检查点 SHA-256：`44812b5f0c58a0b1e04b9945b4329a1243dc2307546a111087163e3ef0f8a2b1`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 6 | -159.4874 | 159.4874 | 17.6667 | +141.8207 |
| 5m | par_umol_m2_s | 6 | -67.7139 | 67.7139 | 9.5000 | +58.2139 |
| 5m | relative_humidity_pct | 6 | -3.1600 | 4.1827 | 0.9667 | +3.2161 |
| 5m | temperature_c | 6 | -1.9150 | 1.9150 | 0.1667 | +1.7484 |
| 30m | co2_ppm | 6 | -276.4399 | 276.4399 | 18.6667 | +257.7733 |
| 30m | par_umol_m2_s | 6 | -33.6503 | 33.6503 | 9.5000 | +24.1503 |
| 30m | relative_humidity_pct | 6 | -16.4686 | 16.9672 | 1.1167 | +15.8505 |
| 30m | temperature_c | 6 | -1.9777 | 1.9777 | 0.2000 | +1.7777 |
| 60m | co2_ppm | 6 | -266.6309 | 266.6309 | 25.3333 | +241.2975 |
| 60m | par_umol_m2_s | 6 | -18.3122 | 18.3122 | 37.5000 | -19.1878 |
| 60m | relative_humidity_pct | 6 | -22.6482 | 22.6482 | 1.5167 | +21.1315 |
| 60m | temperature_c | 6 | -1.1613 | 1.2851 | 0.3000 | +0.9851 |
| 6h | co2_ppm | 6 | -68.9102 | 76.4280 | 208.5000 | -132.0720 |
| 6h | par_umol_m2_s | 6 | +0.0000 | 0.0000 | 66.6667 | -66.6667 |
| 6h | relative_humidity_pct | 6 | -30.1085 | 30.1085 | 9.0667 | +21.0418 |
| 6h | temperature_c | 6 | -0.0696 | 0.1985 | 3.5000 | -3.3015 |
| 24h | co2_ppm | 6 | -287.3403 | 287.3403 | 48.3333 | +239.0070 |
| 24h | par_umol_m2_s | 6 | -42.8941 | 42.8941 | 34.6667 | +8.2274 |
| 24h | relative_humidity_pct | 6 | -24.4088 | 24.4088 | 8.1000 | +16.3088 |
| 24h | temperature_c | 6 | -1.3023 | 1.3023 | 1.4667 | -0.1644 |

## 按已完成团队分别统计

每个 `n` 为该队已完成起点端点数；团队之间不合并。

| 团队 | 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---|---:|---:|---:|---:|---:|
| agrifusion | 5m | co2_ppm | 4 | -91.8305 | 91.8305 | 13.2500 | +78.5805 |
| agrifusion | 5m | par_umol_m2_s | 4 | -43.6558 | 43.6558 | 8.7500 | +34.9058 |
| agrifusion | 5m | relative_humidity_pct | 4 | -1.1709 | 2.7050 | 1.2250 | +1.4800 |
| agrifusion | 5m | temperature_c | 4 | -1.1318 | 1.1318 | 0.1750 | +0.9568 |
| agrifusion | 30m | co2_ppm | 4 | -232.1741 | 232.1741 | 25.5000 | +206.6741 |
| agrifusion | 30m | par_umol_m2_s | 4 | -34.6685 | 34.6685 | 8.7500 | +25.9185 |
| agrifusion | 30m | relative_humidity_pct | 4 | -14.9615 | 15.7094 | 1.0250 | +14.6844 |
| agrifusion | 30m | temperature_c | 4 | -1.6249 | 1.6249 | 0.2000 | +1.4249 |
| agrifusion | 60m | co2_ppm | 4 | -246.1021 | 246.1021 | 16.7500 | +229.3521 |
| agrifusion | 60m | par_umol_m2_s | 4 | -16.6640 | 16.6640 | 25.0000 | -8.3360 |
| agrifusion | 60m | relative_humidity_pct | 4 | -19.5998 | 19.5998 | 1.3000 | +18.2998 |
| agrifusion | 60m | temperature_c | 4 | -1.6673 | 1.6673 | 0.3250 | +1.3423 |
| agrifusion | 6h | co2_ppm | 4 | -87.9219 | 87.9219 | 236.0000 | -148.0781 |
| agrifusion | 6h | par_umol_m2_s | 4 | +0.0000 | 0.0000 | 43.7500 | -43.7500 |
| agrifusion | 6h | relative_humidity_pct | 4 | -32.1046 | 32.1046 | 7.8750 | +24.2296 |
| agrifusion | 6h | temperature_c | 4 | -0.1362 | 0.2660 | 3.7000 | -3.4340 |
| agrifusion | 24h | co2_ppm | 4 | -283.6845 | 283.6845 | 57.2500 | +226.4345 |
| agrifusion | 24h | par_umol_m2_s | 4 | -39.5918 | 39.5918 | 40.7500 | -1.1582 |
| agrifusion | 24h | relative_humidity_pct | 4 | -27.2424 | 27.2424 | 7.5000 | +19.7424 |
| agrifusion | 24h | temperature_c | 4 | -1.0290 | 1.0290 | 0.7750 | +0.2540 |
| ideas | 5m | co2_ppm | 2 | -294.8013 | 294.8013 | 26.5000 | +268.3013 |
| ideas | 5m | par_umol_m2_s | 2 | -115.8303 | 115.8303 | 11.0000 | +104.8303 |
| ideas | 5m | relative_humidity_pct | 2 | -7.1383 | 7.1383 | 0.4500 | +6.6883 |
| ideas | 5m | temperature_c | 2 | -3.4814 | 3.4814 | 0.1500 | +3.3314 |
| ideas | 30m | co2_ppm | 2 | -364.9715 | 364.9715 | 5.0000 | +359.9715 |
| ideas | 30m | par_umol_m2_s | 2 | -31.6138 | 31.6138 | 11.0000 | +20.6138 |
| ideas | 30m | relative_humidity_pct | 2 | -19.4827 | 19.4827 | 1.3000 | +18.1827 |
| ideas | 30m | temperature_c | 2 | -2.6833 | 2.6833 | 0.2000 | +2.4833 |
| ideas | 60m | co2_ppm | 2 | -307.6884 | 307.6884 | 42.5000 | +265.1884 |
| ideas | 60m | par_umol_m2_s | 2 | -21.6085 | 21.6085 | 62.5000 | -40.8915 |
| ideas | 60m | relative_humidity_pct | 2 | -28.7448 | 28.7448 | 1.9500 | +26.7948 |
| ideas | 60m | temperature_c | 2 | -0.1494 | 0.5207 | 0.2500 | +0.2707 |
| ideas | 6h | co2_ppm | 2 | -30.8868 | 53.4403 | 153.5000 | -100.0597 |
| ideas | 6h | par_umol_m2_s | 2 | +0.0000 | 0.0000 | 112.5000 | -112.5000 |
| ideas | 6h | relative_humidity_pct | 2 | -26.1163 | 26.1163 | 11.4500 | +14.6663 |
| ideas | 6h | temperature_c | 2 | +0.0635 | 0.0635 | 3.1000 | -3.0365 |
| ideas | 24h | co2_ppm | 2 | -294.6520 | 294.6520 | 30.5000 | +264.1520 |
| ideas | 24h | par_umol_m2_s | 2 | -49.4986 | 49.4986 | 22.5000 | +26.9986 |
| ideas | 24h | relative_humidity_pct | 2 | -18.7415 | 18.7415 | 9.3000 | +9.4415 |
| ideas | 24h | temperature_c | 2 | -1.8488 | 1.8488 | 2.8500 | -1.0012 |

## 执行器输出误差（独立于环境状态误差）

这里的基线是起点实际输出保持，不是另一个控制器。单位沿用各执行器数据字段（通常为百分比）。

| 团队 | 时距 | 执行器 | n | 候选偏差 | 候选 MAE | 起点输出保持 MAE | 候选−基线 |
|---|---|---|---:|---:|---:|---:|---:|
| agrifusion | 5m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 5m | energy_screen_position_pct | 4 | +0.1750 | 0.1750 | 0.0000 | +0.1750 |
| agrifusion | 5m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 5m | roof_leeward_opening_pct | 4 | +1.5000 | 1.7000 | 0.0000 | +1.7000 |
| agrifusion | 5m | roof_windward_opening_pct | 4 | +1.4750 | 1.5250 | 0.0000 | +1.5250 |
| agrifusion | 30m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 30m | energy_screen_position_pct | 4 | +0.1750 | 0.1750 | 0.0000 | +0.1750 |
| agrifusion | 30m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 30m | roof_leeward_opening_pct | 4 | -0.0500 | 0.2500 | 1.5500 | -1.3000 |
| agrifusion | 30m | roof_windward_opening_pct | 4 | -0.0250 | 0.0250 | 0.0000 | +0.0250 |
| agrifusion | 60m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 60m | energy_screen_position_pct | 4 | +0.1750 | 0.1750 | 0.0000 | +0.1750 |
| agrifusion | 60m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 60m | roof_leeward_opening_pct | 4 | -0.0500 | 0.2500 | 1.5500 | -1.3000 |
| agrifusion | 60m | roof_windward_opening_pct | 4 | -0.0250 | 0.0250 | 0.0000 | +0.0250 |
| agrifusion | 6h | blackout_screen_position_pct | 4 | +0.1000 | 0.1000 | 94.7000 | -94.6000 |
| agrifusion | 6h | energy_screen_position_pct | 4 | +0.1750 | 0.1750 | 0.0000 | +0.1750 |
| agrifusion | 6h | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 6h | roof_leeward_opening_pct | 4 | -40.2500 | 40.2500 | 38.6500 | +1.6000 |
| agrifusion | 6h | roof_windward_opening_pct | 4 | -0.0250 | 0.0250 | 0.0000 | +0.0250 |
| agrifusion | 24h | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 24h | energy_screen_position_pct | 4 | -26.9000 | 27.0000 | 22.4250 | +4.5750 |
| agrifusion | 24h | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 24h | roof_leeward_opening_pct | 4 | -3.3394 | 3.3394 | 3.5750 | -0.2356 |
| agrifusion | 24h | roof_windward_opening_pct | 4 | -1.3644 | 2.6856 | 4.4250 | -1.7394 |
| ideas | 5m | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 5m | energy_screen_position_pct | 2 | -6.0000 | 6.0000 | 0.0000 | +6.0000 |
| ideas | 5m | led_activation_pct | 2 | -40.0000 | 40.0000 | 0.0000 | +40.0000 |
| ideas | 5m | roof_leeward_opening_pct | 2 | -6.0000 | 6.0000 | 0.0000 | +6.0000 |
| ideas | 5m | roof_windward_opening_pct | 2 | -0.6500 | 0.6500 | 0.0000 | +0.6500 |
| ideas | 30m | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 30m | energy_screen_position_pct | 2 | -24.0000 | 24.0000 | 0.0000 | +24.0000 |
| ideas | 30m | led_activation_pct | 2 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| ideas | 30m | roof_leeward_opening_pct | 2 | -36.6000 | 36.6000 | 0.6000 | +36.0000 |
| ideas | 30m | roof_windward_opening_pct | 2 | -0.5000 | 0.5000 | 0.1500 | +0.3500 |
| ideas | 60m | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 60m | energy_screen_position_pct | 2 | -48.0000 | 48.0000 | 0.0000 | +48.0000 |
| ideas | 60m | led_activation_pct | 2 | +0.0000 | 0.0000 | 40.0000 | -40.0000 |
| ideas | 60m | roof_leeward_opening_pct | 2 | -66.8000 | 66.8000 | 5.8000 | +61.0000 |
| ideas | 60m | roof_windward_opening_pct | 2 | -0.5500 | 0.5500 | 0.2000 | +0.3500 |
| ideas | 6h | blackout_screen_position_pct | 2 | -93.9000 | 93.9000 | 99.7000 | -5.8000 |
| ideas | 6h | energy_screen_position_pct | 2 | -94.8000 | 94.8000 | 0.0000 | +94.8000 |
| ideas | 6h | led_activation_pct | 2 | +0.0000 | 0.0000 | 40.0000 | -40.0000 |
| ideas | 6h | roof_leeward_opening_pct | 2 | -62.9500 | 62.9500 | 32.6500 | +30.3000 |
| ideas | 6h | roof_windward_opening_pct | 2 | +0.0000 | 0.0000 | 0.6500 | -0.6500 |
| ideas | 24h | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 24h | energy_screen_position_pct | 2 | -94.8000 | 94.8000 | 0.0000 | +94.8000 |
| ideas | 24h | led_activation_pct | 2 | +0.0000 | 0.0000 | 40.0000 | -40.0000 |
| ideas | 24h | roof_leeward_opening_pct | 2 | -60.0138 | 60.0138 | 31.3500 | +28.6638 |
| ideas | 24h | roof_windward_opening_pct | 2 | -15.8138 | 15.8138 | 19.7000 | -3.8862 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes currently cover 2 of 6 teams: agrifusion, ideas. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- 本报告未建立日夜、动作分层、未触碰最终测试集、隔间留出或同化运行结论。

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261001_r6.json`
