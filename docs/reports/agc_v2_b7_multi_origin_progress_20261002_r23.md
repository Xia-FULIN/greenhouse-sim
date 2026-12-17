# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T17:06:07.163864+00:00`
- 已完成起点：`6/24`
- 已覆盖团队：`agrifusion, ideas`（共 2/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`22de93b38c40d58b059fca2829ba07fd070d404c7d2eb50684452b8af204d9a9`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 6 | -159.4874 | 159.4874 | 17.6667 | +141.8207 |
| 5m | par_umol_m2_s | 6 | -67.7139 | 67.7139 | 9.5000 | +58.2139 |
| 5m | relative_humidity_pct | 6 | -3.1600 | 4.1827 | 0.9667 | +3.2161 |
| 5m | temperature_c | 6 | -1.9150 | 1.9150 | 0.1667 | +1.7484 |
| 30m | co2_ppm | 6 | -276.4405 | 276.4405 | 18.6667 | +257.7738 |
| 30m | par_umol_m2_s | 6 | -33.6503 | 33.6503 | 9.5000 | +24.1503 |
| 30m | relative_humidity_pct | 6 | -16.4714 | 16.9700 | 1.1167 | +15.8533 |
| 30m | temperature_c | 6 | -1.9748 | 1.9748 | 0.2000 | +1.7748 |
| 60m | co2_ppm | 6 | -266.6284 | 266.6284 | 25.3333 | +241.2951 |
| 60m | par_umol_m2_s | 6 | -18.3122 | 18.3122 | 37.5000 | -19.1878 |
| 60m | relative_humidity_pct | 6 | -22.6686 | 22.6686 | 1.5167 | +21.1520 |
| 60m | temperature_c | 6 | -1.1477 | 1.2809 | 0.3000 | +0.9809 |
| 6h | co2_ppm | 6 | -68.7667 | 76.6265 | 208.5000 | -131.8735 |
| 6h | par_umol_m2_s | 6 | +0.0000 | 0.0000 | 66.6667 | -66.6667 |
| 6h | relative_humidity_pct | 6 | -30.0792 | 30.0792 | 9.0667 | +21.0125 |
| 6h | temperature_c | 6 | -0.0559 | 0.2122 | 3.5000 | -3.2878 |
| 24h | co2_ppm | 6 | -287.0496 | 287.0496 | 48.3333 | +238.7163 |
| 24h | par_umol_m2_s | 6 | -42.9084 | 42.9084 | 34.6667 | +8.2417 |
| 24h | relative_humidity_pct | 6 | -31.1009 | 31.1009 | 8.1000 | +23.0009 |
| 24h | temperature_c | 6 | -0.5400 | 0.5757 | 1.4667 | -0.8910 |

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
| ideas | 5m | co2_ppm | 2 | -294.8013 | 294.8013 | 26.5000 | +268.3013 |
| ideas | 5m | par_umol_m2_s | 2 | -115.8303 | 115.8303 | 11.0000 | +104.8303 |
| ideas | 5m | relative_humidity_pct | 2 | -7.1383 | 7.1383 | 0.4500 | +6.6883 |
| ideas | 5m | temperature_c | 2 | -3.4814 | 3.4814 | 0.1500 | +3.3314 |
| ideas | 30m | co2_ppm | 2 | -364.9733 | 364.9733 | 5.0000 | +359.9733 |
| ideas | 30m | par_umol_m2_s | 2 | -31.6138 | 31.6138 | 11.0000 | +20.6138 |
| ideas | 30m | relative_humidity_pct | 2 | -19.4912 | 19.4912 | 1.3000 | +18.1912 |
| ideas | 30m | temperature_c | 2 | -2.6745 | 2.6745 | 0.2000 | +2.4745 |
| ideas | 60m | co2_ppm | 2 | -307.6811 | 307.6811 | 42.5000 | +265.1811 |
| ideas | 60m | par_umol_m2_s | 2 | -21.6085 | 21.6085 | 62.5000 | -40.8915 |
| ideas | 60m | relative_humidity_pct | 2 | -28.8062 | 28.8062 | 1.9500 | +26.8562 |
| ideas | 60m | temperature_c | 2 | -0.1085 | 0.5080 | 0.2500 | +0.2580 |
| ideas | 6h | co2_ppm | 2 | -30.4562 | 54.0358 | 153.5000 | -99.4642 |
| ideas | 6h | par_umol_m2_s | 2 | +0.0000 | 0.0000 | 112.5000 | -112.5000 |
| ideas | 6h | relative_humidity_pct | 2 | -26.0284 | 26.0284 | 11.4500 | +14.5784 |
| ideas | 6h | temperature_c | 2 | +0.1046 | 0.1046 | 3.1000 | -2.9954 |
| ideas | 24h | co2_ppm | 2 | -294.0737 | 294.0737 | 30.5000 | +263.5737 |
| ideas | 24h | par_umol_m2_s | 2 | -49.4997 | 49.4997 | 22.5000 | +26.9997 |
| ideas | 24h | relative_humidity_pct | 2 | -20.0283 | 20.0283 | 9.3000 | +10.7283 |
| ideas | 24h | temperature_c | 2 | -1.2939 | 1.2939 | 2.8500 | -1.5561 |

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
| ideas | 5m | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 5m | energy_screen_position_pct | 2 | -6.0000 | 6.0000 | 0.0000 | +6.0000 |
| ideas | 5m | led_activation_pct | 2 | -40.0000 | 40.0000 | 0.0000 | +40.0000 |
| ideas | 5m | roof_leeward_opening_pct | 2 | -8.8000 | 8.8000 | 2.8000 | +6.0000 |
| ideas | 5m | roof_windward_opening_pct | 2 | -0.5500 | 0.5500 | 0.1000 | +0.4500 |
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
| ideas | 24h | roof_leeward_opening_pct | 2 | -50.4666 | 50.4666 | 18.3500 | +32.1166 |
| ideas | 24h | roof_windward_opening_pct | 2 | -19.2666 | 19.2666 | 19.7000 | -0.4334 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 3 | 245.1940 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 3 | 83.3317 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 3 | 6.3224 |
| 5m | candidate_action_change | changed | temperature_c | 3 | 2.7899 |
| 5m | candidate_action_change | unchanged | co2_ppm | 3 | 73.7808 |
| 5m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 52.0962 |
| 5m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 2.0431 |
| 5m | candidate_action_change | unchanged | temperature_c | 3 | 1.0401 |
| 5m | observed_action_change | changed | co2_ppm | 3 | 175.3646 |
| 5m | observed_action_change | changed | par_umol_m2_s | 3 | 48.3935 |
| 5m | observed_action_change | changed | relative_humidity_pct | 3 | 4.2634 |
| 5m | observed_action_change | changed | temperature_c | 3 | 2.0751 |
| 5m | observed_action_change | unchanged | co2_ppm | 3 | 143.6103 |
| 5m | observed_action_change | unchanged | par_umol_m2_s | 3 | 87.0344 |
| 5m | observed_action_change | unchanged | relative_humidity_pct | 3 | 4.1021 |
| 5m | observed_action_change | unchanged | temperature_c | 3 | 1.7549 |
| 5m | solar_regime | sunlit | co2_ppm | 6 | 159.4874 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 6 | 67.7139 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 6 | 4.1827 |
| 5m | solar_regime | sunlit | temperature_c | 6 | 1.9150 |
| 30m | candidate_action_change | changed | co2_ppm | 3 | 338.5432 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 3 | 30.4139 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 3 | 19.2306 |
| 30m | candidate_action_change | changed | temperature_c | 3 | 2.3870 |
| 30m | candidate_action_change | unchanged | co2_ppm | 3 | 214.3378 |
| 30m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 36.8867 |
| 30m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 14.7094 |
| 30m | candidate_action_change | unchanged | temperature_c | 3 | 1.5625 |
| 30m | observed_action_change | changed | co2_ppm | 4 | 324.6151 |
| 30m | observed_action_change | changed | par_umol_m2_s | 4 | 37.0490 |
| 30m | observed_action_change | changed | relative_humidity_pct | 4 | 19.9272 |
| 30m | observed_action_change | changed | temperature_c | 4 | 2.1820 |
| 30m | observed_action_change | unchanged | co2_ppm | 2 | 180.0913 |
| 30m | observed_action_change | unchanged | par_umol_m2_s | 2 | 26.8529 |
| 30m | observed_action_change | unchanged | relative_humidity_pct | 2 | 11.0555 |
| 30m | observed_action_change | unchanged | temperature_c | 2 | 1.5603 |
| 30m | solar_regime | sunlit | co2_ppm | 6 | 276.4405 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 6 | 33.6503 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 6 | 16.9700 |
| 30m | solar_regime | sunlit | temperature_c | 6 | 1.9748 |
| 60m | candidate_action_change | changed | co2_ppm | 3 | 292.5897 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 3 | 19.9978 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 3 | 26.6771 |
| 60m | candidate_action_change | changed | temperature_c | 3 | 0.8643 |
| 60m | candidate_action_change | unchanged | co2_ppm | 3 | 240.6672 |
| 60m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 16.6266 |
| 60m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 18.6602 |
| 60m | candidate_action_change | unchanged | temperature_c | 3 | 1.6974 |
| 60m | observed_action_change | changed | co2_ppm | 4 | 287.0684 |
| 60m | observed_action_change | changed | par_umol_m2_s | 4 | 22.3162 |
| 60m | observed_action_change | changed | relative_humidity_pct | 4 | 27.0317 |
| 60m | observed_action_change | changed | temperature_c | 4 | 0.9775 |
| 60m | observed_action_change | unchanged | co2_ppm | 2 | 225.7485 |
| 60m | observed_action_change | unchanged | par_umol_m2_s | 2 | 10.3041 |
| 60m | observed_action_change | unchanged | relative_humidity_pct | 2 | 13.9425 |
| 60m | observed_action_change | unchanged | temperature_c | 2 | 1.8877 |
| 60m | solar_regime | low_or_dark | co2_ppm | 1 | 133.2826 |
| 60m | solar_regime | low_or_dark | par_umol_m2_s | 1 | 3.4438 |
| 60m | solar_regime | low_or_dark | relative_humidity_pct | 1 | 4.8449 |
| 60m | solar_regime | low_or_dark | temperature_c | 1 | 1.8893 |
| 60m | solar_regime | sunlit | co2_ppm | 5 | 293.2976 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 5 | 21.2859 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 5 | 26.2334 |
| 60m | solar_regime | sunlit | temperature_c | 5 | 1.1592 |
| 6h | candidate_action_change | changed | co2_ppm | 6 | 76.6265 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 6 | 0.0000 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 6 | 30.0792 |
| 6h | candidate_action_change | changed | temperature_c | 6 | 0.2122 |
| 6h | observed_action_change | changed | co2_ppm | 6 | 76.6265 |
| 6h | observed_action_change | changed | par_umol_m2_s | 6 | 0.0000 |
| 6h | observed_action_change | changed | relative_humidity_pct | 6 | 30.0792 |
| 6h | observed_action_change | changed | temperature_c | 6 | 0.2122 |
| 6h | solar_regime | low_or_dark | co2_ppm | 6 | 76.6265 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 6 | 0.0000 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 6 | 30.0792 |
| 6h | solar_regime | low_or_dark | temperature_c | 6 | 0.2122 |
| 24h | candidate_action_change | changed | co2_ppm | 6 | 287.0496 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 6 | 42.9084 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 6 | 31.1009 |
| 24h | candidate_action_change | changed | temperature_c | 6 | 0.5757 |
| 24h | observed_action_change | changed | co2_ppm | 6 | 287.0496 |
| 24h | observed_action_change | changed | par_umol_m2_s | 6 | 42.9084 |
| 24h | observed_action_change | changed | relative_humidity_pct | 6 | 31.1009 |
| 24h | observed_action_change | changed | temperature_c | 6 | 0.5757 |
| 24h | solar_regime | sunlit | co2_ppm | 6 | 287.0496 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 6 | 42.9084 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 6 | 31.1009 |
| 24h | solar_regime | sunlit | temperature_c | 6 | 0.5757 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes cover 2 of 6 teams: agrifusion, ideas. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r23.json`
