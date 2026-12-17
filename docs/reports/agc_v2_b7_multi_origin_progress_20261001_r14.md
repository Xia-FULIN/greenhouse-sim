# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T04:32:35.645653+00:00`
- 已完成起点：`15/24`
- 已覆盖团队：`agrifusion, ideas, mugrow, reference`（共 4/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3, ideas/origin_4, mugrow/origin_1, mugrow/origin_2, mugrow/origin_3, mugrow/origin_4, reference/origin_1, reference/origin_2, reference/origin_3`
- 运行指纹：`2c4c7c7608c90be40fe2c7b98b2f6e2c8adfe642406369fb73fd2a6a4de7a135`
- 检查点 SHA-256：`d9e2eb4ae315bd84c6c375da65faa3ceda3f1461f9b9a81a74d9f167b2f958f1`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 15 | -91.5747 | 91.5747 | 24.5333 | +67.0414 |
| 5m | par_umol_m2_s | 15 | -102.2000 | 102.2000 | 8.0667 | +94.1334 |
| 5m | relative_humidity_pct | 15 | -1.3507 | 3.5964 | 1.1333 | +2.4631 |
| 5m | temperature_c | 15 | -1.4717 | 1.7625 | 0.1667 | +1.5958 |
| 30m | co2_ppm | 15 | -212.8789 | 212.8789 | 49.3333 | +163.5456 |
| 30m | par_umol_m2_s | 15 | -84.4399 | 84.4399 | 17.0667 | +67.3732 |
| 30m | relative_humidity_pct | 15 | -12.6263 | 14.2001 | 1.5667 | +12.6334 |
| 30m | temperature_c | 15 | -1.7262 | 1.9572 | 0.2267 | +1.7305 |
| 60m | co2_ppm | 15 | -240.6069 | 240.6069 | 61.8667 | +178.7402 |
| 60m | par_umol_m2_s | 15 | -55.7151 | 55.7151 | 58.8667 | -3.1516 |
| 60m | relative_humidity_pct | 15 | -19.7446 | 19.7446 | 2.3467 | +17.3980 |
| 60m | temperature_c | 15 | -0.9026 | 1.3008 | 0.7133 | +0.5875 |
| 6h | co2_ppm | 15 | -31.8327 | 105.5150 | 189.1333 | -83.6183 |
| 6h | par_umol_m2_s | 15 | -2.5333 | 2.5333 | 101.1333 | -98.6000 |
| 6h | relative_humidity_pct | 15 | -25.3435 | 25.3435 | 7.6667 | +17.6768 |
| 6h | temperature_c | 15 | -0.0790 | 0.5426 | 3.5400 | -2.9974 |
| 24h | co2_ppm | 15 | -276.4108 | 276.4108 | 59.8667 | +216.5441 |
| 24h | par_umol_m2_s | 15 | -81.2327 | 81.2327 | 29.6667 | +51.5661 |
| 24h | relative_humidity_pct | 15 | -25.5173 | 25.5173 | 5.7133 | +19.8040 |
| 24h | temperature_c | 15 | -1.2010 | 1.3347 | 1.3400 | -0.0053 |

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
| mugrow | 5m | co2_ppm | 4 | -64.9365 | 64.9365 | 39.5000 | +25.4365 |
| mugrow | 5m | par_umol_m2_s | 4 | -219.1341 | 219.1341 | 6.5000 | +212.6341 |
| mugrow | 5m | relative_humidity_pct | 4 | +1.7368 | 2.1200 | 1.2000 | +0.9200 |
| mugrow | 5m | temperature_c | 4 | -2.3473 | 2.3473 | 0.2250 | +2.1223 |
| mugrow | 30m | co2_ppm | 4 | -154.4479 | 154.4479 | 90.0000 | +64.4479 |
| mugrow | 30m | par_umol_m2_s | 4 | -211.3978 | 211.3978 | 6.5000 | +204.8978 |
| mugrow | 30m | relative_humidity_pct | 4 | -7.8504 | 12.0112 | 2.6250 | +9.3862 |
| mugrow | 30m | temperature_c | 4 | -2.7914 | 2.7914 | 0.2250 | +2.5664 |
| mugrow | 60m | co2_ppm | 4 | -164.0548 | 164.0548 | 63.7500 | +100.3048 |
| mugrow | 60m | par_umol_m2_s | 4 | -153.1362 | 153.1362 | 62.7500 | +90.3862 |
| mugrow | 60m | relative_humidity_pct | 4 | -15.5264 | 15.5264 | 5.3000 | +10.2264 |
| mugrow | 60m | temperature_c | 4 | -1.4821 | 1.4821 | 1.4750 | +0.0071 |
| mugrow | 6h | co2_ppm | 4 | -0.7719 | 79.5770 | 48.2500 | +31.3270 |
| mugrow | 6h | par_umol_m2_s | 4 | -7.0000 | 7.0000 | 211.7500 | -204.7500 |
| mugrow | 6h | relative_humidity_pct | 4 | -13.9285 | 13.9285 | 8.1000 | +5.8285 |
| mugrow | 6h | temperature_c | 4 | -0.7074 | 0.9875 | 3.6250 | -2.6375 |
| mugrow | 24h | co2_ppm | 4 | -177.7262 | 177.7262 | 61.2500 | +116.4762 |
| mugrow | 24h | par_umol_m2_s | 4 | -208.0539 | 208.0539 | 32.7500 | +175.3039 |
| mugrow | 24h | relative_humidity_pct | 4 | -15.8753 | 15.8753 | 4.2000 | +11.6753 |
| mugrow | 24h | temperature_c | 4 | -1.8728 | 1.8728 | 1.4750 | +0.3978 |
| reference | 5m | co2_ppm | 3 | -22.4370 | 22.4370 | 14.3333 | +8.1036 |
| reference | 5m | par_umol_m2_s | 3 | -55.4758 | 55.4758 | 11.3333 | +44.1425 |
| reference | 5m | relative_humidity_pct | 3 | -3.8019 | 5.7372 | 0.8333 | +4.9039 |
| reference | 5m | temperature_c | 3 | +0.5349 | 0.9190 | 0.1333 | +0.7856 |
| reference | 30m | co2_ppm | 3 | -196.6441 | 196.6441 | 75.6667 | +120.9774 |
| reference | 30m | par_umol_m2_s | 3 | -50.1652 | 50.1652 | 54.0000 | -3.8348 |
| reference | 30m | relative_humidity_pct | 3 | -15.0553 | 15.0553 | 1.7667 | +13.2886 |
| reference | 30m | temperature_c | 3 | +0.4359 | 0.7189 | 0.2000 | +0.5189 |
| reference | 60m | co2_ppm | 3 | -337.3197 | 337.3197 | 151.3333 | +185.9864 |
| reference | 60m | par_umol_m2_s | 3 | -22.8568 | 22.8568 | 51.3333 | -28.4766 |
| reference | 60m | relative_humidity_pct | 3 | -20.6188 | 20.6188 | 0.9333 | +19.6854 |
| reference | 60m | temperature_c | 3 | -0.6102 | 1.5616 | 0.7000 | +0.8616 |
| reference | 6h | co2_ppm | 3 | -144.4652 | 144.4652 | 288.0000 | -143.5348 |
| reference | 6h | par_umol_m2_s | 3 | -3.3333 | 3.3333 | 60.6667 | -57.3333 |
| reference | 6h | relative_humidity_pct | 3 | -30.0426 | 30.0426 | 1.7667 | +28.2759 |
| reference | 6h | temperature_c | 3 | +0.5003 | 0.6475 | 2.5667 | -1.9192 |
| reference | 24h | co2_ppm | 3 | -354.8903 | 354.8903 | 97.0000 | +257.8903 |
| reference | 24h | par_umol_m2_s | 3 | -27.4783 | 27.4783 | 28.3333 | -0.8550 |
| reference | 24h | relative_humidity_pct | 3 | -29.4343 | 29.4343 | 4.5667 | +24.8676 |
| reference | 24h | temperature_c | 3 | -0.4515 | 1.1196 | 1.6667 | -0.5471 |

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
| mugrow | 5m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 5m | energy_screen_position_pct | 4 | +0.0500 | 0.0500 | 0.0000 | +0.0500 |
| mugrow | 5m | led_activation_pct | 4 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 5m | roof_leeward_opening_pct | 4 | +1.5000 | 4.5000 | 0.0000 | +4.5000 |
| mugrow | 5m | roof_windward_opening_pct | 4 | +1.5000 | 4.5000 | 0.0000 | +4.5000 |
| mugrow | 30m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 30m | energy_screen_position_pct | 4 | +0.1000 | 0.1000 | 0.7000 | -0.6000 |
| mugrow | 30m | led_activation_pct | 4 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 30m | roof_leeward_opening_pct | 4 | +0.0250 | 8.9750 | 4.5250 | +4.4500 |
| mugrow | 30m | roof_windward_opening_pct | 4 | +0.3750 | 8.6250 | 4.8750 | +3.7500 |
| mugrow | 60m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 60m | energy_screen_position_pct | 4 | +0.0750 | 0.0750 | 1.7250 | -1.6500 |
| mugrow | 60m | led_activation_pct | 4 | -75.0000 | 75.0000 | 25.0000 | +50.0000 |
| mugrow | 60m | roof_leeward_opening_pct | 4 | -16.5500 | 16.5500 | 3.4000 | +13.1500 |
| mugrow | 60m | roof_windward_opening_pct | 4 | -9.1750 | 9.1750 | 4.1000 | +5.0750 |
| mugrow | 6h | blackout_screen_position_pct | 4 | +0.1000 | 0.1000 | 99.7000 | -99.6000 |
| mugrow | 6h | energy_screen_position_pct | 4 | -0.1000 | 0.1000 | 62.3500 | -62.2500 |
| mugrow | 6h | led_activation_pct | 4 | +0.0000 | 0.0000 | 100.0000 | -100.0000 |
| mugrow | 6h | roof_leeward_opening_pct | 4 | -13.9750 | 13.9750 | 5.8250 | +8.1500 |
| mugrow | 6h | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 10.4250 | -10.4250 |
| mugrow | 24h | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 24h | energy_screen_position_pct | 4 | -8.1750 | 8.3250 | 23.1250 | -14.8000 |
| mugrow | 24h | led_activation_pct | 4 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 24h | roof_leeward_opening_pct | 4 | -7.6041 | 8.1943 | 6.0000 | +2.1943 |
| mugrow | 24h | roof_windward_opening_pct | 4 | -3.7541 | 4.3443 | 5.6250 | -1.2807 |
| reference | 5m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| reference | 5m | energy_screen_position_pct | 3 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| reference | 5m | led_activation_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| reference | 5m | roof_leeward_opening_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| reference | 5m | roof_windward_opening_pct | 3 | -0.7333 | 0.7333 | 0.0000 | +0.7333 |
| reference | 30m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| reference | 30m | energy_screen_position_pct | 3 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| reference | 30m | led_activation_pct | 3 | +0.0000 | 0.0000 | 22.5000 | -22.5000 |
| reference | 30m | roof_leeward_opening_pct | 3 | -1.0333 | 1.0333 | 1.0333 | +0.0000 |
| reference | 30m | roof_windward_opening_pct | 3 | -0.5333 | 0.5333 | 0.2000 | +0.3333 |
| reference | 60m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| reference | 60m | energy_screen_position_pct | 3 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| reference | 60m | led_activation_pct | 3 | +0.0000 | 0.0000 | 12.5000 | -12.5000 |
| reference | 60m | roof_leeward_opening_pct | 3 | +2.3000 | 5.5667 | 1.6333 | +3.9333 |
| reference | 60m | roof_windward_opening_pct | 3 | -0.3000 | 0.3000 | 0.4333 | -0.1333 |
| reference | 6h | blackout_screen_position_pct | 3 | +0.1000 | 0.1000 | 99.7000 | -99.6000 |
| reference | 6h | energy_screen_position_pct | 3 | -18.6667 | 18.8000 | 65.9000 | -47.1000 |
| reference | 6h | led_activation_pct | 3 | +2.5000 | 2.5000 | 22.5000 | -20.0000 |
| reference | 6h | roof_leeward_opening_pct | 3 | -0.5000 | 1.3000 | 2.9000 | -1.6000 |
| reference | 6h | roof_windward_opening_pct | 3 | +0.0000 | 0.0000 | 0.7333 | -0.7333 |
| reference | 24h | blackout_screen_position_pct | 3 | -19.5000 | 19.5000 | 19.3000 | +0.2000 |
| reference | 24h | energy_screen_position_pct | 3 | +1.9000 | 2.0333 | 0.0000 | +2.0333 |
| reference | 24h | led_activation_pct | 3 | +0.0000 | 0.0000 | 12.5000 | -12.5000 |
| reference | 24h | roof_leeward_opening_pct | 3 | +4.8000 | 4.8000 | 4.1000 | +0.7000 |
| reference | 24h | roof_windward_opening_pct | 3 | +4.6501 | 4.6501 | 0.9667 | +3.6835 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes currently cover 4 of 6 teams: agrifusion, ideas, mugrow, reference. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- 本报告未建立日夜、动作分层、未触碰最终测试集、隔间留出或同化运行结论。

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261001_r14.json`
