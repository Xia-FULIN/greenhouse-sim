# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T17:01:50.104426+00:00`
- 已完成起点：`5/24`
- 已覆盖团队：`agrifusion, ideas`（共 2/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`63460852b0df06129c855fdaa0b7d39d1b448bbb4d3d94812a98e0e42f347c39`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 5 | -130.7747 | 130.7747 | 14.8000 | +115.9747 |
| 5m | par_umol_m2_s | 5 | -68.3863 | 68.3863 | 8.0000 | +60.3863 |
| 5m | relative_humidity_pct | 5 | -2.5019 | 3.7292 | 0.9800 | +2.7492 |
| 5m | temperature_c | 5 | -1.6653 | 1.6653 | 0.1600 | +1.5053 |
| 30m | co2_ppm | 5 | -263.2245 | 263.2245 | 21.0000 | +242.2245 |
| 30m | par_umol_m2_s | 5 | -34.2381 | 34.2381 | 8.0000 | +26.2381 |
| 30m | relative_humidity_pct | 5 | -16.6540 | 17.2523 | 1.1200 | +16.1323 |
| 30m | temperature_c | 5 | -1.7908 | 1.7908 | 0.1800 | +1.6108 |
| 60m | co2_ppm | 5 | -258.1809 | 258.1809 | 30.2000 | +227.9809 |
| 60m | par_umol_m2_s | 5 | -17.5486 | 17.5486 | 21.4000 | -3.8514 |
| 60m | relative_humidity_pct | 5 | -21.7890 | 21.7890 | 1.5200 | +20.2690 |
| 60m | temperature_c | 5 | -1.4571 | 1.4571 | 0.3000 | +1.1571 |
| 6h | co2_ppm | 5 | -65.6216 | 75.0534 | 214.6000 | -139.5466 |
| 6h | par_umol_m2_s | 5 | +0.0000 | 0.0000 | 69.8000 | -69.8000 |
| 6h | relative_humidity_pct | 5 | -30.6207 | 30.6207 | 8.4400 | +22.1807 |
| 6h | temperature_c | 5 | -0.0774 | 0.2443 | 3.6600 | -3.4157 |
| 24h | co2_ppm | 5 | -295.5885 | 295.5885 | 54.0000 | +241.5885 |
| 24h | par_umol_m2_s | 5 | -47.6380 | 47.6380 | 36.8000 | +10.8380 |
| 24h | relative_humidity_pct | 5 | -36.1303 | 36.1303 | 8.4800 | +27.6503 |
| 24h | temperature_c | 5 | -0.6466 | 0.6894 | 1.5600 | -0.8706 |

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
| agrifusion | 24h | co2_ppm | 4 | -283.5376 | 283.5376 | 57.2500 | +226.2876 |
| agrifusion | 24h | par_umol_m2_s | 4 | -39.6127 | 39.6127 | 40.7500 | -1.1373 |
| agrifusion | 24h | relative_humidity_pct | 4 | -36.6372 | 36.6372 | 7.5000 | +29.1372 |
| agrifusion | 24h | temperature_c | 4 | -0.1630 | 0.2165 | 0.7750 | -0.5585 |
| ideas | 5m | co2_ppm | 1 | -286.5517 | 286.5517 | 21.0000 | +265.5517 |
| ideas | 5m | par_umol_m2_s | 1 | -167.3083 | 167.3083 | 5.0000 | +162.3083 |
| ideas | 5m | relative_humidity_pct | 1 | -7.8258 | 7.8258 | 0.0000 | +7.8258 |
| ideas | 5m | temperature_c | 1 | -3.7990 | 3.7990 | 0.1000 | +3.6990 |
| ideas | 30m | co2_ppm | 1 | -387.4262 | 387.4262 | 3.0000 | +384.4262 |
| ideas | 30m | par_umol_m2_s | 1 | -32.5166 | 32.5166 | 5.0000 | +27.5166 |
| ideas | 30m | relative_humidity_pct | 1 | -23.4241 | 23.4241 | 1.5000 | +21.9241 |
| ideas | 30m | temperature_c | 1 | -2.4547 | 2.4547 | 0.1000 | +2.3547 |
| ideas | 60m | co2_ppm | 1 | -306.4961 | 306.4961 | 84.0000 | +222.4961 |
| ideas | 60m | par_umol_m2_s | 1 | -21.0868 | 21.0868 | 7.0000 | +14.0868 |
| ideas | 60m | relative_humidity_pct | 1 | -30.5455 | 30.5455 | 2.4000 | +28.1455 |
| ideas | 60m | temperature_c | 1 | -0.6165 | 0.6165 | 0.2000 | +0.4165 |
| ideas | 6h | co2_ppm | 1 | +23.5795 | 23.5795 | 129.0000 | -105.4205 |
| ideas | 6h | par_umol_m2_s | 1 | +0.0000 | 0.0000 | 174.0000 | -174.0000 |
| ideas | 6h | relative_humidity_pct | 1 | -24.6851 | 24.6851 | 10.7000 | +13.9851 |
| ideas | 6h | temperature_c | 1 | +0.1576 | 0.1576 | 3.5000 | -3.3424 |
| ideas | 24h | co2_ppm | 1 | -343.7923 | 343.7923 | 41.0000 | +302.7923 |
| ideas | 24h | par_umol_m2_s | 1 | -79.7391 | 79.7391 | 21.0000 | +58.7391 |
| ideas | 24h | relative_humidity_pct | 1 | -34.1026 | 34.1026 | 12.4000 | +21.7026 |
| ideas | 24h | temperature_c | 1 | -2.5808 | 2.5808 | 4.7000 | -2.1192 |

## 执行器输出误差（独立于环境状态误差）

这里的基线是起点实际输出保持，不是另一个控制器。单位沿用各执行器数据字段（通常为百分比）。

| 团队 | 时距 | 执行器 | n | 候选偏差 | 候选 MAE | 起点输出保持 MAE | 候选−基线 |
|---|---|---|---:|---:|---:|---:|---:|
| agrifusion | 5m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 5m | energy_screen_position_pct | 4 | +0.1750 | 0.1750 | 0.0000 | +0.1750 |
| agrifusion | 5m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 5m | roof_leeward_opening_pct | 4 | +1.3000 | 3.0500 | 1.3500 | +1.7000 |
| agrifusion | 5m | roof_windward_opening_pct | 4 | -0.6500 | 3.6500 | 2.1250 | +1.5250 |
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
| agrifusion | 6h | roof_leeward_opening_pct | 4 | -40.5750 | 40.5750 | 38.9750 | +1.6000 |
| agrifusion | 6h | roof_windward_opening_pct | 4 | -0.0250 | 0.0250 | 0.0000 | +0.0250 |
| agrifusion | 24h | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| agrifusion | 24h | energy_screen_position_pct | 4 | -26.9000 | 27.0000 | 22.4250 | +4.5750 |
| agrifusion | 24h | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| agrifusion | 24h | roof_leeward_opening_pct | 4 | -3.5250 | 3.5250 | 1.9250 | +1.6000 |
| agrifusion | 24h | roof_windward_opening_pct | 4 | -2.4500 | 2.4500 | 2.4250 | +0.0250 |
| ideas | 5m | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 5m | energy_screen_position_pct | 1 | -6.0000 | 6.0000 | 0.0000 | +6.0000 |
| ideas | 5m | led_activation_pct | 1 | -80.0000 | 80.0000 | 0.0000 | +80.0000 |
| ideas | 5m | roof_leeward_opening_pct | 1 | -6.0000 | 6.0000 | 0.0000 | +6.0000 |
| ideas | 5m | roof_windward_opening_pct | 1 | -0.7000 | 0.7000 | 0.2000 | +0.5000 |
| ideas | 30m | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 30m | energy_screen_position_pct | 1 | -24.0000 | 24.0000 | 0.0000 | +24.0000 |
| ideas | 30m | led_activation_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| ideas | 30m | roof_leeward_opening_pct | 1 | -36.0000 | 36.0000 | 0.0000 | +36.0000 |
| ideas | 30m | roof_windward_opening_pct | 1 | -0.6000 | 0.6000 | 0.3000 | +0.3000 |
| ideas | 60m | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 60m | energy_screen_position_pct | 1 | -48.0000 | 48.0000 | 0.0000 | +48.0000 |
| ideas | 60m | led_activation_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| ideas | 60m | roof_leeward_opening_pct | 1 | -83.4000 | 83.4000 | 11.4000 | +72.0000 |
| ideas | 60m | roof_windward_opening_pct | 1 | -0.6000 | 0.6000 | 0.3000 | +0.3000 |
| ideas | 6h | blackout_screen_position_pct | 1 | -93.9000 | 93.9000 | 99.7000 | -5.8000 |
| ideas | 6h | energy_screen_position_pct | 1 | -94.8000 | 94.8000 | 0.0000 | +94.8000 |
| ideas | 6h | led_activation_pct | 1 | +0.0000 | 0.0000 | 80.0000 | -80.0000 |
| ideas | 6h | roof_leeward_opening_pct | 1 | -49.6000 | 49.6000 | 39.0000 | +10.6000 |
| ideas | 6h | roof_windward_opening_pct | 1 | +0.0000 | 0.0000 | 0.9000 | -0.9000 |
| ideas | 24h | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 24h | energy_screen_position_pct | 1 | -94.8000 | 94.8000 | 0.0000 | +94.8000 |
| ideas | 24h | led_activation_pct | 1 | +0.0000 | 0.0000 | 80.0000 | -80.0000 |
| ideas | 24h | roof_leeward_opening_pct | 1 | -50.7332 | 50.7332 | 36.5000 | +14.2332 |
| ideas | 24h | roof_windward_opening_pct | 1 | -38.5332 | 38.5332 | 39.0000 | -0.4668 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 2 | 216.2656 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 2 | 92.8214 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 2 | 6.2583 |
| 5m | candidate_action_change | changed | temperature_c | 2 | 2.6030 |
| 5m | candidate_action_change | unchanged | co2_ppm | 3 | 73.7808 |
| 5m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 52.0962 |
| 5m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 2.0431 |
| 5m | candidate_action_change | unchanged | temperature_c | 3 | 1.0401 |
| 5m | observed_action_change | changed | co2_ppm | 2 | 111.5214 |
| 5m | observed_action_change | changed | par_umol_m2_s | 2 | 40.4140 |
| 5m | observed_action_change | changed | relative_humidity_pct | 2 | 3.1697 |
| 5m | observed_action_change | changed | temperature_c | 2 | 1.5308 |
| 5m | observed_action_change | unchanged | co2_ppm | 3 | 143.6103 |
| 5m | observed_action_change | unchanged | par_umol_m2_s | 3 | 87.0344 |
| 5m | observed_action_change | unchanged | relative_humidity_pct | 3 | 4.1021 |
| 5m | observed_action_change | unchanged | temperature_c | 3 | 1.7549 |
| 5m | solar_regime | sunlit | co2_ppm | 5 | 130.7747 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 5 | 68.3863 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 5 | 3.7292 |
| 5m | solar_regime | sunlit | temperature_c | 5 | 1.6653 |
| 30m | candidate_action_change | changed | co2_ppm | 2 | 336.5546 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 2 | 30.2652 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 2 | 21.0667 |
| 30m | candidate_action_change | changed | temperature_c | 2 | 2.1333 |
| 30m | candidate_action_change | unchanged | co2_ppm | 3 | 214.3378 |
| 30m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 36.8867 |
| 30m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 14.7094 |
| 30m | candidate_action_change | unchanged | temperature_c | 3 | 1.5625 |
| 30m | observed_action_change | changed | co2_ppm | 3 | 318.6467 |
| 30m | observed_action_change | changed | par_umol_m2_s | 3 | 39.1616 |
| 30m | observed_action_change | changed | relative_humidity_pct | 3 | 21.3835 |
| 30m | observed_action_change | changed | temperature_c | 3 | 1.9445 |
| 30m | observed_action_change | unchanged | co2_ppm | 2 | 180.0913 |
| 30m | observed_action_change | unchanged | par_umol_m2_s | 2 | 26.8529 |
| 30m | observed_action_change | unchanged | relative_humidity_pct | 2 | 11.0555 |
| 30m | observed_action_change | unchanged | temperature_c | 2 | 1.5603 |
| 30m | solar_regime | sunlit | co2_ppm | 5 | 263.2245 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 5 | 34.2381 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 5 | 17.2523 |
| 30m | solar_regime | sunlit | temperature_c | 5 | 1.7908 |
| 60m | candidate_action_change | changed | co2_ppm | 2 | 284.4515 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 2 | 18.9315 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 2 | 26.4822 |
| 60m | candidate_action_change | changed | temperature_c | 2 | 1.0967 |
| 60m | candidate_action_change | unchanged | co2_ppm | 3 | 240.6672 |
| 60m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 16.6266 |
| 60m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 18.6602 |
| 60m | candidate_action_change | unchanged | temperature_c | 3 | 1.6974 |
| 60m | observed_action_change | changed | co2_ppm | 3 | 279.8025 |
| 60m | observed_action_change | changed | par_umol_m2_s | 3 | 22.3782 |
| 60m | observed_action_change | changed | relative_humidity_pct | 3 | 27.0200 |
| 60m | observed_action_change | changed | temperature_c | 3 | 1.1701 |
| 60m | observed_action_change | unchanged | co2_ppm | 2 | 225.7485 |
| 60m | observed_action_change | unchanged | par_umol_m2_s | 2 | 10.3041 |
| 60m | observed_action_change | unchanged | relative_humidity_pct | 2 | 13.9425 |
| 60m | observed_action_change | unchanged | temperature_c | 2 | 1.8877 |
| 60m | solar_regime | low_or_dark | co2_ppm | 1 | 133.2826 |
| 60m | solar_regime | low_or_dark | par_umol_m2_s | 1 | 3.4438 |
| 60m | solar_regime | low_or_dark | relative_humidity_pct | 1 | 4.8449 |
| 60m | solar_regime | low_or_dark | temperature_c | 1 | 1.8893 |
| 60m | solar_regime | sunlit | co2_ppm | 4 | 289.4055 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 4 | 21.0748 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 4 | 26.0250 |
| 60m | solar_regime | sunlit | temperature_c | 4 | 1.3491 |
| 6h | candidate_action_change | changed | co2_ppm | 5 | 75.0534 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 5 | 0.0000 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 5 | 30.6207 |
| 6h | candidate_action_change | changed | temperature_c | 5 | 0.2443 |
| 6h | observed_action_change | changed | co2_ppm | 5 | 75.0534 |
| 6h | observed_action_change | changed | par_umol_m2_s | 5 | 0.0000 |
| 6h | observed_action_change | changed | relative_humidity_pct | 5 | 30.6207 |
| 6h | observed_action_change | changed | temperature_c | 5 | 0.2443 |
| 6h | solar_regime | low_or_dark | co2_ppm | 5 | 75.0534 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 5 | 0.0000 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 5 | 30.6207 |
| 6h | solar_regime | low_or_dark | temperature_c | 5 | 0.2443 |
| 24h | candidate_action_change | changed | co2_ppm | 5 | 295.5885 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 5 | 47.6380 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 5 | 36.1303 |
| 24h | candidate_action_change | changed | temperature_c | 5 | 0.6894 |
| 24h | observed_action_change | changed | co2_ppm | 5 | 295.5885 |
| 24h | observed_action_change | changed | par_umol_m2_s | 5 | 47.6380 |
| 24h | observed_action_change | changed | relative_humidity_pct | 5 | 36.1303 |
| 24h | observed_action_change | changed | temperature_c | 5 | 0.6894 |
| 24h | solar_regime | sunlit | co2_ppm | 5 | 295.5885 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 5 | 47.6380 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 5 | 36.1303 |
| 24h | solar_regime | sunlit | temperature_c | 5 | 0.6894 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes cover 2 of 6 teams: agrifusion, ideas. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r22.json`
