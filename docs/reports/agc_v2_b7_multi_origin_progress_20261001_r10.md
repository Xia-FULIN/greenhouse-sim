# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T03:32:55.847306+00:00`
- 已完成起点：`11/24`
- 已覆盖团队：`agrifusion, ideas, mugrow`（共 3/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3, ideas/origin_4, mugrow/origin_1, mugrow/origin_2, mugrow/origin_3`
- 运行指纹：`2c4c7c7608c90be40fe2c7b98b2f6e2c8adfe642406369fb73fd2a6a4de7a135`
- 检查点 SHA-256：`63b646bd2e1d9d650866394b792e63d6837f3192b6c6d1ce41f9fb4109eff983`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 11 | -117.0106 | 117.0106 | 27.5455 | +89.4652 |
| 5m | par_umol_m2_s | 11 | -106.2897 | 106.2897 | 7.8182 | +98.4715 |
| 5m | relative_humidity_pct | 11 | -0.9611 | 3.1834 | 1.2818 | +1.9016 |
| 5m | temperature_c | 11 | -2.1415 | 2.1415 | 0.1909 | +1.9506 |
| 30m | co2_ppm | 11 | -224.7846 | 224.7846 | 41.4545 | +183.3300 |
| 30m | par_umol_m2_s | 11 | -83.5242 | 83.5242 | 8.4545 | +75.0697 |
| 30m | relative_humidity_pct | 11 | -13.8682 | 14.5013 | 1.5545 | +12.9468 |
| 30m | temperature_c | 11 | -2.2020 | 2.2020 | 0.2455 | +1.9565 |
| 60m | co2_ppm | 11 | -217.0731 | 217.0731 | 39.0000 | +178.0731 |
| 60m | par_umol_m2_s | 11 | -68.9738 | 68.9738 | 48.9091 | +20.0647 |
| 60m | relative_humidity_pct | 11 | -19.3970 | 19.3970 | 2.5818 | +16.8151 |
| 60m | temperature_c | 11 | -1.0108 | 1.2944 | 0.6545 | +0.6399 |
| 6h | co2_ppm | 11 | -10.7731 | 97.7201 | 176.0000 | -78.2799 |
| 6h | par_umol_m2_s | 11 | -2.0000 | 2.0000 | 103.7273 | -101.7273 |
| 6h | relative_humidity_pct | 11 | -25.7845 | 25.7845 | 9.7182 | +16.0663 |
| 6h | temperature_c | 11 | -0.0748 | 0.3939 | 4.0455 | -3.6516 |
| 24h | co2_ppm | 11 | -262.0155 | 262.0155 | 54.9091 | +207.1064 |
| 24h | par_umol_m2_s | 11 | -84.7923 | 84.7923 | 31.6364 | +53.1559 |
| 24h | relative_humidity_pct | 11 | -26.3597 | 26.3597 | 6.5273 | +19.8325 |
| 24h | temperature_c | 11 | -1.2911 | 1.2911 | 1.1273 | +0.1639 |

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
| mugrow | 5m | co2_ppm | 3 | -80.1841 | 80.1841 | 45.3333 | +34.8507 |
| mugrow | 5m | par_umol_m2_s | 3 | -226.3834 | 226.3834 | 8.3333 | +218.0500 |
| mugrow | 5m | relative_humidity_pct | 3 | +1.7433 | 2.2543 | 1.4667 | +0.7876 |
| mugrow | 5m | temperature_c | 3 | -3.0888 | 3.0888 | 0.3000 | +2.7888 |
| mugrow | 30m | co2_ppm | 3 | -162.3902 | 162.3902 | 101.0000 | +61.3902 |
| mugrow | 30m | par_umol_m2_s | 3 | -216.0850 | 216.0850 | 8.3333 | +207.7517 |
| mugrow | 30m | relative_humidity_pct | 3 | -13.2411 | 13.2411 | 3.1333 | +10.1077 |
| mugrow | 30m | temperature_c | 3 | -2.7289 | 2.7289 | 0.2667 | +2.4622 |
| mugrow | 60m | co2_ppm | 3 | -148.9598 | 148.9598 | 70.0000 | +78.9598 |
| mugrow | 60m | par_umol_m2_s | 3 | -201.3670 | 201.3670 | 20.0000 | +181.3670 |
| mugrow | 60m | relative_humidity_pct | 3 | -13.7197 | 13.7197 | 5.7333 | +7.9864 |
| mugrow | 60m | temperature_c | 3 | -1.7799 | 1.7799 | 1.5000 | +0.2799 |
| mugrow | 6h | co2_ppm | 3 | -25.8321 | 81.2997 | 52.0000 | +29.2997 |
| mugrow | 6h | par_umol_m2_s | 3 | -7.3333 | 7.3333 | 217.6667 | -210.3333 |
| mugrow | 6h | relative_humidity_pct | 3 | -16.4398 | 16.4398 | 9.8667 | +6.5731 |
| mugrow | 6h | temperature_c | 3 | -0.3221 | 0.6955 | 4.5333 | -3.8378 |
| mugrow | 24h | co2_ppm | 3 | -170.5283 | 170.5283 | 80.6667 | +89.8617 |
| mugrow | 24h | par_umol_m2_s | 3 | -209.6248 | 209.6248 | 39.6667 | +169.9581 |
| mugrow | 24h | relative_humidity_pct | 3 | -19.6671 | 19.6671 | 5.5333 | +14.1338 |
| mugrow | 24h | temperature_c | 3 | -1.6775 | 1.6775 | 1.0667 | +0.6108 |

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
| mugrow | 5m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 5m | energy_screen_position_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| mugrow | 5m | led_activation_pct | 3 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 5m | roof_leeward_opening_pct | 3 | +2.0000 | 6.0000 | 0.0000 | +6.0000 |
| mugrow | 5m | roof_windward_opening_pct | 3 | +2.0000 | 6.0000 | 0.0000 | +6.0000 |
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
| mugrow | 6h | roof_leeward_opening_pct | 3 | -18.6333 | 18.6333 | 7.7667 | +10.8667 |
| mugrow | 6h | roof_windward_opening_pct | 3 | +0.0000 | 0.0000 | 13.9000 | -13.9000 |
| mugrow | 24h | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 24h | energy_screen_position_pct | 3 | -10.9333 | 11.0667 | 26.8667 | -15.8000 |
| mugrow | 24h | led_activation_pct | 3 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 24h | roof_leeward_opening_pct | 3 | -10.1388 | 10.9258 | 8.0000 | +2.9258 |
| mugrow | 24h | roof_windward_opening_pct | 3 | -5.0055 | 5.7924 | 7.5000 | -1.7076 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes currently cover 3 of 6 teams: agrifusion, ideas, mugrow. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- 本报告未建立日夜、动作分层、未触碰最终测试集、隔间留出或同化运行结论。

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261001_r10.json`
