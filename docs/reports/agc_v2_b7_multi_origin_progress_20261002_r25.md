# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T17:28:04.081389+00:00`
- 已完成起点：`7/24`
- 已覆盖团队：`agrifusion, ideas`（共 2/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`23c57e5faa2788bb05d6e5c4b37213bc003bc6162544408ecb8ee0dcde5f6f89`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 7 | -144.9335 | 144.9335 | 23.8571 | +121.0764 |
| 5m | par_umol_m2_s | 7 | -66.6679 | 66.6679 | 8.4286 | +58.2394 |
| 5m | relative_humidity_pct | 7 | -2.4921 | 3.8017 | 1.3000 | +2.5017 |
| 5m | temperature_c | 7 | -1.9052 | 1.9052 | 0.1571 | +1.7481 |
| 30m | co2_ppm | 7 | -271.8356 | 271.8356 | 21.7143 | +250.1213 |
| 30m | par_umol_m2_s | 7 | -35.7989 | 35.7989 | 9.5714 | +26.2275 |
| 30m | relative_humidity_pct | 7 | -16.4043 | 16.8317 | 0.9857 | +15.8459 |
| 30m | temperature_c | 7 | -1.9531 | 1.9531 | 0.2429 | +1.7102 |
| 60m | co2_ppm | 7 | -263.7774 | 263.7774 | 30.4286 | +233.3489 |
| 60m | par_umol_m2_s | 7 | -19.7829 | 19.7829 | 48.5714 | -28.7885 |
| 60m | relative_humidity_pct | 7 | -23.2478 | 23.2478 | 1.3429 | +21.9050 |
| 60m | temperature_c | 7 | -0.8313 | 1.2503 | 0.3857 | +0.8645 |
| 6h | co2_ppm | 7 | -34.6223 | 90.0004 | 221.1429 | -131.1424 |
| 6h | par_umol_m2_s | 7 | +0.0000 | 0.0000 | 66.4286 | -66.4286 |
| 6h | relative_humidity_pct | 7 | -30.0688 | 30.0688 | 9.4571 | +20.6117 |
| 6h | temperature_c | 7 | +0.0662 | 0.2960 | 3.8429 | -3.5468 |
| 24h | co2_ppm | 7 | -293.3185 | 293.3185 | 50.1429 | +243.1757 |
| 24h | par_umol_m2_s | 7 | -40.6546 | 40.6546 | 30.8571 | +9.7975 |
| 24h | relative_humidity_pct | 7 | -32.5019 | 32.5019 | 7.0429 | +25.4591 |
| 24h | temperature_c | 7 | -0.6097 | 0.6403 | 1.2857 | -0.6454 |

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
| ideas | 5m | co2_ppm | 3 | -215.7376 | 215.7376 | 38.0000 | +177.7376 |
| ideas | 5m | par_umol_m2_s | 3 | -97.3508 | 97.3508 | 8.0000 | +89.3508 |
| ideas | 5m | relative_humidity_pct | 3 | -4.2537 | 5.2641 | 1.4000 | +3.8641 |
| ideas | 5m | temperature_c | 3 | -2.9363 | 2.9363 | 0.1333 | +2.8030 |
| ideas | 30m | co2_ppm | 3 | -324.7175 | 324.7175 | 16.6667 | +308.0509 |
| ideas | 30m | par_umol_m2_s | 3 | -37.3061 | 37.3061 | 10.6667 | +26.6394 |
| ideas | 30m | relative_humidity_pct | 3 | -18.3280 | 18.3280 | 0.9333 | +17.3947 |
| ideas | 30m | temperature_c | 3 | -2.3907 | 2.3907 | 0.3000 | +2.0907 |
| ideas | 60m | co2_ppm | 3 | -287.3445 | 287.3445 | 48.6667 | +238.6779 |
| ideas | 60m | par_umol_m2_s | 3 | -23.9414 | 23.9414 | 80.0000 | -56.0586 |
| ideas | 60m | relative_humidity_pct | 3 | -28.1118 | 28.1118 | 1.4000 | +26.7118 |
| ideas | 60m | temperature_c | 3 | +0.2832 | 0.6942 | 0.4667 | +0.2276 |
| ideas | 6h | co2_ppm | 3 | +36.4437 | 92.7718 | 201.3333 | -108.5616 |
| ideas | 6h | par_umol_m2_s | 3 | +0.0000 | 0.0000 | 96.6667 | -96.6667 |
| ideas | 6h | relative_humidity_pct | 3 | -27.3546 | 27.3546 | 11.5667 | +15.7879 |
| ideas | 6h | temperature_c | 3 | +0.3361 | 0.3361 | 4.0333 | -3.6972 |
| ideas | 24h | co2_ppm | 3 | -306.3598 | 306.3598 | 40.6667 | +265.6931 |
| ideas | 24h | par_umol_m2_s | 3 | -42.0439 | 42.0439 | 17.6667 | +24.3772 |
| ideas | 24h | relative_humidity_pct | 3 | -26.9882 | 26.9882 | 6.4333 | +20.5549 |
| ideas | 24h | temperature_c | 3 | -1.2053 | 1.2053 | 1.9667 | -0.7614 |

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
| ideas | 5m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 5m | energy_screen_position_pct | 3 | -6.0000 | 6.0000 | 0.0000 | +6.0000 |
| ideas | 5m | led_activation_pct | 3 | -26.6667 | 26.6667 | 0.0000 | +26.6667 |
| ideas | 5m | roof_leeward_opening_pct | 3 | -5.7667 | 5.9667 | 3.7667 | +2.2000 |
| ideas | 5m | roof_windward_opening_pct | 3 | +0.6333 | 1.3667 | 1.0667 | +0.3000 |
| ideas | 30m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 30m | energy_screen_position_pct | 3 | -24.0000 | 24.0000 | 0.0000 | +24.0000 |
| ideas | 30m | led_activation_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| ideas | 30m | roof_leeward_opening_pct | 3 | -24.4000 | 24.4000 | 0.4000 | +24.0000 |
| ideas | 30m | roof_windward_opening_pct | 3 | -0.3667 | 0.3667 | 0.1000 | +0.2667 |
| ideas | 60m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 60m | energy_screen_position_pct | 3 | -48.0000 | 48.0000 | 0.0000 | +48.0000 |
| ideas | 60m | led_activation_pct | 3 | +0.0000 | 0.0000 | 53.3333 | -53.3333 |
| ideas | 60m | roof_leeward_opening_pct | 3 | -44.5333 | 44.5333 | 3.8667 | +40.6667 |
| ideas | 60m | roof_windward_opening_pct | 3 | -0.4000 | 0.4000 | 0.1333 | +0.2667 |
| ideas | 6h | blackout_screen_position_pct | 3 | -93.9000 | 93.9000 | 99.7000 | -5.8000 |
| ideas | 6h | energy_screen_position_pct | 3 | -94.8000 | 94.8000 | 0.0000 | +94.8000 |
| ideas | 6h | led_activation_pct | 3 | +0.0000 | 0.0000 | 26.6667 | -26.6667 |
| ideas | 6h | roof_leeward_opening_pct | 3 | -74.7333 | 74.7333 | 54.5333 | +20.2000 |
| ideas | 6h | roof_windward_opening_pct | 3 | +0.0000 | 0.0000 | 0.4667 | -0.4667 |
| ideas | 24h | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 24h | energy_screen_position_pct | 3 | -94.8000 | 94.8000 | 0.0000 | +94.8000 |
| ideas | 24h | led_activation_pct | 3 | +0.0000 | 0.0000 | 26.6667 | -26.6667 |
| ideas | 24h | roof_leeward_opening_pct | 3 | -36.2444 | 36.2444 | 16.8333 | +19.4111 |
| ideas | 24h | roof_windward_opening_pct | 3 | -13.4444 | 13.4444 | 15.7000 | -2.2556 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 4 | 198.2981 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 4 | 77.5967 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 4 | 5.1207 |
| 5m | candidate_action_change | changed | temperature_c | 4 | 2.5540 |
| 5m | candidate_action_change | unchanged | co2_ppm | 3 | 73.7808 |
| 5m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 52.0962 |
| 5m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 2.0431 |
| 5m | candidate_action_change | unchanged | temperature_c | 3 | 1.0401 |
| 5m | observed_action_change | changed | co2_ppm | 4 | 145.9259 |
| 5m | observed_action_change | changed | par_umol_m2_s | 4 | 51.3931 |
| 5m | observed_action_change | changed | relative_humidity_pct | 4 | 3.5764 |
| 5m | observed_action_change | changed | temperature_c | 4 | 2.0179 |
| 5m | observed_action_change | unchanged | co2_ppm | 3 | 143.6103 |
| 5m | observed_action_change | unchanged | par_umol_m2_s | 3 | 87.0344 |
| 5m | observed_action_change | unchanged | relative_humidity_pct | 3 | 4.1021 |
| 5m | observed_action_change | unchanged | temperature_c | 3 | 1.7549 |
| 5m | solar_regime | sunlit | co2_ppm | 7 | 144.9335 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 7 | 66.6679 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 7 | 3.8017 |
| 5m | solar_regime | sunlit | temperature_c | 7 | 1.9052 |
| 30m | candidate_action_change | changed | co2_ppm | 4 | 314.9589 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 4 | 34.9830 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 4 | 18.4234 |
| 30m | candidate_action_change | changed | temperature_c | 4 | 2.2460 |
| 30m | candidate_action_change | unchanged | co2_ppm | 3 | 214.3378 |
| 30m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 36.8867 |
| 30m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 14.7094 |
| 30m | candidate_action_change | unchanged | temperature_c | 3 | 1.5625 |
| 30m | observed_action_change | changed | co2_ppm | 5 | 308.5333 |
| 30m | observed_action_change | changed | par_umol_m2_s | 5 | 39.3773 |
| 30m | observed_action_change | changed | relative_humidity_pct | 5 | 19.1421 |
| 30m | observed_action_change | changed | temperature_c | 5 | 2.1102 |
| 30m | observed_action_change | unchanged | co2_ppm | 2 | 180.0913 |
| 30m | observed_action_change | unchanged | par_umol_m2_s | 2 | 26.8529 |
| 30m | observed_action_change | unchanged | relative_humidity_pct | 2 | 11.0555 |
| 30m | observed_action_change | unchanged | temperature_c | 2 | 1.5603 |
| 30m | solar_regime | sunlit | co2_ppm | 7 | 271.8356 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 7 | 35.7989 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 7 | 16.8317 |
| 30m | solar_regime | sunlit | temperature_c | 7 | 1.9531 |
| 60m | candidate_action_change | changed | co2_ppm | 4 | 281.1101 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 4 | 22.1501 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 4 | 26.6886 |
| 60m | candidate_action_change | changed | temperature_c | 4 | 0.9149 |
| 60m | candidate_action_change | unchanged | co2_ppm | 3 | 240.6672 |
| 60m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 16.6266 |
| 60m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 18.6602 |
| 60m | candidate_action_change | unchanged | temperature_c | 3 | 1.6974 |
| 60m | observed_action_change | changed | co2_ppm | 5 | 278.9890 |
| 60m | observed_action_change | changed | par_umol_m2_s | 5 | 23.5744 |
| 60m | observed_action_change | changed | relative_humidity_pct | 5 | 26.9700 |
| 60m | observed_action_change | changed | temperature_c | 5 | 0.9953 |
| 60m | observed_action_change | unchanged | co2_ppm | 2 | 225.7485 |
| 60m | observed_action_change | unchanged | par_umol_m2_s | 2 | 10.3041 |
| 60m | observed_action_change | unchanged | relative_humidity_pct | 2 | 13.9425 |
| 60m | observed_action_change | unchanged | temperature_c | 2 | 1.8877 |
| 60m | solar_regime | low_or_dark | co2_ppm | 1 | 133.2826 |
| 60m | solar_regime | low_or_dark | par_umol_m2_s | 1 | 3.4438 |
| 60m | solar_regime | low_or_dark | relative_humidity_pct | 1 | 4.8449 |
| 60m | solar_regime | low_or_dark | temperature_c | 1 | 1.8893 |
| 60m | solar_regime | sunlit | co2_ppm | 6 | 285.5266 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 6 | 22.5061 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 6 | 26.3150 |
| 60m | solar_regime | sunlit | temperature_c | 6 | 1.1438 |
| 6h | candidate_action_change | changed | co2_ppm | 7 | 90.0004 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 7 | 0.0000 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 7 | 30.0688 |
| 6h | candidate_action_change | changed | temperature_c | 7 | 0.2960 |
| 6h | observed_action_change | changed | co2_ppm | 7 | 90.0004 |
| 6h | observed_action_change | changed | par_umol_m2_s | 7 | 0.0000 |
| 6h | observed_action_change | changed | relative_humidity_pct | 7 | 30.0688 |
| 6h | observed_action_change | changed | temperature_c | 7 | 0.2960 |
| 6h | solar_regime | low_or_dark | co2_ppm | 7 | 90.0004 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 7 | 0.0000 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 7 | 30.0688 |
| 6h | solar_regime | low_or_dark | temperature_c | 7 | 0.2960 |
| 24h | candidate_action_change | changed | co2_ppm | 7 | 293.3185 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 7 | 40.6546 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 7 | 32.5019 |
| 24h | candidate_action_change | changed | temperature_c | 7 | 0.6403 |
| 24h | observed_action_change | changed | co2_ppm | 7 | 293.3185 |
| 24h | observed_action_change | changed | par_umol_m2_s | 7 | 40.6546 |
| 24h | observed_action_change | changed | relative_humidity_pct | 7 | 32.5019 |
| 24h | observed_action_change | changed | temperature_c | 7 | 0.6403 |
| 24h | solar_regime | sunlit | co2_ppm | 7 | 293.3185 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 7 | 40.6546 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 7 | 32.5019 |
| 24h | solar_regime | sunlit | temperature_c | 7 | 0.6403 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes cover 2 of 6 teams: agrifusion, ideas. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r25.json`
