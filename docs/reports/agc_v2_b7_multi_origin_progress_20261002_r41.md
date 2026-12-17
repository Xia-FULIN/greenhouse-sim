# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T19:13:03.419901+00:00`
- 已完成起点：`16/24`
- 已覆盖团队：`agrifusion, ideas, mugrow, reference`（共 4/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3, ideas/origin_4, mugrow/origin_1, mugrow/origin_2, mugrow/origin_3, mugrow/origin_4, reference/origin_1, reference/origin_2, reference/origin_3, reference/origin_4`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`c155d92f116f1cf44ab39a3aa60180354d5087329f5ef6beb25e36b2677d7593`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 16 | -85.3870 | 86.3155 | 23.4375 | +62.8780 |
| 5m | par_umol_m2_s | 16 | -97.6624 | 97.6624 | 7.6875 | +89.9749 |
| 5m | relative_humidity_pct | 16 | -2.0797 | 4.1851 | 1.0750 | +3.1101 |
| 5m | temperature_c | 16 | -1.2038 | 1.8282 | 0.1563 | +1.6719 |
| 30m | co2_ppm | 16 | -213.5107 | 213.5107 | 49.6250 | +163.8857 |
| 30m | par_umol_m2_s | 16 | -80.8220 | 80.8220 | 16.0625 | +64.7595 |
| 30m | relative_humidity_pct | 16 | -13.4140 | 14.8894 | 1.6250 | +13.2644 |
| 30m | temperature_c | 16 | -1.4790 | 1.9671 | 0.2437 | +1.7233 |
| 60m | co2_ppm | 16 | -243.1615 | 243.1615 | 58.5625 | +184.5990 |
| 60m | par_umol_m2_s | 16 | -52.3260 | 52.3260 | 65.3125 | -12.9865 |
| 60m | relative_humidity_pct | 16 | -19.2334 | 19.2334 | 2.3312 | +16.9022 |
| 60m | temperature_c | 16 | -0.9243 | 1.3164 | 0.6750 | +0.6414 |
| 6h | co2_ppm | 16 | -48.2084 | 112.3183 | 195.7500 | -83.4317 |
| 6h | par_umol_m2_s | 16 | -3.2500 | 3.2500 | 95.7500 | -92.5000 |
| 6h | relative_humidity_pct | 16 | -25.4898 | 25.4898 | 7.4562 | +18.0336 |
| 6h | temperature_c | 16 | +0.0790 | 0.6605 | 3.4250 | -2.7645 |
| 24h | co2_ppm | 16 | -298.9684 | 298.9684 | 57.0625 | +241.9059 |
| 24h | par_umol_m2_s | 16 | -78.5421 | 78.5421 | 29.3750 | +49.1671 |
| 24h | relative_humidity_pct | 16 | -29.7109 | 29.7109 | 5.3688 | +24.3421 |
| 24h | temperature_c | 16 | -0.8685 | 1.4600 | 1.3188 | +0.1412 |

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
| mugrow | 5m | co2_ppm | 4 | -64.9365 | 64.9365 | 39.5000 | +25.4365 |
| mugrow | 5m | par_umol_m2_s | 4 | -219.1341 | 219.1341 | 6.5000 | +212.6341 |
| mugrow | 5m | relative_humidity_pct | 4 | +1.7368 | 2.1200 | 1.2000 | +0.9200 |
| mugrow | 5m | temperature_c | 4 | -2.3473 | 2.3473 | 0.2250 | +2.1223 |
| mugrow | 30m | co2_ppm | 4 | -154.4479 | 154.4479 | 90.0000 | +64.4479 |
| mugrow | 30m | par_umol_m2_s | 4 | -211.3978 | 211.3978 | 6.5000 | +204.8978 |
| mugrow | 30m | relative_humidity_pct | 4 | -7.8504 | 12.0112 | 2.6250 | +9.3862 |
| mugrow | 30m | temperature_c | 4 | -2.7914 | 2.7914 | 0.2250 | +2.5664 |
| mugrow | 60m | co2_ppm | 4 | -164.0979 | 164.0979 | 63.7500 | +100.3479 |
| mugrow | 60m | par_umol_m2_s | 4 | -153.1362 | 153.1362 | 62.7500 | +90.3862 |
| mugrow | 60m | relative_humidity_pct | 4 | -15.5675 | 15.5675 | 5.3000 | +10.2675 |
| mugrow | 60m | temperature_c | 4 | -1.4658 | 1.4658 | 1.4750 | -0.0092 |
| mugrow | 6h | co2_ppm | 4 | -0.9112 | 79.6972 | 48.2500 | +31.4472 |
| mugrow | 6h | par_umol_m2_s | 4 | -7.0000 | 7.0000 | 211.7500 | -204.7500 |
| mugrow | 6h | relative_humidity_pct | 4 | -13.9294 | 13.9294 | 8.1000 | +5.8294 |
| mugrow | 6h | temperature_c | 4 | -0.7075 | 0.9876 | 3.6250 | -2.6374 |
| mugrow | 24h | co2_ppm | 4 | -180.4801 | 180.4801 | 61.2500 | +119.2301 |
| mugrow | 24h | par_umol_m2_s | 4 | -208.0526 | 208.0526 | 32.7500 | +175.3026 |
| mugrow | 24h | relative_humidity_pct | 4 | -13.5759 | 13.5759 | 4.2000 | +9.3759 |
| mugrow | 24h | temperature_c | 4 | -2.8115 | 2.8115 | 1.4750 | +1.3365 |
| reference | 5m | co2_ppm | 4 | -14.9705 | 18.6844 | 12.5000 | +6.1844 |
| reference | 5m | par_umol_m2_s | 4 | -49.0061 | 49.0061 | 9.0000 | +40.0061 |
| reference | 5m | relative_humidity_pct | 4 | -6.1052 | 7.5566 | 0.6750 | +6.8816 |
| reference | 5m | temperature_c | 4 | +1.1046 | 1.3926 | 0.1000 | +1.2926 |
| reference | 30m | co2_ppm | 4 | -203.2291 | 203.2291 | 70.2500 | +132.9791 |
| reference | 30m | par_umol_m2_s | 4 | -44.2622 | 44.2622 | 40.7500 | +3.5122 |
| reference | 30m | relative_humidity_pct | 4 | -17.5946 | 17.5946 | 1.9500 | +15.6446 |
| reference | 30m | temperature_c | 4 | +0.8798 | 1.0726 | 0.2750 | +0.7976 |
| reference | 60m | co2_ppm | 4 | -323.3218 | 323.3218 | 115.7500 | +207.5718 |
| reference | 60m | par_umol_m2_s | 4 | -17.5153 | 17.5153 | 79.0000 | -61.4847 |
| reference | 60m | relative_humidity_pct | 4 | -18.3422 | 18.3422 | 1.2250 | +17.1172 |
| reference | 60m | temperature_c | 4 | -0.8174 | 1.5709 | 0.5500 | +1.0209 |
| reference | 6h | co2_ppm | 4 | -171.7042 | 171.7042 | 289.7500 | -118.0458 |
| reference | 6h | par_umol_m2_s | 4 | -6.0000 | 6.0000 | 49.2500 | -43.2500 |
| reference | 6h | relative_humidity_pct | 4 | -29.6947 | 29.6947 | 2.4000 | +27.2947 |
| reference | 6h | temperature_c | 4 | +0.9660 | 1.0778 | 2.3500 | -1.2722 |
| reference | 24h | co2_ppm | 4 | -421.6331 | 421.6331 | 76.5000 | +345.1331 |
| reference | 24h | par_umol_m2_s | 4 | -30.1223 | 30.1223 | 27.5000 | +2.6223 |
| reference | 24h | relative_humidity_pct | 4 | -37.6568 | 37.6568 | 3.4750 | +34.1818 |
| reference | 24h | temperature_c | 4 | +0.5764 | 1.7360 | 1.5000 | +0.2360 |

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
| mugrow | 5m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 5m | energy_screen_position_pct | 4 | +0.0500 | 0.0500 | 0.0000 | +0.0500 |
| mugrow | 5m | led_activation_pct | 4 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 5m | roof_leeward_opening_pct | 4 | +1.5000 | 4.5000 | 0.0000 | +4.5000 |
| mugrow | 5m | roof_windward_opening_pct | 4 | +2.8250 | 3.1750 | 1.3250 | +1.8500 |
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
| mugrow | 6h | roof_leeward_opening_pct | 4 | -14.3500 | 14.3500 | 6.2000 | +8.1500 |
| mugrow | 6h | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 10.4250 | -10.4250 |
| mugrow | 24h | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 24h | energy_screen_position_pct | 4 | -8.1750 | 8.3250 | 23.1250 | -14.8000 |
| mugrow | 24h | led_activation_pct | 4 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 24h | roof_leeward_opening_pct | 4 | -5.3523 | 9.6979 | 6.0000 | +3.6979 |
| mugrow | 24h | roof_windward_opening_pct | 4 | -1.5023 | 5.8479 | 5.6250 | +0.2229 |
| reference | 5m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| reference | 5m | energy_screen_position_pct | 4 | -0.0250 | 0.1250 | 0.0000 | +0.1250 |
| reference | 5m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| reference | 5m | roof_leeward_opening_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| reference | 5m | roof_windward_opening_pct | 4 | -0.4250 | 0.4250 | 0.1250 | +0.3000 |
| reference | 30m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| reference | 30m | energy_screen_position_pct | 4 | -0.0250 | 0.1250 | 0.0000 | +0.1250 |
| reference | 30m | led_activation_pct | 4 | -1.8750 | 1.8750 | 18.7500 | -16.8750 |
| reference | 30m | roof_leeward_opening_pct | 4 | -5.0865 | 6.2135 | 5.6500 | +0.5635 |
| reference | 30m | roof_windward_opening_pct | 4 | -0.8865 | 2.0135 | 1.2000 | +0.8135 |
| reference | 60m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| reference | 60m | energy_screen_position_pct | 4 | -0.9000 | 0.9000 | 0.0000 | +0.9000 |
| reference | 60m | led_activation_pct | 4 | +0.0000 | 0.0000 | 28.1250 | -28.1250 |
| reference | 60m | roof_leeward_opening_pct | 4 | +1.9000 | 4.0000 | 1.0500 | +2.9500 |
| reference | 60m | roof_windward_opening_pct | 4 | -0.0750 | 0.0750 | 0.4750 | -0.4000 |
| reference | 6h | blackout_screen_position_pct | 4 | +0.1000 | 0.1000 | 99.7000 | -99.6000 |
| reference | 6h | energy_screen_position_pct | 4 | -13.9500 | 14.1500 | 49.4250 | -35.2750 |
| reference | 6h | led_activation_pct | 4 | +0.0000 | 0.0000 | 18.7500 | -18.7500 |
| reference | 6h | roof_leeward_opening_pct | 4 | -1.9500 | 1.9500 | 5.8000 | -3.8500 |
| reference | 6h | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 0.5500 | -0.5500 |
| reference | 24h | blackout_screen_position_pct | 4 | -14.4250 | 14.4250 | 14.2250 | +0.2000 |
| reference | 24h | energy_screen_position_pct | 4 | -9.2250 | 9.2250 | 35.5500 | -26.3250 |
| reference | 24h | led_activation_pct | 4 | +0.0000 | 0.0000 | 9.3750 | -9.3750 |
| reference | 24h | roof_leeward_opening_pct | 4 | +0.4885 | 2.7115 | 6.0250 | -3.3135 |
| reference | 24h | roof_windward_opening_pct | 4 | +2.1385 | 2.3385 | 2.4500 | -0.1115 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 11 | 104.0785 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 11 | 120.4415 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 11 | 4.0868 |
| 5m | candidate_action_change | changed | temperature_c | 11 | 2.0683 |
| 5m | candidate_action_change | unchanged | co2_ppm | 5 | 47.2368 |
| 5m | candidate_action_change | unchanged | par_umol_m2_s | 5 | 47.5483 |
| 5m | candidate_action_change | unchanged | relative_humidity_pct | 5 | 4.4013 |
| 5m | candidate_action_change | unchanged | temperature_c | 5 | 1.2999 |
| 5m | observed_action_change | changed | co2_ppm | 5 | 125.4371 |
| 5m | observed_action_change | changed | par_umol_m2_s | 5 | 82.5988 |
| 5m | observed_action_change | changed | relative_humidity_pct | 5 | 3.6863 |
| 5m | observed_action_change | changed | temperature_c | 5 | 2.4675 |
| 5m | observed_action_change | unchanged | co2_ppm | 11 | 68.5329 |
| 5m | observed_action_change | unchanged | par_umol_m2_s | 11 | 104.5094 |
| 5m | observed_action_change | unchanged | relative_humidity_pct | 11 | 4.4118 |
| 5m | observed_action_change | unchanged | temperature_c | 11 | 1.5376 |
| 5m | solar_regime | sunlit | co2_ppm | 16 | 86.3155 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 16 | 97.6624 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 16 | 4.1851 |
| 5m | solar_regime | sunlit | temperature_c | 16 | 1.8282 |
| 30m | candidate_action_change | changed | co2_ppm | 13 | 213.3198 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 13 | 90.9609 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 13 | 14.9310 |
| 30m | candidate_action_change | changed | temperature_c | 13 | 2.0605 |
| 30m | candidate_action_change | unchanged | co2_ppm | 3 | 214.3378 |
| 30m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 36.8867 |
| 30m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 14.7094 |
| 30m | candidate_action_change | unchanged | temperature_c | 3 | 1.5625 |
| 30m | observed_action_change | changed | co2_ppm | 9 | 240.8760 |
| 30m | observed_action_change | changed | par_umol_m2_s | 9 | 82.3251 |
| 30m | observed_action_change | changed | relative_humidity_pct | 9 | 16.1761 |
| 30m | observed_action_change | changed | temperature_c | 9 | 2.0211 |
| 30m | observed_action_change | unchanged | co2_ppm | 7 | 178.3268 |
| 30m | observed_action_change | unchanged | par_umol_m2_s | 7 | 78.8893 |
| 30m | observed_action_change | unchanged | relative_humidity_pct | 7 | 13.2351 |
| 30m | observed_action_change | unchanged | temperature_c | 7 | 1.8977 |
| 30m | solar_regime | sunlit | co2_ppm | 16 | 213.5107 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 16 | 80.8220 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 16 | 14.8894 |
| 30m | solar_regime | sunlit | temperature_c | 16 | 1.9671 |
| 60m | candidate_action_change | changed | co2_ppm | 13 | 243.7371 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 13 | 60.5644 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 13 | 19.3657 |
| 60m | candidate_action_change | changed | temperature_c | 13 | 1.2284 |
| 60m | candidate_action_change | unchanged | co2_ppm | 3 | 240.6672 |
| 60m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 16.6266 |
| 60m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 18.6602 |
| 60m | candidate_action_change | unchanged | temperature_c | 3 | 1.6974 |
| 60m | observed_action_change | changed | co2_ppm | 14 | 245.6491 |
| 60m | observed_action_change | changed | par_umol_m2_s | 14 | 58.3292 |
| 60m | observed_action_change | changed | relative_humidity_pct | 14 | 19.9893 |
| 60m | observed_action_change | changed | temperature_c | 14 | 1.2348 |
| 60m | observed_action_change | unchanged | co2_ppm | 2 | 225.7485 |
| 60m | observed_action_change | unchanged | par_umol_m2_s | 2 | 10.3041 |
| 60m | observed_action_change | unchanged | relative_humidity_pct | 2 | 13.9425 |
| 60m | observed_action_change | unchanged | temperature_c | 2 | 1.8877 |
| 60m | solar_regime | low_or_dark | co2_ppm | 4 | 180.2988 |
| 60m | solar_regime | low_or_dark | par_umol_m2_s | 4 | 7.3772 |
| 60m | solar_regime | low_or_dark | relative_humidity_pct | 4 | 11.6569 |
| 60m | solar_regime | low_or_dark | temperature_c | 4 | 1.0677 |
| 60m | solar_regime | sunlit | co2_ppm | 12 | 264.1158 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 12 | 67.3090 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 12 | 21.7590 |
| 60m | solar_regime | sunlit | temperature_c | 12 | 1.3993 |
| 6h | candidate_action_change | changed | co2_ppm | 16 | 112.3183 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 16 | 3.2500 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 16 | 25.4898 |
| 6h | candidate_action_change | changed | temperature_c | 16 | 0.6605 |
| 6h | observed_action_change | changed | co2_ppm | 16 | 112.3183 |
| 6h | observed_action_change | changed | par_umol_m2_s | 16 | 3.2500 |
| 6h | observed_action_change | changed | relative_humidity_pct | 16 | 25.4898 |
| 6h | observed_action_change | changed | temperature_c | 16 | 0.6605 |
| 6h | solar_regime | low_or_dark | co2_ppm | 16 | 112.3183 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 16 | 3.2500 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 16 | 25.4898 |
| 6h | solar_regime | low_or_dark | temperature_c | 16 | 0.6605 |
| 24h | candidate_action_change | changed | co2_ppm | 16 | 298.9684 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 16 | 78.5421 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 16 | 29.7109 |
| 24h | candidate_action_change | changed | temperature_c | 16 | 1.4600 |
| 24h | observed_action_change | changed | co2_ppm | 16 | 298.9684 |
| 24h | observed_action_change | changed | par_umol_m2_s | 16 | 78.5421 |
| 24h | observed_action_change | changed | relative_humidity_pct | 16 | 29.7109 |
| 24h | observed_action_change | changed | temperature_c | 16 | 1.4600 |
| 24h | solar_regime | sunlit | co2_ppm | 16 | 298.9684 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 16 | 78.5421 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 16 | 29.7109 |
| 24h | solar_regime | sunlit | temperature_c | 16 | 1.4600 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes cover 4 of 6 teams: agrifusion, ideas, mugrow, reference. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r41.json`
