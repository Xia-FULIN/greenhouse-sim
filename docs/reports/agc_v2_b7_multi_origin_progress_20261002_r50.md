# B7 多起点自由运行结束结果摘要

> 24/24 episode 已结束；结果仍是回顾性条件筛查，不是 B7 预测验证、模型晋级或生产安全结论。

- 捕获时间（UTC）：`2026-10-01T21:46:36.752905+00:00`
- 已完成起点：`24/24`
- 已覆盖团队：`agrifusion, ideas, mugrow, reference, tomatonuts, trigger`（共 6/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3, ideas/origin_4, mugrow/origin_1, mugrow/origin_2, mugrow/origin_3, mugrow/origin_4, reference/origin_1, reference/origin_2, reference/origin_3, reference/origin_4, tomatonuts/origin_1, tomatonuts/origin_2, tomatonuts/origin_3, tomatonuts/origin_4, trigger/origin_1, trigger/origin_2, trigger/origin_3, trigger/origin_4`
- 运行指纹：`2c4c7c7608c90be40fe2c7b98b2f6e2c8adfe642406369fb73fd2a6a4de7a135`
- 检查点 SHA-256：`09dc7d043f1c5c4f84fbd7d869b28b672f9c659930d14936d51e85febaf43036`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 24 | -95.3780 | 95.9969 | 23.0417 | +72.9553 |
| 5m | par_umol_m2_s | 24 | -77.3916 | 77.7623 | 8.0833 | +69.6790 |
| 5m | relative_humidity_pct | 24 | -2.6742 | 4.6958 | 0.9667 | +3.7292 |
| 5m | temperature_c | 24 | -1.1276 | 1.7562 | 0.1958 | +1.5603 |
| 30m | co2_ppm | 24 | -204.2478 | 204.2478 | 63.4167 | +140.8312 |
| 30m | par_umol_m2_s | 24 | -63.0448 | 63.0448 | 13.2083 | +49.8364 |
| 30m | relative_humidity_pct | 24 | -12.7031 | 13.8245 | 2.1583 | +11.6662 |
| 30m | temperature_c | 24 | -1.5509 | 1.9525 | 0.5667 | +1.3859 |
| 60m | co2_ppm | 24 | -213.4073 | 213.5755 | 83.2917 | +130.2838 |
| 60m | par_umol_m2_s | 24 | -38.5720 | 39.7506 | 57.7500 | -17.9994 |
| 60m | relative_humidity_pct | 24 | -17.4381 | 17.5118 | 2.7292 | +14.7826 |
| 60m | temperature_c | 24 | -1.0132 | 1.3856 | 1.0458 | +0.3397 |
| 6h | co2_ppm | 24 | -27.6937 | 90.9365 | 181.5833 | -90.6468 |
| 6h | par_umol_m2_s | 24 | -2.3333 | 2.3333 | 101.8333 | -99.5000 |
| 6h | relative_humidity_pct | 24 | -23.8756 | 23.8756 | 8.8875 | +14.9881 |
| 6h | temperature_c | 24 | +0.3432 | 1.0361 | 3.4875 | -2.4514 |
| 24h | co2_ppm | 24 | -256.4829 | 256.4829 | 67.5833 | +188.8995 |
| 24h | par_umol_m2_s | 24 | -60.6269 | 60.9768 | 39.6250 | +21.3518 |
| 24h | relative_humidity_pct | 24 | -23.6565 | 23.6565 | 5.6417 | +18.0148 |
| 24h | temperature_c | 24 | -0.6110 | 1.6400 | 1.3708 | +0.2692 |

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
| reference | 5m | co2_ppm | 4 | -14.9711 | 18.6844 | 12.5000 | +6.1844 |
| reference | 5m | par_umol_m2_s | 4 | -49.0061 | 49.0061 | 9.0000 | +40.0061 |
| reference | 5m | relative_humidity_pct | 4 | -6.0984 | 7.5498 | 0.6750 | +6.8748 |
| reference | 5m | temperature_c | 4 | +1.0994 | 1.3875 | 0.1000 | +1.2875 |
| reference | 30m | co2_ppm | 4 | -198.6040 | 198.6040 | 70.2500 | +128.3540 |
| reference | 30m | par_umol_m2_s | 4 | -44.2622 | 44.2622 | 40.7500 | +3.5122 |
| reference | 30m | relative_humidity_pct | 4 | -17.5527 | 17.5527 | 1.9500 | +15.6027 |
| reference | 30m | temperature_c | 4 | +0.9202 | 1.1324 | 0.2750 | +0.8574 |
| reference | 60m | co2_ppm | 4 | -325.0105 | 325.0105 | 115.7500 | +209.2605 |
| reference | 60m | par_umol_m2_s | 4 | -17.5153 | 17.5153 | 79.0000 | -61.4847 |
| reference | 60m | relative_humidity_pct | 4 | -18.4082 | 18.4082 | 1.2250 | +17.1832 |
| reference | 60m | temperature_c | 4 | -0.9021 | 1.6157 | 0.5500 | +1.0657 |
| reference | 6h | co2_ppm | 4 | -171.7900 | 171.7900 | 289.7500 | -117.9600 |
| reference | 6h | par_umol_m2_s | 4 | -6.0000 | 6.0000 | 49.2500 | -43.2500 |
| reference | 6h | relative_humidity_pct | 4 | -32.5083 | 32.5083 | 2.4000 | +30.1083 |
| reference | 6h | temperature_c | 4 | +0.9808 | 1.0911 | 2.3500 | -1.2589 |
| reference | 24h | co2_ppm | 4 | -409.6547 | 409.6547 | 76.5000 | +333.1547 |
| reference | 24h | par_umol_m2_s | 4 | -30.0443 | 30.0443 | 27.5000 | +2.5443 |
| reference | 24h | relative_humidity_pct | 4 | -30.4373 | 30.4373 | 3.4750 | +26.9623 |
| reference | 24h | temperature_c | 4 | +0.1239 | 1.3022 | 1.5000 | -0.1978 |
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
| tomatonuts | 24h | co2_ppm | 4 | -266.0368 | 266.0368 | 37.5000 | +228.5368 |
| tomatonuts | 24h | par_umol_m2_s | 4 | -43.3143 | 43.3143 | 91.5000 | -48.1857 |
| tomatonuts | 24h | relative_humidity_pct | 4 | -20.9539 | 20.9539 | 1.1250 | +19.8289 |
| tomatonuts | 24h | temperature_c | 4 | +1.1546 | 3.5938 | 2.1750 | +1.4188 |
| trigger | 5m | co2_ppm | 4 | -130.2984 | 130.2984 | 16.2500 | +114.0484 |
| trigger | 5m | par_umol_m2_s | 4 | -17.9703 | 20.1945 | 6.0000 | +14.1945 |
| trigger | 5m | relative_humidity_pct | 4 | -9.5430 | 9.5430 | 0.4000 | +9.1430 |
| trigger | 5m | temperature_c | 4 | -0.3417 | 1.6263 | 0.1250 | +1.5013 |
| trigger | 30m | co2_ppm | 4 | -212.0889 | 212.0889 | 55.0000 | +157.0889 |
| trigger | 30m | par_umol_m2_s | 4 | -12.6361 | 12.6361 | 5.7500 | +6.8861 |
| trigger | 30m | relative_humidity_pct | 4 | -19.2344 | 19.2344 | 3.1250 | +16.1094 |
| trigger | 30m | temperature_c | 4 | -1.4099 | 1.4099 | 0.2500 | +1.1599 |
| trigger | 60m | co2_ppm | 4 | -182.0947 | 182.0947 | 90.7500 | +91.3447 |
| trigger | 60m | par_umol_m2_s | 4 | -2.9120 | 9.9839 | 54.2500 | -44.2661 |
| trigger | 60m | relative_humidity_pct | 4 | -19.1095 | 19.1095 | 4.1500 | +14.9595 |
| trigger | 60m | temperature_c | 4 | -1.8790 | 1.8790 | 0.3750 | +1.5040 |
| trigger | 6h | co2_ppm | 4 | -8.4454 | 19.0154 | 145.2500 | -126.2346 |
| trigger | 6h | par_umol_m2_s | 4 | +0.0000 | 0.0000 | 174.2500 | -174.2500 |
| trigger | 6h | relative_humidity_pct | 4 | -19.1255 | 19.1255 | 14.5500 | +4.5755 |
| trigger | 6h | temperature_c | 4 | -0.7810 | 1.0455 | 3.8000 | -2.7545 |
| trigger | 24h | co2_ppm | 4 | -92.8331 | 92.8331 | 139.7500 | -46.9169 |
| trigger | 24h | par_umol_m2_s | 4 | -6.3888 | 8.4882 | 28.7500 | -20.2618 |
| trigger | 24h | relative_humidity_pct | 4 | -16.9335 | 16.9335 | 11.2500 | +5.6835 |
| trigger | 24h | temperature_c | 4 | -0.7790 | 0.7790 | 0.7750 | +0.0040 |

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
| reference | 5m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| reference | 5m | energy_screen_position_pct | 4 | -0.0250 | 0.1250 | 0.0000 | +0.1250 |
| reference | 5m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| reference | 5m | roof_leeward_opening_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| reference | 5m | roof_windward_opening_pct | 4 | -0.5500 | 0.5500 | 0.0000 | +0.5500 |
| reference | 30m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| reference | 30m | energy_screen_position_pct | 4 | -0.0250 | 0.1250 | 0.0000 | +0.1250 |
| reference | 30m | led_activation_pct | 4 | +0.0000 | 0.0000 | 16.8750 | -16.8750 |
| reference | 30m | roof_leeward_opening_pct | 4 | -0.7750 | 0.7750 | 0.7750 | +0.0000 |
| reference | 30m | roof_windward_opening_pct | 4 | -0.4000 | 0.4000 | 0.1500 | +0.2500 |
| reference | 60m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| reference | 60m | energy_screen_position_pct | 4 | -0.0750 | 0.0750 | 0.8250 | -0.7500 |
| reference | 60m | led_activation_pct | 4 | +0.0000 | 0.0000 | 28.1250 | -28.1250 |
| reference | 60m | roof_leeward_opening_pct | 4 | +1.7250 | 4.1750 | 1.2250 | +2.9500 |
| reference | 60m | roof_windward_opening_pct | 4 | -0.2250 | 0.2250 | 0.3250 | -0.1000 |
| reference | 6h | blackout_screen_position_pct | 4 | +0.1000 | 0.1000 | 99.7000 | -99.6000 |
| reference | 6h | energy_screen_position_pct | 4 | -13.9500 | 14.1500 | 49.4250 | -35.2750 |
| reference | 6h | led_activation_pct | 4 | +5.6250 | 5.6250 | 20.6250 | -15.0000 |
| reference | 6h | roof_leeward_opening_pct | 4 | -0.4750 | 1.0750 | 4.3250 | -3.2500 |
| reference | 6h | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 0.5500 | -0.5500 |
| reference | 24h | blackout_screen_position_pct | 4 | -14.6750 | 14.6750 | 14.4750 | +0.2000 |
| reference | 24h | energy_screen_position_pct | 4 | +1.4000 | 1.5500 | 24.9250 | -23.3750 |
| reference | 24h | led_activation_pct | 4 | +0.0000 | 0.0000 | 9.3750 | -9.3750 |
| reference | 24h | roof_leeward_opening_pct | 4 | +3.6000 | 3.6000 | 3.0750 | +0.5250 |
| reference | 24h | roof_windward_opening_pct | 4 | +3.4376 | 3.5376 | 0.7750 | +2.7626 |
| tomatonuts | 5m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| tomatonuts | 5m | energy_screen_position_pct | 4 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| tomatonuts | 5m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 5m | roof_leeward_opening_pct | 4 | -3.0000 | 3.0000 | 0.0000 | +3.0000 |
| tomatonuts | 5m | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 30m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| tomatonuts | 30m | energy_screen_position_pct | 4 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| tomatonuts | 30m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 30m | roof_leeward_opening_pct | 4 | +1.4500 | 13.3500 | 19.2000 | -5.8500 |
| tomatonuts | 30m | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 60m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| tomatonuts | 60m | energy_screen_position_pct | 4 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| tomatonuts | 60m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 60m | roof_leeward_opening_pct | 4 | -13.5250 | 13.5250 | 26.7750 | -13.2500 |
| tomatonuts | 60m | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 6h | blackout_screen_position_pct | 4 | -51.3500 | 51.3500 | 55.6500 | -4.3000 |
| tomatonuts | 6h | energy_screen_position_pct | 4 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| tomatonuts | 6h | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 6h | roof_leeward_opening_pct | 4 | -17.9250 | 17.9250 | 31.1750 | -13.2500 |
| tomatonuts | 6h | roof_windward_opening_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 24h | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| tomatonuts | 24h | energy_screen_position_pct | 4 | -4.0250 | 4.0250 | 6.9250 | -2.9000 |
| tomatonuts | 24h | led_activation_pct | 4 | +0.0000 | 0.0000 | 25.0000 | -25.0000 |
| tomatonuts | 24h | roof_leeward_opening_pct | 4 | +7.4345 | 19.9845 | 13.2750 | +6.7095 |
| tomatonuts | 24h | roof_windward_opening_pct | 4 | +13.7095 | 13.7095 | 0.0000 | +13.7095 |
| trigger | 5m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| trigger | 5m | energy_screen_position_pct | 4 | +0.1250 | 0.1750 | 0.0000 | +0.1750 |
| trigger | 5m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| trigger | 5m | roof_leeward_opening_pct | 4 | +5.1750 | 5.1750 | 0.0000 | +5.1750 |
| trigger | 5m | roof_windward_opening_pct | 4 | +5.3500 | 5.3500 | 0.0000 | +5.3500 |
| trigger | 30m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| trigger | 30m | energy_screen_position_pct | 4 | -17.3000 | 17.6000 | 24.9250 | -7.3250 |
| trigger | 30m | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| trigger | 30m | roof_leeward_opening_pct | 4 | -16.3934 | 19.8434 | 19.2500 | +0.5934 |
| trigger | 30m | roof_windward_opening_pct | 4 | -4.7684 | 11.5316 | 14.7000 | -3.1684 |
| trigger | 60m | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| trigger | 60m | energy_screen_position_pct | 4 | -8.3000 | 8.6000 | 24.9250 | -16.3250 |
| trigger | 60m | led_activation_pct | 4 | +0.0000 | 0.0000 | 22.5000 | -22.5000 |
| trigger | 60m | roof_leeward_opening_pct | 4 | -27.9687 | 28.1803 | 38.4750 | -10.2947 |
| trigger | 60m | roof_windward_opening_pct | 4 | -16.4187 | 19.2803 | 34.0000 | -14.7197 |
| trigger | 6h | blackout_screen_position_pct | 4 | -4.5250 | 4.5250 | 94.8250 | -90.3000 |
| trigger | 6h | energy_screen_position_pct | 4 | +0.1000 | 0.1000 | 24.9250 | -24.8250 |
| trigger | 6h | led_activation_pct | 4 | +0.0000 | 0.0000 | 86.2500 | -86.2500 |
| trigger | 6h | roof_leeward_opening_pct | 4 | -28.6297 | 28.6297 | 14.2250 | +14.4047 |
| trigger | 6h | roof_windward_opening_pct | 4 | -8.7797 | 9.7079 | 12.1500 | -2.4421 |
| trigger | 24h | blackout_screen_position_pct | 4 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| trigger | 24h | energy_screen_position_pct | 4 | +1.5500 | 1.6000 | 24.9250 | -23.3250 |
| trigger | 24h | led_activation_pct | 4 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| trigger | 24h | roof_leeward_opening_pct | 4 | -20.3421 | 20.3421 | 19.2000 | +1.1421 |
| trigger | 24h | roof_windward_opening_pct | 4 | -6.0671 | 6.8603 | 9.5500 | -2.6897 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|

## 解释边界

- 全部计划 episode 已完成，但切分为回顾性冻结筛查，不能称为 untouched test 或独立泛化验证。
- Completed episodes cover 6 of 6 teams: agrifusion, ideas, mugrow, reference, tomatonuts, trigger.
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- No solar/action-stratified, untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r50.json`
