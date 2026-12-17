# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T02:29:50.697583+00:00`
- 已完成起点：`7/24`
- 已覆盖团队：`agrifusion, ideas`（共 2/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3`
- 运行指纹：`2c4c7c7608c90be40fe2c7b98b2f6e2c8adfe642406369fb73fd2a6a4de7a135`
- 检查点 SHA-256：`262dc90ec330679ab5aca20f40fdc69b6c738ed94e8f65c516242a47b5eb679b`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 7 | -144.9335 | 144.9335 | 23.8571 | +121.0764 |
| 5m | par_umol_m2_s | 7 | -66.6679 | 66.6679 | 8.4286 | +58.2394 |
| 5m | relative_humidity_pct | 7 | -2.4921 | 3.8017 | 1.3000 | +2.5017 |
| 5m | temperature_c | 7 | -1.9052 | 1.9052 | 0.1571 | +1.7481 |
| 30m | co2_ppm | 7 | -271.8351 | 271.8351 | 21.7143 | +250.1208 |
| 30m | par_umol_m2_s | 7 | -35.7989 | 35.7989 | 9.5714 | +26.2275 |
| 30m | relative_humidity_pct | 7 | -16.4019 | 16.8292 | 0.9857 | +15.8435 |
| 30m | temperature_c | 7 | -1.9556 | 1.9556 | 0.2429 | +1.7127 |
| 60m | co2_ppm | 7 | -263.7802 | 263.7802 | 30.4286 | +233.3516 |
| 60m | par_umol_m2_s | 7 | -19.7829 | 19.7829 | 48.5714 | -28.7885 |
| 60m | relative_humidity_pct | 7 | -23.2227 | 23.2227 | 1.3429 | +21.8799 |
| 60m | temperature_c | 7 | -0.8479 | 1.2490 | 0.3857 | +0.8633 |
| 6h | co2_ppm | 7 | -34.7613 | 89.8144 | 221.1429 | -131.3285 |
| 6h | par_umol_m2_s | 7 | +0.0000 | 0.0000 | 66.4286 | -66.4286 |
| 6h | relative_humidity_pct | 7 | -30.2190 | 30.2190 | 9.4571 | +20.7619 |
| 6h | temperature_c | 7 | +0.0558 | 0.2856 | 3.8429 | -3.5572 |
| 24h | co2_ppm | 7 | -292.6326 | 292.6326 | 50.1429 | +242.4898 |
| 24h | par_umol_m2_s | 7 | -40.6386 | 40.6386 | 30.8571 | +9.7815 |
| 24h | relative_humidity_pct | 7 | -26.8668 | 26.8668 | 7.0429 | +19.8239 |
| 24h | temperature_c | 7 | -1.2140 | 1.2140 | 1.2857 | -0.0717 |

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
| ideas | 5m | co2_ppm | 3 | -215.7376 | 215.7376 | 38.0000 | +177.7376 |
| ideas | 5m | par_umol_m2_s | 3 | -97.3508 | 97.3508 | 8.0000 | +89.3508 |
| ideas | 5m | relative_humidity_pct | 3 | -4.2537 | 5.2641 | 1.4000 | +3.8641 |
| ideas | 5m | temperature_c | 3 | -2.9363 | 2.9363 | 0.1333 | +2.8030 |
| ideas | 30m | co2_ppm | 3 | -324.7163 | 324.7163 | 16.6667 | +308.0497 |
| ideas | 30m | par_umol_m2_s | 3 | -37.3061 | 37.3061 | 10.6667 | +26.6394 |
| ideas | 30m | relative_humidity_pct | 3 | -18.3224 | 18.3224 | 0.9333 | +17.3891 |
| ideas | 30m | temperature_c | 3 | -2.3965 | 2.3965 | 0.3000 | +2.0965 |
| ideas | 60m | co2_ppm | 3 | -287.3510 | 287.3510 | 48.6667 | +238.6843 |
| ideas | 60m | par_umol_m2_s | 3 | -23.9414 | 23.9414 | 80.0000 | -56.0586 |
| ideas | 60m | relative_humidity_pct | 3 | -28.0533 | 28.0533 | 1.4000 | +26.6533 |
| ideas | 60m | temperature_c | 3 | +0.2447 | 0.6914 | 0.4667 | +0.2247 |
| ideas | 6h | co2_ppm | 3 | +36.1196 | 92.3376 | 201.3333 | -108.9957 |
| ideas | 6h | par_umol_m2_s | 3 | +0.0000 | 0.0000 | 96.6667 | -96.6667 |
| ideas | 6h | relative_humidity_pct | 3 | -27.7049 | 27.7049 | 11.5667 | +16.1383 |
| ideas | 6h | temperature_c | 3 | +0.3118 | 0.3118 | 4.0333 | -3.7215 |
| ideas | 24h | co2_ppm | 3 | -304.5635 | 304.5635 | 40.6667 | +263.8968 |
| ideas | 24h | par_umol_m2_s | 3 | -42.0343 | 42.0343 | 17.6667 | +24.3676 |
| ideas | 24h | relative_humidity_pct | 3 | -26.3660 | 26.3660 | 6.4333 | +19.9327 |
| ideas | 24h | temperature_c | 3 | -1.4606 | 1.4606 | 1.9667 | -0.5060 |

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
| ideas | 5m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 5m | energy_screen_position_pct | 3 | -6.0000 | 6.0000 | 0.0000 | +6.0000 |
| ideas | 5m | led_activation_pct | 3 | -26.6667 | 26.6667 | 0.0000 | +26.6667 |
| ideas | 5m | roof_leeward_opening_pct | 3 | -2.0000 | 6.0000 | 0.0000 | +6.0000 |
| ideas | 5m | roof_windward_opening_pct | 3 | +1.5667 | 2.4333 | 0.0000 | +2.4333 |
| ideas | 30m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 30m | energy_screen_position_pct | 3 | -24.0000 | 24.0000 | 0.0000 | +24.0000 |
| ideas | 30m | led_activation_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| ideas | 30m | roof_leeward_opening_pct | 3 | -24.4000 | 24.4000 | 0.4000 | +24.0000 |
| ideas | 30m | roof_windward_opening_pct | 3 | -0.3667 | 0.3667 | 0.1000 | +0.2667 |
| ideas | 60m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 60m | energy_screen_position_pct | 3 | -48.0000 | 48.0000 | 0.0000 | +48.0000 |
| ideas | 60m | led_activation_pct | 3 | +0.0000 | 0.0000 | 53.3333 | -53.3333 |
| ideas | 60m | roof_leeward_opening_pct | 3 | -45.7333 | 45.7333 | 5.0667 | +40.6667 |
| ideas | 60m | roof_windward_opening_pct | 3 | -0.4000 | 0.4000 | 0.1333 | +0.2667 |
| ideas | 6h | blackout_screen_position_pct | 3 | -93.9000 | 93.9000 | 99.7000 | -5.8000 |
| ideas | 6h | energy_screen_position_pct | 3 | -94.8000 | 94.8000 | 0.0000 | +94.8000 |
| ideas | 6h | led_activation_pct | 3 | +0.0000 | 0.0000 | 26.6667 | -26.6667 |
| ideas | 6h | roof_leeward_opening_pct | 3 | -74.7333 | 74.7333 | 54.5333 | +20.2000 |
| ideas | 6h | roof_windward_opening_pct | 3 | +0.0000 | 0.0000 | 0.4667 | -0.4667 |
| ideas | 24h | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 24h | energy_screen_position_pct | 3 | -94.8000 | 94.8000 | 0.0000 | +94.8000 |
| ideas | 24h | led_activation_pct | 3 | +0.0000 | 0.0000 | 26.6667 | -26.6667 |
| ideas | 24h | roof_leeward_opening_pct | 3 | -46.5759 | 46.5759 | 27.4667 | +19.1092 |
| ideas | 24h | roof_windward_opening_pct | 3 | -14.0425 | 14.0425 | 16.6000 | -2.5575 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes currently cover 2 of 6 teams: agrifusion, ideas. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- 本报告未建立日夜、动作分层、未触碰最终测试集、隔间留出或同化运行结论。

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261001_r7.json`
