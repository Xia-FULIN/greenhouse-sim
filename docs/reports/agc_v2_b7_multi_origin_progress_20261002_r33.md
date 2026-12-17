# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T18:18:46.718384+00:00`
- 已完成起点：`11/24`
- 已覆盖团队：`agrifusion, ideas, mugrow`（共 3/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3, ideas/origin_4, mugrow/origin_1, mugrow/origin_2, mugrow/origin_3`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`1c9b711eb7d2956dbe6ebc36bd6d4a5e3857658e843c6966e8284df3746be694`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 11 | -117.0106 | 117.0106 | 27.5455 | +89.4652 |
| 5m | par_umol_m2_s | 11 | -106.2897 | 106.2897 | 7.8182 | +98.4715 |
| 5m | relative_humidity_pct | 11 | -0.9611 | 3.1834 | 1.2818 | +1.9016 |
| 5m | temperature_c | 11 | -2.1415 | 2.1415 | 0.1909 | +1.9506 |
| 30m | co2_ppm | 11 | -224.7849 | 224.7849 | 41.4545 | +183.3304 |
| 30m | par_umol_m2_s | 11 | -83.5242 | 83.5242 | 8.4545 | +75.0697 |
| 30m | relative_humidity_pct | 11 | -13.8697 | 14.5028 | 1.5545 | +12.9483 |
| 30m | temperature_c | 11 | -2.2004 | 2.2004 | 0.2455 | +1.9550 |
| 60m | co2_ppm | 11 | -217.0870 | 217.0870 | 39.0000 | +178.0870 |
| 60m | par_umol_m2_s | 11 | -68.9738 | 68.9738 | 48.9091 | +20.0647 |
| 60m | relative_humidity_pct | 11 | -19.4018 | 19.4018 | 2.5818 | +16.8200 |
| 60m | temperature_c | 11 | -0.9937 | 1.2900 | 0.6545 | +0.6355 |
| 6h | co2_ppm | 11 | -14.4478 | 94.1697 | 176.0000 | -81.8303 |
| 6h | par_umol_m2_s | 11 | -2.0000 | 2.0000 | 103.7273 | -101.7273 |
| 6h | relative_humidity_pct | 11 | -25.6967 | 25.6967 | 9.7182 | +15.9785 |
| 6h | temperature_c | 11 | -0.0670 | 0.3994 | 4.0455 | -3.6461 |
| 24h | co2_ppm | 11 | -263.4261 | 263.4261 | 54.9091 | +208.5170 |
| 24h | par_umol_m2_s | 11 | -84.8038 | 84.8038 | 31.6364 | +53.1674 |
| 24h | relative_humidity_pct | 11 | -29.1422 | 29.1422 | 6.5273 | +22.6149 |
| 24h | temperature_c | 11 | -1.2470 | 1.2665 | 1.1273 | +0.1392 |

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
| mugrow | 5m | co2_ppm | 3 | -80.1841 | 80.1841 | 45.3333 | +34.8507 |
| mugrow | 5m | par_umol_m2_s | 3 | -226.3834 | 226.3834 | 8.3333 | +218.0500 |
| mugrow | 5m | relative_humidity_pct | 3 | +1.7433 | 2.2543 | 1.4667 | +0.7876 |
| mugrow | 5m | temperature_c | 3 | -3.0888 | 3.0888 | 0.3000 | +2.7888 |
| mugrow | 30m | co2_ppm | 3 | -162.3902 | 162.3902 | 101.0000 | +61.3902 |
| mugrow | 30m | par_umol_m2_s | 3 | -216.0850 | 216.0850 | 8.3333 | +207.7517 |
| mugrow | 30m | relative_humidity_pct | 3 | -13.2411 | 13.2411 | 3.1333 | +10.1077 |
| mugrow | 30m | temperature_c | 3 | -2.7289 | 2.7289 | 0.2667 | +2.4622 |
| mugrow | 60m | co2_ppm | 3 | -149.0172 | 149.0172 | 70.0000 | +79.0172 |
| mugrow | 60m | par_umol_m2_s | 3 | -201.3670 | 201.3670 | 20.0000 | +181.3670 |
| mugrow | 60m | relative_humidity_pct | 3 | -13.7745 | 13.7745 | 5.7333 | +8.0412 |
| mugrow | 60m | temperature_c | 3 | -1.7582 | 1.7582 | 1.5000 | +0.2582 |
| mugrow | 6h | co2_ppm | 3 | -26.0178 | 81.4600 | 52.0000 | +29.4600 |
| mugrow | 6h | par_umol_m2_s | 3 | -7.3333 | 7.3333 | 217.6667 | -210.3333 |
| mugrow | 6h | relative_humidity_pct | 3 | -16.4409 | 16.4409 | 9.8667 | +6.5743 |
| mugrow | 6h | temperature_c | 3 | -0.3223 | 0.6957 | 4.5333 | -3.8377 |
| mugrow | 24h | co2_ppm | 3 | -174.2150 | 174.2150 | 80.6667 | +93.5483 |
| mugrow | 24h | par_umol_m2_s | 3 | -209.6228 | 209.6228 | 39.6667 | +169.9561 |
| mugrow | 24h | relative_humidity_pct | 3 | -16.7067 | 16.7067 | 5.5333 | +11.1734 |
| mugrow | 24h | temperature_c | 3 | -2.9204 | 2.9204 | 1.0667 | +1.8537 |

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
| mugrow | 5m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 5m | energy_screen_position_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| mugrow | 5m | led_activation_pct | 3 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 5m | roof_leeward_opening_pct | 3 | +2.0000 | 6.0000 | 0.0000 | +6.0000 |
| mugrow | 5m | roof_windward_opening_pct | 3 | +3.7667 | 4.2333 | 1.7667 | +2.4667 |
| mugrow | 30m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 30m | energy_screen_position_pct | 3 | +0.0667 | 0.0667 | 0.9333 | -0.8667 |
| mugrow | 30m | led_activation_pct | 3 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 30m | roof_leeward_opening_pct | 3 | -3.9667 | 7.9667 | 6.0333 | +1.9333 |
| mugrow | 30m | roof_windward_opening_pct | 3 | -3.5000 | 7.5000 | 6.5000 | +1.0000 |
| mugrow | 60m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 60m | energy_screen_position_pct | 3 | +0.0333 | 0.0333 | 2.3000 | -2.2667 |
| mugrow | 60m | led_activation_pct | 3 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 60m | roof_leeward_opening_pct | 3 | -22.0667 | 22.0667 | 4.5333 | +17.5333 |
| mugrow | 60m | roof_windward_opening_pct | 3 | -12.2333 | 12.2333 | 5.4667 | +6.7667 |
| mugrow | 6h | blackout_screen_position_pct | 3 | +0.1000 | 0.1000 | 99.7000 | -99.6000 |
| mugrow | 6h | energy_screen_position_pct | 3 | -0.1000 | 0.1000 | 53.2333 | -53.1333 |
| mugrow | 6h | led_activation_pct | 3 | +0.0000 | 0.0000 | 100.0000 | -100.0000 |
| mugrow | 6h | roof_leeward_opening_pct | 3 | -19.1333 | 19.1333 | 8.2667 | +10.8667 |
| mugrow | 6h | roof_windward_opening_pct | 3 | +0.0000 | 0.0000 | 13.9000 | -13.9000 |
| mugrow | 24h | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 24h | energy_screen_position_pct | 3 | -10.9333 | 11.0667 | 26.8667 | -15.8000 |
| mugrow | 24h | led_activation_pct | 3 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 24h | roof_leeward_opening_pct | 3 | -7.1364 | 12.9306 | 8.0000 | +4.9306 |
| mugrow | 24h | roof_windward_opening_pct | 3 | -2.0031 | 7.7972 | 7.5000 | +0.2972 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 8 | 133.2218 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 8 | 126.6123 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 8 | 3.6110 |
| 5m | candidate_action_change | changed | temperature_c | 8 | 2.5546 |
| 5m | candidate_action_change | unchanged | co2_ppm | 3 | 73.7808 |
| 5m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 52.0962 |
| 5m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 2.0431 |
| 5m | candidate_action_change | unchanged | temperature_c | 3 | 1.0401 |
| 5m | observed_action_change | changed | co2_ppm | 5 | 125.4371 |
| 5m | observed_action_change | changed | par_umol_m2_s | 5 | 82.5988 |
| 5m | observed_action_change | changed | relative_humidity_pct | 5 | 3.6863 |
| 5m | observed_action_change | changed | temperature_c | 5 | 2.4675 |
| 5m | observed_action_change | unchanged | co2_ppm | 6 | 109.9885 |
| 5m | observed_action_change | unchanged | par_umol_m2_s | 6 | 126.0321 |
| 5m | observed_action_change | unchanged | relative_humidity_pct | 6 | 2.7643 |
| 5m | observed_action_change | unchanged | temperature_c | 6 | 1.8699 |
| 5m | solar_regime | sunlit | co2_ppm | 11 | 117.0106 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 11 | 106.2897 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 11 | 3.1834 |
| 5m | solar_regime | sunlit | temperature_c | 11 | 2.1415 |
| 30m | candidate_action_change | changed | co2_ppm | 8 | 228.7025 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 8 | 101.0133 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 8 | 14.4254 |
| 30m | candidate_action_change | changed | temperature_c | 8 | 2.4396 |
| 30m | candidate_action_change | unchanged | co2_ppm | 3 | 214.3378 |
| 30m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 36.8867 |
| 30m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 14.7094 |
| 30m | candidate_action_change | unchanged | temperature_c | 3 | 1.5625 |
| 30m | observed_action_change | changed | co2_ppm | 7 | 261.5459 |
| 30m | observed_action_change | changed | par_umol_m2_s | 7 | 90.6018 |
| 30m | observed_action_change | changed | relative_humidity_pct | 7 | 17.6821 |
| 30m | observed_action_change | changed | temperature_c | 7 | 2.4498 |
| 30m | observed_action_change | unchanged | co2_ppm | 4 | 160.4532 |
| 30m | observed_action_change | unchanged | par_umol_m2_s | 4 | 71.1385 |
| 30m | observed_action_change | unchanged | relative_humidity_pct | 4 | 8.9391 |
| 30m | observed_action_change | unchanged | temperature_c | 4 | 1.7640 |
| 30m | solar_regime | sunlit | co2_ppm | 11 | 224.7849 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 11 | 83.5242 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 11 | 14.5028 |
| 30m | solar_regime | sunlit | temperature_c | 11 | 2.2004 |
| 60m | candidate_action_change | changed | co2_ppm | 8 | 208.2445 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 8 | 88.6040 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 8 | 19.6799 |
| 60m | candidate_action_change | changed | temperature_c | 8 | 1.1372 |
| 60m | candidate_action_change | unchanged | co2_ppm | 3 | 240.6672 |
| 60m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 16.6266 |
| 60m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 18.6602 |
| 60m | candidate_action_change | unchanged | temperature_c | 3 | 1.6974 |
| 60m | observed_action_change | changed | co2_ppm | 9 | 215.1623 |
| 60m | observed_action_change | changed | par_umol_m2_s | 9 | 82.0115 |
| 60m | observed_action_change | changed | relative_humidity_pct | 9 | 20.6150 |
| 60m | observed_action_change | changed | temperature_c | 9 | 1.1572 |
| 60m | observed_action_change | unchanged | co2_ppm | 2 | 225.7485 |
| 60m | observed_action_change | unchanged | par_umol_m2_s | 2 | 10.3041 |
| 60m | observed_action_change | unchanged | relative_humidity_pct | 2 | 13.9425 |
| 60m | observed_action_change | unchanged | temperature_c | 2 | 1.8877 |
| 60m | solar_regime | low_or_dark | co2_ppm | 2 | 113.8732 |
| 60m | solar_regime | low_or_dark | par_umol_m2_s | 2 | 9.7870 |
| 60m | solar_regime | low_or_dark | relative_humidity_pct | 2 | 7.1031 |
| 60m | solar_regime | low_or_dark | temperature_c | 2 | 1.0264 |
| 60m | solar_regime | sunlit | co2_ppm | 9 | 240.0234 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 9 | 82.1264 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 9 | 22.1348 |
| 60m | solar_regime | sunlit | temperature_c | 9 | 1.3486 |
| 6h | candidate_action_change | changed | co2_ppm | 11 | 94.1697 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 11 | 2.0000 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 11 | 25.6967 |
| 6h | candidate_action_change | changed | temperature_c | 11 | 0.3994 |
| 6h | observed_action_change | changed | co2_ppm | 11 | 94.1697 |
| 6h | observed_action_change | changed | par_umol_m2_s | 11 | 2.0000 |
| 6h | observed_action_change | changed | relative_humidity_pct | 11 | 25.6967 |
| 6h | observed_action_change | changed | temperature_c | 11 | 0.3994 |
| 6h | solar_regime | low_or_dark | co2_ppm | 11 | 94.1697 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 11 | 2.0000 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 11 | 25.6967 |
| 6h | solar_regime | low_or_dark | temperature_c | 11 | 0.3994 |
| 24h | candidate_action_change | changed | co2_ppm | 11 | 263.4261 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 11 | 84.8038 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 11 | 29.1422 |
| 24h | candidate_action_change | changed | temperature_c | 11 | 1.2665 |
| 24h | observed_action_change | changed | co2_ppm | 11 | 263.4261 |
| 24h | observed_action_change | changed | par_umol_m2_s | 11 | 84.8038 |
| 24h | observed_action_change | changed | relative_humidity_pct | 11 | 29.1422 |
| 24h | observed_action_change | changed | temperature_c | 11 | 1.2665 |
| 24h | solar_regime | sunlit | co2_ppm | 11 | 263.4261 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 11 | 84.8038 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 11 | 29.1422 |
| 24h | solar_regime | sunlit | temperature_c | 11 | 1.2665 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes cover 3 of 6 teams: agrifusion, ideas, mugrow. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r33.json`
