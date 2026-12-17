# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T03:19:02.036286+00:00`
- 已完成起点：`10/24`
- 已覆盖团队：`agrifusion, ideas, mugrow`（共 3/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3, ideas/origin_4, mugrow/origin_1, mugrow/origin_2`
- 运行指纹：`2c4c7c7608c90be40fe2c7b98b2f6e2c8adfe642406369fb73fd2a6a4de7a135`
- 检查点 SHA-256：`fc4c66b723f6d400ada4a767494a573092f0359077315824c74163ca618938eb`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 10 | -123.1802 | 123.1802 | 29.3000 | +93.8802 |
| 5m | par_umol_m2_s | 10 | -94.1900 | 94.1900 | 8.2000 | +85.9900 |
| 5m | relative_humidity_pct | 10 | -1.2443 | 3.3147 | 1.1100 | +2.2047 |
| 5m | temperature_c | 10 | -2.0723 | 2.0723 | 0.1800 | +1.8923 |
| 30m | co2_ppm | 10 | -221.6630 | 221.6630 | 37.2000 | +184.4630 |
| 30m | par_umol_m2_s | 10 | -69.6392 | 69.6392 | 9.0000 | +60.6392 |
| 30m | relative_humidity_pct | 10 | -13.0122 | 13.7086 | 1.2800 | +12.4286 |
| 30m | temperature_c | 10 | -2.0952 | 2.0952 | 0.2500 | +1.8452 |
| 60m | co2_ppm | 10 | -209.8901 | 209.8901 | 33.5000 | +176.3901 |
| 60m | par_umol_m2_s | 10 | -55.4859 | 55.4859 | 51.6000 | +3.8859 |
| 60m | relative_humidity_pct | 10 | -19.6131 | 19.6131 | 2.0000 | +17.6131 |
| 60m | temperature_c | 10 | -0.7339 | 1.0459 | 0.5300 | +0.5159 |
| 6h | co2_ppm | 10 | -6.0866 | 101.7284 | 190.8000 | -89.0716 |
| 6h | par_umol_m2_s | 10 | -1.4000 | 1.4000 | 91.7000 | -90.3000 |
| 6h | relative_humidity_pct | 10 | -26.9203 | 26.9203 | 10.6900 | +16.2303 |
| 6h | temperature_c | 10 | +0.0244 | 0.3266 | 3.8800 | -3.5534 |
| 24h | co2_ppm | 10 | -249.4240 | 249.4240 | 42.3000 | +207.1240 |
| 24h | par_umol_m2_s | 10 | -71.0833 | 71.0833 | 32.7000 | +38.3833 |
| 24h | relative_humidity_pct | 10 | -24.8685 | 24.8685 | 7.1000 | +17.7685 |
| 24h | temperature_c | 10 | -1.0513 | 1.0513 | 1.2100 | -0.1587 |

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
| mugrow | 5m | co2_ppm | 2 | -92.6186 | 92.6186 | 63.0000 | +29.6186 |
| mugrow | 5m | par_umol_m2_s | 2 | -225.9315 | 225.9315 | 10.5000 | +215.4315 |
| mugrow | 5m | relative_humidity_pct | 2 | +1.6797 | 2.4461 | 0.7000 | +1.7461 |
| mugrow | 5m | temperature_c | 2 | -3.2163 | 3.2163 | 0.3000 | +2.9163 |
| mugrow | 30m | co2_ppm | 2 | -115.5849 | 115.5849 | 109.5000 | +6.0849 |
| mugrow | 30m | par_umol_m2_s | 2 | -212.9403 | 212.9403 | 11.0000 | +201.9403 |
| mugrow | 30m | relative_humidity_pct | 2 | -8.6473 | 8.6473 | 2.5500 | +6.0973 |
| mugrow | 30m | temperature_c | 2 | -2.4585 | 2.4585 | 0.3000 | +2.1585 |
| mugrow | 60m | co2_ppm | 2 | -78.9881 | 78.9881 | 58.0000 | +20.9881 |
| mugrow | 60m | par_umol_m2_s | 2 | -200.1243 | 200.1243 | 19.0000 | +181.1243 |
| mugrow | 60m | relative_humidity_pct | 2 | -11.9616 | 11.9616 | 4.4000 | +7.5616 |
| mugrow | 60m | temperature_c | 2 | -0.7799 | 0.7799 | 1.3000 | -0.5201 |
| mugrow | 6h | co2_ppm | 2 | -9.9295 | 93.1309 | 64.0000 | +29.1309 |
| mugrow | 6h | par_umol_m2_s | 2 | -7.0000 | 7.0000 | 214.5000 | -207.5000 |
| mugrow | 6h | relative_humidity_pct | 2 | -17.4464 | 17.4464 | 14.8000 | +2.6464 |
| mugrow | 6h | temperature_c | 2 | +0.0505 | 0.5097 | 3.9500 | -3.4403 |
| mugrow | 24h | co2_ppm | 2 | -61.8272 | 61.8272 | 30.5000 | +31.3272 |
| mugrow | 24h | par_umol_m2_s | 2 | -203.4960 | 203.4960 | 49.0000 | +154.4960 |
| mugrow | 24h | relative_humidity_pct | 2 | -8.8645 | 8.8645 | 7.9000 | +0.9645 |
| mugrow | 24h | temperature_c | 2 | -0.6714 | 0.6714 | 1.4500 | -0.7786 |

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
| mugrow | 5m | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 5m | energy_screen_position_pct | 2 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| mugrow | 5m | led_activation_pct | 2 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 5m | roof_leeward_opening_pct | 2 | -0.0000 | 6.0000 | 0.0000 | +6.0000 |
| mugrow | 5m | roof_windward_opening_pct | 2 | -0.0000 | 6.0000 | 0.0000 | +6.0000 |
| mugrow | 30m | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 30m | energy_screen_position_pct | 2 | +0.0500 | 0.0500 | 0.4500 | -0.4000 |
| mugrow | 30m | led_activation_pct | 2 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 30m | roof_leeward_opening_pct | 2 | -8.9500 | 8.9500 | 9.0500 | -0.1000 |
| mugrow | 30m | roof_windward_opening_pct | 2 | -8.2500 | 8.2500 | 9.7500 | -1.5000 |
| mugrow | 60m | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 60m | energy_screen_position_pct | 2 | +0.0000 | 0.0000 | 2.0000 | -2.0000 |
| mugrow | 60m | led_activation_pct | 2 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 60m | roof_leeward_opening_pct | 2 | -33.0000 | 33.0000 | 3.7000 | +29.3000 |
| mugrow | 60m | roof_windward_opening_pct | 2 | -18.2500 | 18.2500 | 5.1000 | +13.1500 |
| mugrow | 6h | blackout_screen_position_pct | 2 | +0.1000 | 0.1000 | 99.7000 | -99.6000 |
| mugrow | 6h | energy_screen_position_pct | 2 | -0.1000 | 0.1000 | 47.9000 | -47.8000 |
| mugrow | 6h | led_activation_pct | 2 | +0.0000 | 0.0000 | 100.0000 | -100.0000 |
| mugrow | 6h | roof_leeward_opening_pct | 2 | -27.9500 | 27.9500 | 11.6500 | +16.3000 |
| mugrow | 6h | roof_windward_opening_pct | 2 | +0.0000 | 0.0000 | 20.8500 | -20.8500 |
| mugrow | 24h | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 24h | energy_screen_position_pct | 2 | +0.0500 | 0.1500 | 28.8500 | -28.7000 |
| mugrow | 24h | led_activation_pct | 2 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 24h | roof_leeward_opening_pct | 2 | -15.7984 | 15.7984 | 12.0000 | +3.7984 |
| mugrow | 24h | roof_windward_opening_pct | 2 | -8.0984 | 8.0984 | 11.2500 | -3.1516 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes currently cover 3 of 6 teams: agrifusion, ideas, mugrow. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- 本报告未建立日夜、动作分层、未触碰最终测试集、隔间留出或同化运行结论。

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261001_r9.json`
