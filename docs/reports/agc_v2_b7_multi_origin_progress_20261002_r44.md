# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T20:00:27.563849+00:00`
- 已完成起点：`19/24`
- 已覆盖团队：`agrifusion, ideas, mugrow, reference, tomatonuts`（共 5/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3, ideas/origin_4, mugrow/origin_1, mugrow/origin_2, mugrow/origin_3, mugrow/origin_4, reference/origin_1, reference/origin_2, reference/origin_3, reference/origin_4, tomatonuts/origin_1, tomatonuts/origin_2, tomatonuts/origin_3`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`f81c36c343fc39579493b52f0d063a891d0fa8fe8ce9e9cbb52aa814f83041ad`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 19 | -84.6807 | 85.4625 | 25.4211 | +60.0415 |
| 5m | par_umol_m2_s | 19 | -92.5803 | 92.5803 | 8.8947 | +83.6855 |
| 5m | relative_humidity_pct | 19 | -1.5619 | 3.7324 | 1.0895 | +2.6429 |
| 5m | temperature_c | 19 | -1.1884 | 1.7141 | 0.2105 | +1.5036 |
| 30m | co2_ppm | 19 | -197.6810 | 197.6810 | 66.6842 | +130.9968 |
| 30m | par_umol_m2_s | 19 | -75.7446 | 75.7446 | 15.3684 | +60.3762 |
| 30m | relative_humidity_pct | 19 | -11.6081 | 13.0246 | 1.7263 | +11.2983 |
| 30m | temperature_c | 19 | -1.4185 | 1.9047 | 0.5579 | +1.3468 |
| 60m | co2_ppm | 19 | -215.2042 | 215.4167 | 82.1053 | +133.3114 |
| 60m | par_umol_m2_s | 19 | -47.8573 | 47.8573 | 60.3158 | -12.4585 |
| 60m | relative_humidity_pct | 19 | -16.8525 | 16.9456 | 2.2842 | +14.6614 |
| 60m | temperature_c | 19 | -0.8153 | 1.3015 | 1.1053 | +0.1962 |
| 6h | co2_ppm | 19 | -35.7276 | 108.3756 | 196.5263 | -88.1507 |
| 6h | par_umol_m2_s | 19 | -2.8947 | 2.8947 | 90.4737 | -87.5789 |
| 6h | relative_humidity_pct | 19 | -24.5344 | 24.5344 | 7.8579 | +16.6766 |
| 6h | temperature_c | 19 | +0.5510 | 1.0407 | 3.3632 | -2.3225 |
| 24h | co2_ppm | 19 | -300.5213 | 300.5213 | 55.8421 | +244.6792 |
| 24h | par_umol_m2_s | 19 | -73.8364 | 73.8364 | 43.1579 | +30.6786 |
| 24h | relative_humidity_pct | 19 | -28.2718 | 28.2718 | 4.6579 | +23.6139 |
| 24h | temperature_c | 19 | -0.7554 | 1.7191 | 1.5000 | +0.2191 |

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
| tomatonuts | 5m | co2_ppm | 3 | -80.9134 | 80.9134 | 36.0000 | +44.9134 |
| tomatonuts | 5m | par_umol_m2_s | 3 | -65.4758 | 65.4758 | 15.3333 | +50.1425 |
| tomatonuts | 5m | relative_humidity_pct | 3 | +1.2001 | 1.3181 | 1.1667 | +0.1514 |
| tomatonuts | 5m | temperature_c | 3 | -1.1061 | 1.1061 | 0.5000 | +0.6061 |
| tomatonuts | 30m | co2_ppm | 3 | -113.2557 | 113.2557 | 157.6667 | -44.4109 |
| tomatonuts | 30m | par_umol_m2_s | 3 | -48.6653 | 48.6653 | 11.6667 | +36.9987 |
| tomatonuts | 30m | relative_humidity_pct | 3 | -1.9765 | 3.0787 | 2.2667 | +0.8120 |
| tomatonuts | 30m | temperature_c | 3 | -1.0957 | 1.5721 | 2.2333 | -0.6613 |
| tomatonuts | 60m | co2_ppm | 3 | -66.0988 | 67.4442 | 207.6667 | -140.2224 |
| tomatonuts | 60m | par_umol_m2_s | 3 | -24.0238 | 24.0238 | 33.6667 | -9.6428 |
| tomatonuts | 60m | relative_humidity_pct | 3 | -4.1544 | 4.7437 | 2.0333 | +2.7104 |
| tomatonuts | 60m | temperature_c | 3 | -0.2340 | 1.2221 | 3.4000 | -2.1779 |
| tomatonuts | 6h | co2_ppm | 3 | +30.8363 | 87.3483 | 200.6667 | -113.3183 |
| tomatonuts | 6h | par_umol_m2_s | 3 | -1.0000 | 1.0000 | 62.3333 | -61.3333 |
| tomatonuts | 6h | relative_humidity_pct | 3 | -19.4392 | 19.4392 | 10.0000 | +9.4392 |
| tomatonuts | 6h | temperature_c | 3 | +3.0684 | 3.0684 | 3.0333 | +0.0350 |
| tomatonuts | 24h | co2_ppm | 3 | -308.8034 | 308.8034 | 49.3333 | +259.4700 |
| tomatonuts | 24h | par_umol_m2_s | 3 | -48.7398 | 48.7398 | 116.6667 | -67.9269 |
| tomatonuts | 24h | relative_humidity_pct | 3 | -20.5966 | 20.5966 | 0.8667 | +19.7299 |
| tomatonuts | 24h | temperature_c | 3 | -0.1521 | 3.1007 | 2.4667 | +0.6340 |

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
| tomatonuts | 5m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| tomatonuts | 5m | energy_screen_position_pct | 3 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| tomatonuts | 5m | led_activation_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 5m | roof_leeward_opening_pct | 3 | -4.1333 | 4.1333 | 2.1333 | +2.0000 |
| tomatonuts | 5m | roof_windward_opening_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 30m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| tomatonuts | 30m | energy_screen_position_pct | 3 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| tomatonuts | 30m | led_activation_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 30m | roof_leeward_opening_pct | 3 | -13.3667 | 13.3667 | 9.1667 | +4.2000 |
| tomatonuts | 30m | roof_windward_opening_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 60m | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| tomatonuts | 60m | energy_screen_position_pct | 3 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| tomatonuts | 60m | led_activation_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 60m | roof_leeward_opening_pct | 3 | -17.8000 | 17.8000 | 13.6000 | +4.2000 |
| tomatonuts | 60m | roof_windward_opening_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 6h | blackout_screen_position_pct | 3 | -56.0667 | 56.0667 | 59.8667 | -3.8000 |
| tomatonuts | 6h | energy_screen_position_pct | 3 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| tomatonuts | 6h | led_activation_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 6h | roof_leeward_opening_pct | 3 | -23.9000 | 23.9000 | 19.7000 | +4.2000 |
| tomatonuts | 6h | roof_windward_opening_pct | 3 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| tomatonuts | 24h | blackout_screen_position_pct | 3 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| tomatonuts | 24h | energy_screen_position_pct | 3 | -27.6667 | 27.6667 | 31.5667 | -3.9000 |
| tomatonuts | 24h | led_activation_pct | 3 | +0.0000 | 0.0000 | 33.3333 | -33.3333 |
| tomatonuts | 24h | roof_leeward_opening_pct | 3 | +19.1514 | 19.1514 | 4.2000 | +14.9514 |
| tomatonuts | 24h | roof_windward_opening_pct | 3 | +19.1514 | 19.1514 | 0.0000 | +19.1514 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 12 | 107.8498 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 12 | 117.5041 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 12 | 3.7609 |
| 5m | candidate_action_change | changed | temperature_c | 12 | 2.0311 |
| 5m | candidate_action_change | unchanged | co2_ppm | 7 | 47.0843 |
| 5m | candidate_action_change | unchanged | par_umol_m2_s | 7 | 49.8538 |
| 5m | candidate_action_change | unchanged | relative_humidity_pct | 7 | 3.6834 |
| 5m | candidate_action_change | unchanged | temperature_c | 7 | 1.1708 |
| 5m | observed_action_change | changed | co2_ppm | 6 | 129.4200 |
| 5m | observed_action_change | changed | par_umol_m2_s | 6 | 83.0311 |
| 5m | observed_action_change | changed | relative_humidity_pct | 6 | 3.1014 |
| 5m | observed_action_change | changed | temperature_c | 6 | 2.3266 |
| 5m | observed_action_change | unchanged | co2_ppm | 13 | 65.1745 |
| 5m | observed_action_change | unchanged | par_umol_m2_s | 13 | 96.9876 |
| 5m | observed_action_change | unchanged | relative_humidity_pct | 13 | 4.0236 |
| 5m | observed_action_change | unchanged | temperature_c | 13 | 1.4315 |
| 5m | solar_regime | sunlit | co2_ppm | 19 | 85.4625 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 19 | 92.5803 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 19 | 3.7324 |
| 5m | solar_regime | sunlit | temperature_c | 19 | 1.7141 |
| 30m | candidate_action_change | changed | co2_ppm | 14 | 201.8681 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 14 | 87.2695 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 14 | 14.2490 |
| 30m | candidate_action_change | changed | temperature_c | 14 | 1.9643 |
| 30m | candidate_action_change | unchanged | co2_ppm | 5 | 185.9571 |
| 30m | candidate_action_change | unchanged | par_umol_m2_s | 5 | 43.4748 |
| 30m | candidate_action_change | unchanged | relative_humidity_pct | 5 | 9.5962 |
| 30m | candidate_action_change | unchanged | temperature_c | 5 | 1.7378 |
| 30m | observed_action_change | changed | co2_ppm | 11 | 205.0914 |
| 30m | observed_action_change | changed | par_umol_m2_s | 11 | 73.9901 |
| 30m | observed_action_change | changed | relative_humidity_pct | 11 | 13.8747 |
| 30m | observed_action_change | changed | temperature_c | 11 | 1.8085 |
| 30m | observed_action_change | unchanged | co2_ppm | 8 | 187.4917 |
| 30m | observed_action_change | unchanged | par_umol_m2_s | 8 | 78.1571 |
| 30m | observed_action_change | unchanged | relative_humidity_pct | 8 | 11.8557 |
| 30m | observed_action_change | unchanged | temperature_c | 8 | 2.0371 |
| 30m | solar_regime | sunlit | co2_ppm | 19 | 197.6810 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 19 | 75.7446 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 19 | 13.0246 |
| 30m | solar_regime | sunlit | temperature_c | 19 | 1.9047 |
| 60m | candidate_action_change | changed | co2_ppm | 15 | 212.6506 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 15 | 55.2457 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 15 | 17.1065 |
| 60m | candidate_action_change | changed | temperature_c | 15 | 1.1989 |
| 60m | candidate_action_change | unchanged | co2_ppm | 4 | 225.7896 |
| 60m | candidate_action_change | unchanged | par_umol_m2_s | 4 | 20.1506 |
| 60m | candidate_action_change | unchanged | relative_humidity_pct | 4 | 16.3421 |
| 60m | candidate_action_change | unchanged | temperature_c | 4 | 1.6862 |
| 60m | observed_action_change | changed | co2_ppm | 16 | 216.2665 |
| 60m | observed_action_change | changed | par_umol_m2_s | 16 | 53.6223 |
| 60m | observed_action_change | changed | relative_humidity_pct | 16 | 17.7933 |
| 60m | observed_action_change | changed | temperature_c | 16 | 1.2063 |
| 60m | observed_action_change | unchanged | co2_ppm | 3 | 210.8846 |
| 60m | observed_action_change | unchanged | par_umol_m2_s | 3 | 17.1102 |
| 60m | observed_action_change | unchanged | relative_humidity_pct | 3 | 12.4244 |
| 60m | observed_action_change | unchanged | temperature_c | 3 | 1.8093 |
| 60m | solar_regime | low_or_dark | co2_ppm | 4 | 180.2988 |
| 60m | solar_regime | low_or_dark | par_umol_m2_s | 4 | 7.3772 |
| 60m | solar_regime | low_or_dark | relative_humidity_pct | 4 | 11.6569 |
| 60m | solar_regime | low_or_dark | temperature_c | 4 | 1.0677 |
| 60m | solar_regime | sunlit | co2_ppm | 15 | 224.7815 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 15 | 58.6520 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 15 | 18.3559 |
| 60m | solar_regime | sunlit | temperature_c | 15 | 1.3638 |
| 6h | candidate_action_change | changed | co2_ppm | 19 | 108.3756 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 19 | 2.8947 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 19 | 24.5344 |
| 6h | candidate_action_change | changed | temperature_c | 19 | 1.0407 |
| 6h | observed_action_change | changed | co2_ppm | 19 | 108.3756 |
| 6h | observed_action_change | changed | par_umol_m2_s | 19 | 2.8947 |
| 6h | observed_action_change | changed | relative_humidity_pct | 19 | 24.5344 |
| 6h | observed_action_change | changed | temperature_c | 19 | 1.0407 |
| 6h | solar_regime | low_or_dark | co2_ppm | 19 | 108.3756 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 19 | 2.8947 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 19 | 24.5344 |
| 6h | solar_regime | low_or_dark | temperature_c | 19 | 1.0407 |
| 24h | candidate_action_change | changed | co2_ppm | 19 | 300.5213 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 19 | 73.8364 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 19 | 28.2718 |
| 24h | candidate_action_change | changed | temperature_c | 19 | 1.7191 |
| 24h | observed_action_change | changed | co2_ppm | 19 | 300.5213 |
| 24h | observed_action_change | changed | par_umol_m2_s | 19 | 73.8364 |
| 24h | observed_action_change | changed | relative_humidity_pct | 19 | 28.2718 |
| 24h | observed_action_change | changed | temperature_c | 19 | 1.7191 |
| 24h | solar_regime | sunlit | co2_ppm | 19 | 300.5213 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 19 | 73.8364 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 19 | 28.2718 |
| 24h | solar_regime | sunlit | temperature_c | 19 | 1.7191 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes cover 5 of 6 teams: agrifusion, ideas, mugrow, reference, tomatonuts. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r44.json`
