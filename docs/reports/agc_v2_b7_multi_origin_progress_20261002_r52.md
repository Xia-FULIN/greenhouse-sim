# B7 多起点自由运行结束结果摘要

> 24/24 episode 已结束；结果仍是回顾性条件筛查，不是 B7 预测验证、模型晋级或生产安全结论。

- 捕获时间（UTC）：`2026-10-02T06:07:02.714329+00:00`
- 已完成起点：`24/24`
- 已覆盖团队：`agrifusion, ideas, mugrow, reference, tomatonuts, trigger`（共 6/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3, ideas/origin_4, mugrow/origin_1, mugrow/origin_2, mugrow/origin_3, mugrow/origin_4, reference/origin_1, reference/origin_2, reference/origin_3, reference/origin_4, tomatonuts/origin_1, tomatonuts/origin_2, tomatonuts/origin_3, tomatonuts/origin_4, trigger/origin_1, trigger/origin_2, trigger/origin_3, trigger/origin_4`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 24 | -95.3789 | 95.9979 | 23.0417 | +72.9562 |
| 5m | par_umol_m2_s | 24 | -77.3916 | 77.7623 | 8.0833 | +69.6790 |
| 5m | relative_humidity_pct | 24 | -2.6736 | 4.6952 | 0.9667 | +3.7286 |
| 5m | temperature_c | 24 | -1.1252 | 1.7565 | 0.1958 | +1.5606 |
| 30m | co2_ppm | 24 | -205.0268 | 205.0268 | 63.4167 | +141.6101 |
| 30m | par_umol_m2_s | 24 | -63.0448 | 63.0448 | 13.2083 | +49.8364 |
| 30m | relative_humidity_pct | 24 | -12.7137 | 13.8351 | 2.1583 | +11.6768 |
| 30m | temperature_c | 24 | -1.5462 | 1.9312 | 0.5667 | +1.3645 |
| 60m | co2_ppm | 24 | -213.2190 | 213.3872 | 83.2917 | +130.0955 |
| 60m | par_umol_m2_s | 24 | -38.5720 | 39.7506 | 57.7500 | -17.9994 |
| 60m | relative_humidity_pct | 24 | -17.3573 | 17.4309 | 2.7292 | +14.7018 |
| 60m | temperature_c | 24 | -1.0024 | 1.3873 | 1.0458 | +0.3414 |
| 6h | co2_ppm | 24 | -30.0608 | 89.9713 | 181.5833 | -91.6120 |
| 6h | par_umol_m2_s | 24 | -2.3333 | 2.3333 | 101.8333 | -99.5000 |
| 6h | relative_humidity_pct | 24 | -23.4274 | 23.4274 | 8.8875 | +14.5399 |
| 6h | temperature_c | 24 | +0.3480 | 1.0363 | 3.4875 | -2.4512 |
| 24h | co2_ppm | 24 | -259.5610 | 259.5610 | 67.5833 | +191.9777 |
| 24h | par_umol_m2_s | 24 | -60.6918 | 61.0507 | 39.6250 | +21.4257 |
| 24h | relative_humidity_pct | 24 | -26.7891 | 26.7891 | 5.6417 | +21.1474 |
| 24h | temperature_c | 24 | -0.4588 | 1.8630 | 1.3708 | +0.4921 |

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
| tomatonuts | 5m | co2_ppm | 4 | -100.4212 | 100.4212 | 28.2500 | +72.1712 |
| tomatonuts | 5m | par_umol_m2_s | 4 | -55.7299 | 55.7299 | 11.7500 | +43.9799 |
| tomatonuts | 5m | relative_humidity_pct | 4 | +1.8100 | 1.8985 | 1.1000 | +0.7985 |
| tomatonuts | 5m | temperature_c | 4 | -1.6034 | 1.6034 | 0.4250 | +1.1784 |
| tomatonuts | 30m | co2_ppm | 4 | -163.9811 | 163.9811 | 127.0000 | +36.9811 |
| tomatonuts | 30m | par_umol_m2_s | 4 | -42.3447 | 42.3447 | 9.2500 | +33.0947 |
| tomatonuts | 30m | relative_humidity_pct | 4 | -3.3744 | 4.2010 | 3.3250 | +0.8760 |
| tomatonuts | 30m | temperature_c | 4 | -2.0154 | 2.3726 | 2.1750 | +0.1976 |
| tomatonuts | 60m | co2_ppm | 4 | -124.0523 | 125.0614 | 174.7500 | -49.6886 |
| tomatonuts | 60m | par_umol_m2_s | 4 | -19.2156 | 19.2156 | 31.0000 | -11.7844 |
| tomatonuts | 60m | relative_humidity_pct | 4 | -8.5327 | 8.9746 | 2.9000 | +6.0746 |
| tomatonuts | 60m | temperature_c | 4 | -0.3708 | 1.1119 | 3.2000 | -2.0881 |
| tomatonuts | 6h | co2_ppm | 4 | +25.0971 | 67.4811 | 161.2500 | -93.7689 |
| tomatonuts | 6h | par_umol_m2_s | 4 | -1.0000 | 1.0000 | 53.7500 | -52.7500 |
| tomatonuts | 6h | relative_humidity_pct | 4 | -19.1138 | 19.1138 | 8.9500 | +10.1638 |
| tomatonuts | 6h | temperature_c | 4 | +2.5307 | 2.5307 | 3.4250 | -0.8943 |
| tomatonuts | 24h | co2_ppm | 4 | -268.7646 | 268.7646 | 37.5000 | +231.2646 |
| tomatonuts | 24h | par_umol_m2_s | 4 | -43.6384 | 43.6384 | 91.5000 | -47.8616 |
| tomatonuts | 24h | relative_humidity_pct | 4 | -25.7258 | 25.7258 | 1.1250 | +24.6008 |
| tomatonuts | 24h | temperature_c | 4 | +1.5962 | 4.0358 | 2.1750 | +1.8608 |
| trigger | 5m | co2_ppm | 4 | -130.3041 | 130.3041 | 16.2500 | +114.0541 |
| trigger | 5m | par_umol_m2_s | 4 | -17.9703 | 20.1945 | 6.0000 | +14.1945 |
| trigger | 5m | relative_humidity_pct | 4 | -9.5327 | 9.5327 | 0.4000 | +9.1327 |
| trigger | 5m | temperature_c | 4 | -0.3324 | 1.6228 | 0.1250 | +1.4978 |
| trigger | 30m | co2_ppm | 4 | -212.1367 | 212.1367 | 55.0000 | +157.1367 |
| trigger | 30m | par_umol_m2_s | 4 | -12.6361 | 12.6361 | 5.7500 | +6.8861 |
| trigger | 30m | relative_humidity_pct | 4 | -19.2521 | 19.2521 | 3.1250 | +16.1271 |
| trigger | 30m | temperature_c | 4 | -1.3460 | 1.3460 | 0.2500 | +1.0960 |
| trigger | 60m | co2_ppm | 4 | -182.6156 | 182.6156 | 90.7500 | +91.8656 |
| trigger | 60m | par_umol_m2_s | 4 | -2.9120 | 9.9839 | 54.2500 | -44.2661 |
| trigger | 60m | relative_humidity_pct | 4 | -18.6772 | 18.6772 | 4.1500 | +14.5272 |
| trigger | 60m | temperature_c | 4 | -1.9463 | 1.9463 | 0.3750 | +1.5713 |
| trigger | 6h | co2_ppm | 4 | -12.6282 | 23.0738 | 145.2500 | -122.1762 |
| trigger | 6h | par_umol_m2_s | 4 | +0.0000 | 0.0000 | 174.2500 | -174.2500 |
| trigger | 6h | relative_humidity_pct | 4 | -19.4915 | 19.4915 | 14.5500 | +4.9415 |
| trigger | 6h | temperature_c | 4 | -0.7588 | 1.0450 | 3.8000 | -2.7550 |
| trigger | 24h | co2_ppm | 4 | -92.7278 | 92.7278 | 139.7500 | -47.0222 |
| trigger | 24h | par_umol_m2_s | 4 | -6.3441 | 8.4974 | 28.7500 | -20.2526 |
| trigger | 24h | relative_humidity_pct | 4 | -16.1651 | 16.1651 | 11.2500 | +4.9151 |
| trigger | 24h | temperature_c | 4 | -0.8749 | 1.3020 | 0.7750 | +0.5270 |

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
| tomatonuts | 5m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| tomatonuts | 5m | energy_screen_position_pct | 4 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| tomatonuts | 5m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 5m | roof_leeward_opening_pct | 4 | -3.7500 | 3.7500 | 2.4500 | +1.3000 |
| tomatonuts | 5m | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 30m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| tomatonuts | 30m | energy_screen_position_pct | 4 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| tomatonuts | 30m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 30m | roof_leeward_opening_pct | 4 | -2.6250 | 17.4250 | 23.2750 | -5.8500 |
| tomatonuts | 30m | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 60m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| tomatonuts | 60m | energy_screen_position_pct | 4 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| tomatonuts | 60m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 60m | roof_leeward_opening_pct | 4 | -13.3500 | 13.3500 | 26.6000 | -13.2500 |
| tomatonuts | 60m | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 6h | blackout_screen_position_pct | 4 | -63.0500 | 63.0500 | 67.3500 | -4.3000 |
| tomatonuts | 6h | energy_screen_position_pct | 4 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| tomatonuts | 6h | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 6h | roof_leeward_opening_pct | 4 | -17.9250 | 17.9250 | 31.1750 | -13.2500 |
| tomatonuts | 6h | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 24h | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| tomatonuts | 24h | energy_screen_position_pct | 4 | -20.7750 | 20.7750 | 23.6750 | -2.9000 |
| tomatonuts | 24h | led_activation_pct | 4 | +0.0000 | 0.0000 | 25.0000 | -25.0000 |
| tomatonuts | 24h | roof_leeward_opening_pct | 4 | +7.8136 | 20.9136 | 13.0000 | +7.9136 |
| tomatonuts | 24h | roof_windward_opening_pct | 4 | +14.3636 | 14.3636 | 0.0000 | +14.3636 |
| trigger | 5m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| trigger | 5m | energy_screen_position_pct | 4 | +0.1250 | 0.1750 | 0.0000 | +0.1750 |
| trigger | 5m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| trigger | 5m | roof_leeward_opening_pct | 4 | +1.6250 | 3.6250 | 3.5500 | +0.0750 |
| trigger | 5m | roof_windward_opening_pct | 4 | +4.4000 | 4.4000 | 0.9500 | +3.4500 |
| trigger | 30m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| trigger | 30m | energy_screen_position_pct | 4 | -17.3000 | 17.6000 | 24.9250 | -7.3250 |
| trigger | 30m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| trigger | 30m | roof_leeward_opening_pct | 4 | -16.0865 | 19.5365 | 19.2500 | +0.2865 |
| trigger | 30m | roof_windward_opening_pct | 4 | -5.3615 | 10.9385 | 15.6000 | -4.6615 |
| trigger | 60m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| trigger | 60m | energy_screen_position_pct | 4 | -8.3000 | 8.6000 | 24.9250 | -16.3250 |
| trigger | 60m | led_activation_pct | 4 | +0.0000 | 0.0000 | 22.5000 | -22.5000 |
| trigger | 60m | roof_leeward_opening_pct | 4 | -29.3228 | 30.4232 | 41.8000 | -11.3768 |
| trigger | 60m | roof_windward_opening_pct | 4 | -16.3728 | 20.1232 | 35.9250 | -15.8018 |
| trigger | 6h | blackout_screen_position_pct | 4 | -2.1000 | 4.0000 | 92.4000 | -88.4000 |
| trigger | 6h | energy_screen_position_pct | 4 | +0.1000 | 0.1000 | 24.9250 | -24.8250 |
| trigger | 6h | led_activation_pct | 4 | +0.0000 | 0.0000 | 86.2500 | -86.2500 |
| trigger | 6h | roof_leeward_opening_pct | 4 | -27.9231 | 27.9231 | 14.2500 | +13.6731 |
| trigger | 6h | roof_windward_opening_pct | 4 | -8.0481 | 9.7082 | 12.1500 | -2.4418 |
| trigger | 24h | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| trigger | 24h | energy_screen_position_pct | 4 | -16.3500 | 16.5500 | 42.8250 | -26.2750 |
| trigger | 24h | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| trigger | 24h | roof_leeward_opening_pct | 4 | -15.8796 | 15.8796 | 17.0750 | -1.1954 |
| trigger | 24h | roof_windward_opening_pct | 4 | +1.3704 | 9.5279 | 15.4000 | -5.8721 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 17 | 116.1388 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 17 | 89.2541 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 17 | 5.1119 |
| 5m | candidate_action_change | changed | temperature_c | 17 | 1.9976 |
| 5m | candidate_action_change | unchanged | co2_ppm | 7 | 47.0843 |
| 5m | candidate_action_change | unchanged | par_umol_m2_s | 7 | 49.8538 |
| 5m | candidate_action_change | unchanged | relative_humidity_pct | 7 | 3.6834 |
| 5m | candidate_action_change | unchanged | temperature_c | 7 | 1.1708 |
| 5m | observed_action_change | changed | co2_ppm | 10 | 129.9563 |
| 5m | observed_action_change | changed | par_umol_m2_s | 10 | 56.6580 |
| 5m | observed_action_change | changed | relative_humidity_pct | 10 | 5.1165 |
| 5m | observed_action_change | changed | temperature_c | 10 | 2.2203 |
| 5m | observed_action_change | unchanged | co2_ppm | 14 | 71.7419 |
| 5m | observed_action_change | unchanged | par_umol_m2_s | 14 | 92.8368 |
| 5m | observed_action_change | unchanged | relative_humidity_pct | 14 | 4.3944 |
| 5m | observed_action_change | unchanged | temperature_c | 14 | 1.4252 |
| 5m | solar_regime | sunlit | co2_ppm | 24 | 95.9979 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 24 | 77.7623 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 24 | 4.6952 |
| 5m | solar_regime | sunlit | temperature_c | 24 | 1.7565 |
| 30m | candidate_action_change | changed | co2_ppm | 19 | 210.0451 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 19 | 68.1948 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 19 | 14.9507 |
| 30m | candidate_action_change | changed | temperature_c | 19 | 1.9820 |
| 30m | candidate_action_change | unchanged | co2_ppm | 5 | 185.9571 |
| 30m | candidate_action_change | unchanged | par_umol_m2_s | 5 | 43.4748 |
| 30m | candidate_action_change | unchanged | relative_humidity_pct | 5 | 9.5962 |
| 30m | candidate_action_change | unchanged | temperature_c | 5 | 1.7378 |
| 30m | observed_action_change | changed | co2_ppm | 16 | 213.7943 |
| 30m | observed_action_change | changed | par_umol_m2_s | 16 | 55.4886 |
| 30m | observed_action_change | changed | relative_humidity_pct | 16 | 14.8249 |
| 30m | observed_action_change | changed | temperature_c | 16 | 1.8782 |
| 30m | observed_action_change | unchanged | co2_ppm | 8 | 187.4917 |
| 30m | observed_action_change | unchanged | par_umol_m2_s | 8 | 78.1571 |
| 30m | observed_action_change | unchanged | relative_humidity_pct | 8 | 11.8557 |
| 30m | observed_action_change | unchanged | temperature_c | 8 | 2.0371 |
| 30m | solar_regime | sunlit | co2_ppm | 24 | 205.0268 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 24 | 63.0448 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 24 | 13.8351 |
| 30m | solar_regime | sunlit | temperature_c | 24 | 1.9312 |
| 60m | candidate_action_change | changed | co2_ppm | 20 | 210.9067 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 20 | 43.6706 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 20 | 17.6487 |
| 60m | candidate_action_change | changed | temperature_c | 20 | 1.3275 |
| 60m | candidate_action_change | unchanged | co2_ppm | 4 | 225.7896 |
| 60m | candidate_action_change | unchanged | par_umol_m2_s | 4 | 20.1506 |
| 60m | candidate_action_change | unchanged | relative_humidity_pct | 4 | 16.3421 |
| 60m | candidate_action_change | unchanged | temperature_c | 4 | 1.6862 |
| 60m | observed_action_change | changed | co2_ppm | 21 | 213.7447 |
| 60m | observed_action_change | changed | par_umol_m2_s | 21 | 42.9850 |
| 60m | observed_action_change | changed | relative_humidity_pct | 21 | 18.1462 |
| 60m | observed_action_change | changed | temperature_c | 21 | 1.3270 |
| 60m | observed_action_change | unchanged | co2_ppm | 3 | 210.8846 |
| 60m | observed_action_change | unchanged | par_umol_m2_s | 3 | 17.1102 |
| 60m | observed_action_change | unchanged | relative_humidity_pct | 3 | 12.4244 |
| 60m | observed_action_change | unchanged | temperature_c | 3 | 1.8093 |
| 60m | solar_regime | low_or_dark | co2_ppm | 6 | 216.6596 |
| 60m | solar_regime | low_or_dark | par_umol_m2_s | 6 | 6.2973 |
| 60m | solar_regime | low_or_dark | relative_humidity_pct | 6 | 17.0530 |
| 60m | solar_regime | low_or_dark | temperature_c | 6 | 0.9311 |
| 60m | solar_regime | sunlit | co2_ppm | 18 | 212.2964 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 18 | 50.9017 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 18 | 17.5569 |
| 60m | solar_regime | sunlit | temperature_c | 18 | 1.5393 |
| 6h | candidate_action_change | changed | co2_ppm | 24 | 89.9713 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 24 | 2.3333 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 24 | 23.4274 |
| 6h | candidate_action_change | changed | temperature_c | 24 | 1.0363 |
| 6h | observed_action_change | changed | co2_ppm | 24 | 89.9713 |
| 6h | observed_action_change | changed | par_umol_m2_s | 24 | 2.3333 |
| 6h | observed_action_change | changed | relative_humidity_pct | 24 | 23.4274 |
| 6h | observed_action_change | changed | temperature_c | 24 | 1.0363 |
| 6h | solar_regime | low_or_dark | co2_ppm | 24 | 89.9713 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 24 | 2.3333 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 24 | 23.4274 |
| 6h | solar_regime | low_or_dark | temperature_c | 24 | 1.0363 |
| 24h | candidate_action_change | changed | co2_ppm | 24 | 259.5610 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 24 | 61.0507 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 24 | 26.7891 |
| 24h | candidate_action_change | changed | temperature_c | 24 | 1.8630 |
| 24h | observed_action_change | changed | co2_ppm | 24 | 259.5610 |
| 24h | observed_action_change | changed | par_umol_m2_s | 24 | 61.0507 |
| 24h | observed_action_change | changed | relative_humidity_pct | 24 | 26.7891 |
| 24h | observed_action_change | changed | temperature_c | 24 | 1.8630 |
| 24h | solar_regime | sunlit | co2_ppm | 24 | 259.5610 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 24 | 61.0507 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 24 | 26.7891 |
| 24h | solar_regime | sunlit | temperature_c | 24 | 1.8630 |

## 解释边界

- 全部计划 episode 已完成，但切分为回顾性冻结筛查，不能称为 untouched test 或独立泛化验证。
- Completed episodes cover 6 of 6 teams: agrifusion, ideas, mugrow, reference, tomatonuts, trigger.
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r52.json`
