# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T03:10:10.643556+00:00`
- 已完成起点：`9/24`
- 已覆盖团队：`agrifusion, ideas, mugrow`（共 3/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3, ideas/origin_4, mugrow/origin_1`
- 运行指纹：`2c4c7c7608c90be40fe2c7b98b2f6e2c8adfe642406369fb73fd2a6a4de7a135`
- 检查点 SHA-256：`c3e7c2daa15b59fce2f219fddc3ad874230bbc3aad21be4dc10fe84bf74b07e9`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 9 | -121.1163 | 121.1163 | 19.7778 | +101.3385 |
| 5m | par_umol_m2_s | 9 | -77.4954 | 77.4954 | 7.0000 | +70.4954 |
| 5m | relative_humidity_pct | 9 | -1.2974 | 3.5978 | 1.2111 | +2.3867 |
| 5m | temperature_c | 9 | -2.0618 | 2.0618 | 0.1889 | +1.8729 |
| 30m | co2_ppm | 9 | -224.1793 | 224.1793 | 19.7778 | +204.4015 |
| 30m | par_umol_m2_s | 9 | -53.9404 | 53.9404 | 8.2222 | +45.7181 |
| 30m | relative_humidity_pct | 9 | -13.1625 | 13.9363 | 1.3333 | +12.6030 |
| 30m | temperature_c | 9 | -2.1514 | 2.1514 | 0.2778 | +1.8737 |
| 60m | co2_ppm | 9 | -217.1799 | 217.1799 | 27.7778 | +189.4021 |
| 60m | par_umol_m2_s | 9 | -39.8609 | 39.8609 | 53.7778 | -13.9168 |
| 60m | relative_humidity_pct | 9 | -20.4586 | 20.4586 | 1.6667 | +18.7919 |
| 60m | temperature_c | 9 | -0.6553 | 1.0019 | 0.4444 | +0.5575 |
| 6h | co2_ppm | 9 | +4.6882 | 101.5804 | 203.0000 | -101.4196 |
| 6h | par_umol_m2_s | 9 | -0.8889 | 0.8889 | 76.8889 | -76.0000 |
| 6h | relative_humidity_pct | 9 | -27.6772 | 27.6772 | 11.0111 | +16.6660 |
| 6h | temperature_c | 9 | +0.0782 | 0.3118 | 3.8444 | -3.5326 |
| 24h | co2_ppm | 9 | -266.7376 | 266.7376 | 43.3333 | +223.4043 |
| 24h | par_umol_m2_s | 9 | -56.9853 | 56.9853 | 33.2222 | +23.7631 |
| 24h | relative_humidity_pct | 9 | -27.3808 | 27.3808 | 7.8000 | +19.5808 |
| 24h | temperature_c | 9 | -1.0524 | 1.0524 | 1.2111 | -0.1588 |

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
| ideas | 5m | co2_ppm | 4 | -169.8107 | 169.8107 | 28.5000 | +141.3107 |
| ideas | 5m | par_umol_m2_s | 4 | -78.8534 | 78.8534 | 6.5000 | +72.3534 |
| ideas | 5m | relative_humidity_pct | 4 | -2.7796 | 4.3587 | 1.2000 | +3.1587 |
| ideas | 5m | temperature_c | 4 | -2.4408 | 2.4408 | 0.1250 | +2.3158 |
| ideas | 30m | co2_ppm | 4 | -264.1908 | 264.1908 | 12.7500 | +251.4408 |
| ideas | 30m | par_umol_m2_s | 4 | -32.9594 | 32.9594 | 8.2500 | +24.7094 |
| ideas | 30m | relative_humidity_pct | 4 | -13.2452 | 14.2384 | 0.9000 | +13.3384 |
| ideas | 30m | temperature_c | 4 | -2.3839 | 2.3839 | 0.2750 | +2.1089 |
| ideas | 60m | co2_ppm | 4 | -239.1292 | 239.1292 | 38.0000 | +201.1292 |
| ideas | 60m | par_umol_m2_s | 4 | -21.9886 | 21.9886 | 94.5000 | -72.5114 |
| ideas | 60m | relative_humidity_pct | 4 | -23.4520 | 23.4520 | 1.5000 | +21.9520 |
| ideas | 60m | temperature_c | 4 | +0.2224 | 0.5574 | 0.3500 | +0.2074 |
| ideas | 6h | co2_ppm | 4 | +77.6701 | 119.8336 | 209.0000 | -89.1664 |
| ideas | 6h | par_umol_m2_s | 4 | +0.0000 | 0.0000 | 78.2500 | -78.2500 |
| ideas | 6h | relative_humidity_pct | 4 | -26.4731 | 26.4731 | 11.4500 | +15.0231 |
| ideas | 6h | temperature_c | 4 | +0.1721 | 0.2956 | 4.0250 | -3.7294 |
| ideas | 24h | co2_ppm | 4 | -308.9619 | 308.9619 | 33.2500 | +275.7119 |
| ideas | 24h | par_umol_m2_s | 4 | -36.3683 | 36.3683 | 16.5000 | +19.8683 |
| ideas | 24h | relative_humidity_pct | 4 | -30.4965 | 30.4965 | 6.3000 | +24.1965 |
| ideas | 24h | temperature_c | 4 | -1.2635 | 1.2635 | 1.5250 | -0.2615 |
| mugrow | 5m | co2_ppm | 1 | -43.4819 | 43.4819 | 11.0000 | +32.4819 |
| mugrow | 5m | par_umol_m2_s | 1 | -207.4219 | 207.4219 | 2.0000 | +205.4219 |
| mugrow | 5m | relative_humidity_pct | 1 | +4.1258 | 4.1258 | 1.2000 | +2.9258 |
| mugrow | 5m | temperature_c | 1 | -4.2658 | 4.2658 | 0.5000 | +3.7658 |
| mugrow | 30m | co2_ppm | 1 | -32.1537 | 32.1537 | 25.0000 | +7.1537 |
| mugrow | 30m | par_umol_m2_s | 1 | -214.9518 | 214.9518 | 6.0000 | +208.9518 |
| mugrow | 30m | relative_humidity_pct | 1 | -5.6357 | 5.6357 | 4.3000 | +1.3357 |
| mugrow | 30m | temperature_c | 1 | -3.3277 | 3.3277 | 0.6000 | +2.7277 |
| mugrow | 60m | co2_ppm | 1 | -13.6941 | 13.6941 | 31.0000 | -17.3059 |
| mugrow | 60m | par_umol_m2_s | 1 | -204.1379 | 204.1379 | 6.0000 | +198.1379 |
| mugrow | 60m | relative_humidity_pct | 1 | -11.9197 | 11.9197 | 3.8000 | +8.1197 |
| mugrow | 60m | temperature_c | 1 | -0.1184 | 0.1184 | 1.3000 | -1.1816 |
| mugrow | 6h | co2_ppm | 1 | +83.2014 | 83.2014 | 47.0000 | +36.2014 |
| mugrow | 6h | par_umol_m2_s | 1 | -8.0000 | 8.0000 | 204.0000 | -196.0000 |
| mugrow | 6h | relative_humidity_pct | 1 | -14.7839 | 14.7839 | 21.8000 | -7.0161 |
| mugrow | 6h | temperature_c | 1 | +0.5601 | 0.5601 | 3.7000 | -3.1399 |
| mugrow | 24h | co2_ppm | 1 | -30.0527 | 30.0527 | 28.0000 | +2.0527 |
| mugrow | 24h | par_umol_m2_s | 1 | -209.0275 | 209.0275 | 70.0000 | +139.0275 |
| mugrow | 24h | relative_humidity_pct | 1 | -15.4716 | 15.4716 | 15.0000 | +0.4716 |
| mugrow | 24h | temperature_c | 1 | -0.3012 | 0.3012 | 1.7000 | -1.3988 |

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
| ideas | 5m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 5m | energy_screen_position_pct | 4 | -6.0000 | 6.0000 | 0.0000 | +6.0000 |
| ideas | 5m | led_activation_pct | 4 | -20.0000 | 20.0000 | 0.0000 | +20.0000 |
| ideas | 5m | roof_leeward_opening_pct | 4 | +0.0000 | 6.0000 | 0.0000 | +6.0000 |
| ideas | 5m | roof_windward_opening_pct | 4 | +2.6750 | 3.3250 | 0.0000 | +3.3250 |
| ideas | 30m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 30m | energy_screen_position_pct | 4 | -24.0000 | 24.0000 | 0.0000 | +24.0000 |
| ideas | 30m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| ideas | 30m | roof_leeward_opening_pct | 4 | -18.3000 | 18.3000 | 0.3000 | +18.0000 |
| ideas | 30m | roof_windward_opening_pct | 4 | -0.2750 | 0.2750 | 0.0750 | +0.2000 |
| ideas | 60m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 60m | energy_screen_position_pct | 4 | -48.0000 | 48.0000 | 0.0000 | +48.0000 |
| ideas | 60m | led_activation_pct | 4 | +20.0000 | 20.0000 | 40.0000 | -20.0000 |
| ideas | 60m | roof_leeward_opening_pct | 4 | -34.3000 | 34.3000 | 3.8000 | +30.5000 |
| ideas | 60m | roof_windward_opening_pct | 4 | -0.3000 | 0.3000 | 0.1000 | +0.2000 |
| ideas | 6h | blackout_screen_position_pct | 4 | -93.9000 | 93.9000 | 99.7000 | -5.8000 |
| ideas | 6h | energy_screen_position_pct | 4 | -94.8000 | 94.8000 | 0.0000 | +94.8000 |
| ideas | 6h | led_activation_pct | 4 | +0.0000 | 0.0000 | 20.0000 | -20.0000 |
| ideas | 6h | roof_leeward_opening_pct | 4 | -78.6000 | 78.6000 | 63.4500 | +15.1500 |
| ideas | 6h | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 0.3500 | -0.3500 |
| ideas | 24h | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| ideas | 24h | energy_screen_position_pct | 4 | -94.8000 | 94.8000 | 0.0000 | +94.8000 |
| ideas | 24h | led_activation_pct | 4 | +0.0000 | 0.0000 | 20.0000 | -20.0000 |
| ideas | 24h | roof_leeward_opening_pct | 4 | -34.9319 | 34.9319 | 20.6000 | +14.3319 |
| ideas | 24h | roof_windward_opening_pct | 4 | -10.5319 | 10.5319 | 12.4500 | -1.9181 |
| mugrow | 5m | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 5m | energy_screen_position_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| mugrow | 5m | led_activation_pct | 1 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 5m | roof_leeward_opening_pct | 1 | -6.0000 | 6.0000 | 0.0000 | +6.0000 |
| mugrow | 5m | roof_windward_opening_pct | 1 | -6.0000 | 6.0000 | 0.0000 | +6.0000 |
| mugrow | 30m | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 30m | energy_screen_position_pct | 1 | +0.1000 | 0.1000 | 0.9000 | -0.8000 |
| mugrow | 30m | led_activation_pct | 1 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 30m | roof_leeward_opening_pct | 1 | -17.9000 | 17.9000 | 18.1000 | -0.2000 |
| mugrow | 30m | roof_windward_opening_pct | 1 | -16.5000 | 16.5000 | 19.5000 | -3.0000 |
| mugrow | 60m | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 60m | energy_screen_position_pct | 1 | +0.0000 | 0.0000 | 2.0000 | -2.0000 |
| mugrow | 60m | led_activation_pct | 1 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 60m | roof_leeward_opening_pct | 1 | -61.3000 | 61.3000 | 2.7000 | +58.6000 |
| mugrow | 60m | roof_windward_opening_pct | 1 | -34.0000 | 34.0000 | 7.7000 | +26.3000 |
| mugrow | 6h | blackout_screen_position_pct | 1 | +0.1000 | 0.1000 | 99.7000 | -99.6000 |
| mugrow | 6h | energy_screen_position_pct | 1 | -0.1000 | 0.1000 | 47.9000 | -47.8000 |
| mugrow | 6h | led_activation_pct | 1 | +0.0000 | 0.0000 | 100.0000 | -100.0000 |
| mugrow | 6h | roof_leeward_opening_pct | 1 | -45.6000 | 45.6000 | 13.0000 | +32.6000 |
| mugrow | 6h | roof_windward_opening_pct | 1 | +0.0000 | 0.0000 | 41.7000 | -41.7000 |
| mugrow | 24h | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 24h | energy_screen_position_pct | 1 | -0.1000 | 0.1000 | 47.9000 | -47.8000 |
| mugrow | 24h | led_activation_pct | 1 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 24h | roof_leeward_opening_pct | 1 | -31.5969 | 31.5969 | 24.0000 | +7.5969 |
| mugrow | 24h | roof_windward_opening_pct | 1 | -16.1969 | 16.1969 | 22.5000 | -6.3031 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes currently cover 3 of 6 teams: agrifusion, ideas, mugrow. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- 本报告未建立日夜、动作分层、未触碰最终测试集、隔间留出或同化运行结论。

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261001_r8.json`
