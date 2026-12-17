# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T17:31:06.481221+00:00`
- 已完成起点：`8/24`
- 已覆盖团队：`agrifusion, ideas`（共 2/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3, ideas/origin_4`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`0c8cbc97019a17ac4f655e6ae6e114ed833c689982d95ecd7b1721d4bdd4e034`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 8 | -130.8206 | 130.8206 | 20.8750 | +109.9456 |
| 5m | par_umol_m2_s | 8 | -61.2546 | 61.2546 | 7.6250 | +53.6296 |
| 5m | relative_humidity_pct | 8 | -1.9753 | 3.5318 | 1.2125 | +2.3193 |
| 5m | temperature_c | 8 | -1.7863 | 1.7863 | 0.1500 | +1.6363 |
| 30m | co2_ppm | 8 | -248.1829 | 248.1829 | 19.1250 | +229.0579 |
| 30m | par_umol_m2_s | 8 | -33.8139 | 33.8139 | 8.5000 | +25.3139 |
| 30m | relative_humidity_pct | 8 | -14.1055 | 14.9760 | 0.9625 | +14.0135 |
| 30m | temperature_c | 8 | -2.0022 | 2.0022 | 0.2375 | +1.7647 |
| 60m | co2_ppm | 8 | -242.6132 | 242.6132 | 27.3750 | +215.2382 |
| 60m | par_umol_m2_s | 8 | -19.3263 | 19.3263 | 59.7500 | -40.4237 |
| 60m | relative_humidity_pct | 8 | -21.5120 | 21.5120 | 1.4000 | +20.1120 |
| 60m | temperature_c | 8 | -0.7070 | 1.1144 | 0.3375 | +0.7769 |
| 6h | co2_ppm | 8 | -10.1091 | 98.9358 | 222.5000 | -123.5642 |
| 6h | par_umol_m2_s | 8 | +0.0000 | 0.0000 | 61.0000 | -61.0000 |
| 6h | relative_humidity_pct | 8 | -29.1675 | 29.1675 | 9.6625 | +19.5050 |
| 6h | temperature_c | 8 | +0.0287 | 0.2883 | 3.8625 | -3.5742 |
| 24h | co2_ppm | 8 | -296.8803 | 296.8803 | 45.2500 | +251.6303 |
| 24h | par_umol_m2_s | 8 | -37.9967 | 37.9967 | 28.6250 | +9.3717 |
| 24h | relative_humidity_pct | 8 | -33.8055 | 33.8055 | 6.9000 | +26.9055 |
| 24h | temperature_c | 8 | -0.6195 | 0.6462 | 1.1500 | -0.5038 |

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
| ideas | 5m | co2_ppm | 4 | -169.8107 | 169.8107 | 28.5000 | +141.3107 |
| ideas | 5m | par_umol_m2_s | 4 | -78.8534 | 78.8534 | 6.5000 | +72.3534 |
| ideas | 5m | relative_humidity_pct | 4 | -2.7796 | 4.3587 | 1.2000 | +3.1587 |
| ideas | 5m | temperature_c | 4 | -2.4408 | 2.4408 | 0.1250 | +2.3158 |
| ideas | 30m | co2_ppm | 4 | -264.1917 | 264.1917 | 12.7500 | +251.4417 |
| ideas | 30m | par_umol_m2_s | 4 | -32.9594 | 32.9594 | 8.2500 | +24.7094 |
| ideas | 30m | relative_humidity_pct | 4 | -13.2495 | 14.2426 | 0.9000 | +13.3426 |
| ideas | 30m | temperature_c | 4 | -2.3795 | 2.3795 | 0.2750 | +2.1045 |
| ideas | 60m | co2_ppm | 4 | -239.1243 | 239.1243 | 38.0000 | +201.1243 |
| ideas | 60m | par_umol_m2_s | 4 | -21.9886 | 21.9886 | 94.5000 | -72.5114 |
| ideas | 60m | relative_humidity_pct | 4 | -23.4242 | 23.4242 | 1.5000 | +21.9242 |
| ideas | 60m | temperature_c | 4 | +0.2533 | 0.5616 | 0.3500 | +0.2116 |
| ideas | 6h | co2_ppm | 4 | +67.7037 | 109.9497 | 209.0000 | -99.0503 |
| ideas | 6h | par_umol_m2_s | 4 | +0.0000 | 0.0000 | 78.2500 | -78.2500 |
| ideas | 6h | relative_humidity_pct | 4 | -26.2305 | 26.2305 | 11.4500 | +14.7805 |
| ideas | 6h | temperature_c | 4 | +0.1936 | 0.3106 | 4.0250 | -3.7144 |
| ideas | 24h | co2_ppm | 4 | -310.2231 | 310.2231 | 33.2500 | +276.9731 |
| ideas | 24h | par_umol_m2_s | 4 | -36.3807 | 36.3807 | 16.5000 | +19.8807 |
| ideas | 24h | relative_humidity_pct | 4 | -30.9737 | 30.9737 | 6.3000 | +24.6737 |
| ideas | 24h | temperature_c | 4 | -1.0759 | 1.0759 | 1.5250 | -0.4491 |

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
| ideas | 5m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 5m | energy_screen_position_pct | 4 | -6.0000 | 6.0000 | 0.0000 | +6.0000 |
| ideas | 5m | led_activation_pct | 4 | -20.0000 | 20.0000 | 0.0000 | +20.0000 |
| ideas | 5m | roof_leeward_opening_pct | 4 | -2.8250 | 5.9750 | 2.8250 | +3.1500 |
| ideas | 5m | roof_windward_opening_pct | 4 | +1.9750 | 2.5250 | 0.8000 | +1.7250 |
| ideas | 30m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 30m | energy_screen_position_pct | 4 | -24.0000 | 24.0000 | 0.0000 | +24.0000 |
| ideas | 30m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| ideas | 30m | roof_leeward_opening_pct | 4 | -18.3000 | 18.3000 | 0.3000 | +18.0000 |
| ideas | 30m | roof_windward_opening_pct | 4 | -0.2750 | 0.2750 | 0.0750 | +0.2000 |
| ideas | 60m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 60m | energy_screen_position_pct | 4 | -48.0000 | 48.0000 | 0.0000 | +48.0000 |
| ideas | 60m | led_activation_pct | 4 | +0.0000 | 0.0000 | 60.0000 | -60.0000 |
| ideas | 60m | roof_leeward_opening_pct | 4 | -33.4000 | 33.4000 | 2.9000 | +30.5000 |
| ideas | 60m | roof_windward_opening_pct | 4 | -0.3000 | 0.3000 | 0.1000 | +0.2000 |
| ideas | 6h | blackout_screen_position_pct | 4 | -93.9000 | 93.9000 | 99.7000 | -5.8000 |
| ideas | 6h | energy_screen_position_pct | 4 | -94.8000 | 94.8000 | 0.0000 | +94.8000 |
| ideas | 6h | led_activation_pct | 4 | +0.0000 | 0.0000 | 20.0000 | -20.0000 |
| ideas | 6h | roof_leeward_opening_pct | 4 | -78.6000 | 78.6000 | 63.4500 | +15.1500 |
| ideas | 6h | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 0.3500 | -0.3500 |
| ideas | 24h | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 24h | energy_screen_position_pct | 4 | -94.8000 | 94.8000 | 0.0000 | +94.8000 |
| ideas | 24h | led_activation_pct | 4 | +0.0000 | 0.0000 | 20.0000 | -20.0000 |
| ideas | 24h | roof_leeward_opening_pct | 4 | -27.5083 | 27.5083 | 12.9500 | +14.5583 |
| ideas | 24h | roof_windward_opening_pct | 4 | -10.0833 | 10.0833 | 11.7750 | -1.6917 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 5 | 165.0444 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 5 | 66.7496 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 5 | 4.4251 |
| 5m | candidate_action_change | changed | temperature_c | 5 | 2.2340 |
| 5m | candidate_action_change | unchanged | co2_ppm | 3 | 73.7808 |
| 5m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 52.0962 |
| 5m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 2.0431 |
| 5m | candidate_action_change | unchanged | temperature_c | 3 | 1.0401 |
| 5m | observed_action_change | changed | co2_ppm | 4 | 145.9259 |
| 5m | observed_action_change | changed | par_umol_m2_s | 4 | 51.3931 |
| 5m | observed_action_change | changed | relative_humidity_pct | 4 | 3.5764 |
| 5m | observed_action_change | changed | temperature_c | 4 | 2.0179 |
| 5m | observed_action_change | unchanged | co2_ppm | 4 | 115.7152 |
| 5m | observed_action_change | unchanged | par_umol_m2_s | 4 | 71.1161 |
| 5m | observed_action_change | unchanged | relative_humidity_pct | 4 | 3.4872 |
| 5m | observed_action_change | unchanged | temperature_c | 4 | 1.5548 |
| 5m | solar_regime | sunlit | co2_ppm | 8 | 130.8206 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 8 | 61.2546 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 8 | 3.5318 |
| 5m | solar_regime | sunlit | temperature_c | 8 | 1.7863 |
| 30m | candidate_action_change | changed | co2_ppm | 5 | 268.4900 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 5 | 31.9703 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 5 | 15.1360 |
| 30m | candidate_action_change | changed | temperature_c | 5 | 2.2660 |
| 30m | candidate_action_change | unchanged | co2_ppm | 3 | 214.3378 |
| 30m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 36.8867 |
| 30m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 14.7094 |
| 30m | candidate_action_change | unchanged | temperature_c | 3 | 1.5625 |
| 30m | observed_action_change | changed | co2_ppm | 5 | 308.5333 |
| 30m | observed_action_change | changed | par_umol_m2_s | 5 | 39.3773 |
| 30m | observed_action_change | changed | relative_humidity_pct | 5 | 19.1421 |
| 30m | observed_action_change | changed | temperature_c | 5 | 2.1102 |
| 30m | observed_action_change | unchanged | co2_ppm | 3 | 147.5989 |
| 30m | observed_action_change | unchanged | par_umol_m2_s | 3 | 24.5417 |
| 30m | observed_action_change | unchanged | relative_humidity_pct | 3 | 8.0325 |
| 30m | observed_action_change | unchanged | temperature_c | 3 | 1.8222 |
| 30m | solar_regime | sunlit | co2_ppm | 8 | 248.1829 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 8 | 33.8139 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 8 | 14.9760 |
| 30m | solar_regime | sunlit | temperature_c | 8 | 2.0022 |
| 60m | candidate_action_change | changed | co2_ppm | 5 | 243.7808 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 5 | 20.9461 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 5 | 23.2231 |
| 60m | candidate_action_change | changed | temperature_c | 5 | 0.7646 |
| 60m | candidate_action_change | unchanged | co2_ppm | 3 | 240.6672 |
| 60m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 16.6266 |
| 60m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 18.6602 |
| 60m | candidate_action_change | unchanged | temperature_c | 3 | 1.6974 |
| 60m | observed_action_change | changed | co2_ppm | 6 | 248.2348 |
| 60m | observed_action_change | changed | par_umol_m2_s | 6 | 22.3337 |
| 60m | observed_action_change | changed | relative_humidity_pct | 6 | 24.0352 |
| 60m | observed_action_change | changed | temperature_c | 6 | 0.8567 |
| 60m | observed_action_change | unchanged | co2_ppm | 2 | 225.7485 |
| 60m | observed_action_change | unchanged | par_umol_m2_s | 2 | 10.3041 |
| 60m | observed_action_change | unchanged | relative_humidity_pct | 2 | 13.9425 |
| 60m | observed_action_change | unchanged | temperature_c | 2 | 1.8877 |
| 60m | solar_regime | low_or_dark | co2_ppm | 2 | 113.8732 |
| 60m | solar_regime | low_or_dark | par_umol_m2_s | 2 | 9.7870 |
| 60m | solar_regime | low_or_dark | relative_humidity_pct | 2 | 7.1031 |
| 60m | solar_regime | low_or_dark | temperature_c | 2 | 1.0264 |
| 60m | solar_regime | sunlit | co2_ppm | 6 | 285.5266 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 6 | 22.5061 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 6 | 26.3150 |
| 60m | solar_regime | sunlit | temperature_c | 6 | 1.1438 |
| 6h | candidate_action_change | changed | co2_ppm | 8 | 98.9358 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 8 | 0.0000 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 8 | 29.1675 |
| 6h | candidate_action_change | changed | temperature_c | 8 | 0.2883 |
| 6h | observed_action_change | changed | co2_ppm | 8 | 98.9358 |
| 6h | observed_action_change | changed | par_umol_m2_s | 8 | 0.0000 |
| 6h | observed_action_change | changed | relative_humidity_pct | 8 | 29.1675 |
| 6h | observed_action_change | changed | temperature_c | 8 | 0.2883 |
| 6h | solar_regime | low_or_dark | co2_ppm | 8 | 98.9358 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 8 | 0.0000 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 8 | 29.1675 |
| 6h | solar_regime | low_or_dark | temperature_c | 8 | 0.2883 |
| 24h | candidate_action_change | changed | co2_ppm | 8 | 296.8803 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 8 | 37.9967 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 8 | 33.8055 |
| 24h | candidate_action_change | changed | temperature_c | 8 | 0.6462 |
| 24h | observed_action_change | changed | co2_ppm | 8 | 296.8803 |
| 24h | observed_action_change | changed | par_umol_m2_s | 8 | 37.9967 |
| 24h | observed_action_change | changed | relative_humidity_pct | 8 | 33.8055 |
| 24h | observed_action_change | changed | temperature_c | 8 | 0.6462 |
| 24h | solar_regime | sunlit | co2_ppm | 8 | 296.8803 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 8 | 37.9967 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 8 | 33.8055 |
| 24h | solar_regime | sunlit | temperature_c | 8 | 0.6462 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes cover 2 of 6 teams: agrifusion, ideas. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r26.json`
