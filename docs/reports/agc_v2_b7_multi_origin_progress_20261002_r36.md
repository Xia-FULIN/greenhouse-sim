# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T18:35:21.741855+00:00`
- 已完成起点：`13/24`
- 已覆盖团队：`agrifusion, ideas, mugrow, reference`（共 4/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3, ideas/origin_4, mugrow/origin_1, mugrow/origin_2, mugrow/origin_3, mugrow/origin_4, reference/origin_1`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`b1e39b68d8428a3584b9c90059f2add6a384a9f1bf6a5d4cce10d51baa1cc720`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 13 | -102.5373 | 102.5373 | 25.7692 | +76.7681 |
| 5m | par_umol_m2_s | 13 | -107.0348 | 107.0348 | 7.2308 | +99.8040 |
| 5m | relative_humidity_pct | 13 | -1.2066 | 3.3512 | 1.1231 | +2.2281 |
| 5m | temperature_c | 13 | -1.7408 | 1.9023 | 0.1769 | +1.7254 |
| 30m | co2_ppm | 13 | -208.1154 | 208.1154 | 40.5385 | +167.5769 |
| 30m | par_umol_m2_s | 13 | -88.5219 | 88.5219 | 12.1538 | +76.3681 |
| 30m | relative_humidity_pct | 13 | -11.5798 | 13.3957 | 1.6846 | +11.7111 |
| 30m | temperature_c | 13 | -2.1207 | 2.1207 | 0.2231 | +1.8976 |
| 60m | co2_ppm | 13 | -219.2570 | 219.2570 | 47.2308 | +172.0263 |
| 60m | par_umol_m2_s | 13 | -60.4227 | 60.4227 | 62.3846 | -1.9619 |
| 60m | relative_humidity_pct | 13 | -18.9836 | 18.9836 | 2.6000 | +16.3836 |
| 60m | temperature_c | 13 | -1.0991 | 1.3498 | 0.7000 | +0.6498 |
| 6h | co2_ppm | 13 | -18.0944 | 96.9988 | 171.1538 | -74.1550 |
| 6h | par_umol_m2_s | 13 | -2.5000 | 2.5000 | 105.0769 | -102.5769 |
| 6h | relative_humidity_pct | 13 | -24.4225 | 24.4225 | 8.6231 | +15.7995 |
| 6h | temperature_c | 13 | -0.1437 | 0.5376 | 3.5846 | -3.0470 |
| 24h | co2_ppm | 13 | -254.1647 | 254.1647 | 64.2308 | +189.9340 |
| 24h | par_umol_m2_s | 13 | -90.1884 | 90.1884 | 28.1538 | +62.0346 |
| 24h | relative_humidity_pct | 13 | -27.4311 | 27.4311 | 6.3077 | +21.1234 |
| 24h | temperature_c | 13 | -1.4247 | 1.4412 | 1.4385 | +0.0027 |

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
| reference | 5m | co2_ppm | 1 | -26.6746 | 26.6746 | 10.0000 | +16.6746 |
| reference | 5m | par_umol_m2_s | 1 | -24.8791 | 24.8791 | 7.0000 | +17.8791 |
| reference | 5m | relative_humidity_pct | 1 | -6.8307 | 6.8307 | 0.1000 | +6.7307 |
| reference | 5m | temperature_c | 1 | +1.0499 | 1.0499 | 0.2000 | +0.8499 |
| reference | 30m | co2_ppm | 1 | -102.2450 | 102.2450 | 14.0000 | +88.2450 |
| reference | 30m | par_umol_m2_s | 1 | -34.6825 | 34.6825 | 64.0000 | -29.3175 |
| reference | 30m | relative_humidity_pct | 1 | -6.2916 | 6.2916 | 3.7000 | +2.5916 |
| reference | 30m | temperature_c | 1 | -0.3856 | 0.3856 | 0.1000 | +0.2856 |
| reference | 60m | co2_ppm | 1 | -253.0444 | 253.0444 | 140.0000 | +113.0444 |
| reference | 60m | par_umol_m2_s | 1 | -18.3399 | 18.3399 | 82.0000 | -63.6601 |
| reference | 60m | relative_humidity_pct | 1 | -12.4208 | 12.4208 | 1.4000 | +11.0208 |
| reference | 60m | temperature_c | 1 | -2.7693 | 2.7693 | 0.5000 | +2.2693 |
| reference | 6h | co2_ppm | 1 | -150.7094 | 150.7094 | 252.0000 | -101.2906 |
| reference | 6h | par_umol_m2_s | 1 | -4.5000 | 4.5000 | 31.0000 | -26.5000 |
| reference | 6h | relative_humidity_pct | 1 | -28.4351 | 28.4351 | 2.4000 | +26.0351 |
| reference | 6h | temperature_c | 1 | +0.7319 | 0.7319 | 1.2000 | -0.4681 |
| reference | 24h | co2_ppm | 1 | -207.1785 | 207.1785 | 228.0000 | -20.8215 |
| reference | 24h | par_umol_m2_s | 1 | -36.2657 | 36.2657 | 6.0000 | +30.2657 |
| reference | 24h | relative_humidity_pct | 1 | -31.8570 | 31.8570 | 10.0000 | +21.8570 |
| reference | 24h | temperature_c | 1 | -2.3193 | 2.3193 | 3.6000 | -1.2807 |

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
| reference | 5m | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| reference | 5m | energy_screen_position_pct | 1 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| reference | 5m | led_activation_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| reference | 5m | roof_leeward_opening_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| reference | 5m | roof_windward_opening_pct | 1 | -0.1000 | 0.1000 | 0.5000 | -0.4000 |
| reference | 30m | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| reference | 30m | energy_screen_position_pct | 1 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| reference | 30m | led_activation_pct | 1 | +0.0000 | 0.0000 | 37.5000 | -37.5000 |
| reference | 30m | roof_leeward_opening_pct | 1 | -16.2000 | 16.2000 | 16.2000 | +0.0000 |
| reference | 30m | roof_windward_opening_pct | 1 | +0.0000 | 0.0000 | 0.6000 | -0.6000 |
| reference | 60m | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| reference | 60m | energy_screen_position_pct | 1 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| reference | 60m | led_activation_pct | 1 | +0.0000 | 0.0000 | 37.5000 | -37.5000 |
| reference | 60m | roof_leeward_opening_pct | 1 | +11.8000 | 11.8000 | 0.0000 | +11.8000 |
| reference | 60m | roof_windward_opening_pct | 1 | +0.0000 | 0.0000 | 0.6000 | -0.6000 |
| reference | 6h | blackout_screen_position_pct | 1 | +0.1000 | 0.1000 | 99.7000 | -99.6000 |
| reference | 6h | energy_screen_position_pct | 1 | -56.1000 | 56.1000 | 98.0000 | -41.9000 |
| reference | 6h | led_activation_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| reference | 6h | roof_leeward_opening_pct | 1 | -0.4000 | 0.4000 | 1.6000 | -1.2000 |
| reference | 6h | roof_windward_opening_pct | 1 | +0.0000 | 0.0000 | 0.6000 | -0.6000 |
| reference | 24h | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| reference | 24h | energy_screen_position_pct | 1 | -0.1000 | 0.1000 | 0.0000 | +0.1000 |
| reference | 24h | led_activation_pct | 1 | +0.0000 | 0.0000 | 37.5000 | -37.5000 |
| reference | 24h | roof_leeward_opening_pct | 1 | -4.4462 | 4.4462 | 15.8000 | -11.3538 |
| reference | 24h | roof_windward_opening_pct | 1 | +2.9538 | 2.9538 | 7.8000 | -4.8462 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 10 | 111.1643 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 10 | 123.5164 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 10 | 3.7436 |
| 5m | candidate_action_change | changed | temperature_c | 10 | 2.1609 |
| 5m | candidate_action_change | unchanged | co2_ppm | 3 | 73.7808 |
| 5m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 52.0962 |
| 5m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 2.0431 |
| 5m | candidate_action_change | unchanged | temperature_c | 3 | 1.0401 |
| 5m | observed_action_change | changed | co2_ppm | 5 | 125.4371 |
| 5m | observed_action_change | changed | par_umol_m2_s | 5 | 82.5988 |
| 5m | observed_action_change | changed | relative_humidity_pct | 5 | 3.6863 |
| 5m | observed_action_change | changed | temperature_c | 5 | 2.4675 |
| 5m | observed_action_change | unchanged | co2_ppm | 8 | 88.2249 |
| 5m | observed_action_change | unchanged | par_umol_m2_s | 8 | 122.3073 |
| 5m | observed_action_change | unchanged | relative_humidity_pct | 8 | 3.1417 |
| 5m | observed_action_change | unchanged | temperature_c | 8 | 1.5491 |
| 5m | solar_regime | sunlit | co2_ppm | 13 | 102.5373 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 13 | 107.0348 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 13 | 3.3512 |
| 5m | solar_regime | sunlit | temperature_c | 13 | 1.9023 |
| 30m | candidate_action_change | changed | co2_ppm | 10 | 206.2486 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 10 | 104.0125 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 10 | 13.0016 |
| 30m | candidate_action_change | changed | temperature_c | 10 | 2.2881 |
| 30m | candidate_action_change | unchanged | co2_ppm | 3 | 214.3378 |
| 30m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 36.8867 |
| 30m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 14.7094 |
| 30m | candidate_action_change | unchanged | temperature_c | 3 | 1.5625 |
| 30m | observed_action_change | changed | co2_ppm | 8 | 241.6332 |
| 30m | observed_action_change | changed | par_umol_m2_s | 8 | 83.6119 |
| 30m | observed_action_change | changed | relative_humidity_pct | 8 | 16.2583 |
| 30m | observed_action_change | changed | temperature_c | 8 | 2.1917 |
| 30m | observed_action_change | unchanged | co2_ppm | 5 | 154.4868 |
| 30m | observed_action_change | unchanged | par_umol_m2_s | 5 | 96.3780 |
| 30m | observed_action_change | unchanged | relative_humidity_pct | 5 | 8.8156 |
| 30m | observed_action_change | unchanged | temperature_c | 5 | 2.0070 |
| 30m | solar_regime | sunlit | co2_ppm | 13 | 208.1154 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 13 | 88.5219 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 13 | 13.3957 |
| 30m | solar_regime | sunlit | temperature_c | 13 | 2.1207 |
| 60m | candidate_action_change | changed | co2_ppm | 10 | 212.8340 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 10 | 73.5615 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 10 | 19.0806 |
| 60m | candidate_action_change | changed | temperature_c | 10 | 1.2456 |
| 60m | candidate_action_change | unchanged | co2_ppm | 3 | 240.6672 |
| 60m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 16.6266 |
| 60m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 18.6602 |
| 60m | candidate_action_change | unchanged | temperature_c | 3 | 1.6974 |
| 60m | observed_action_change | changed | co2_ppm | 11 | 218.0768 |
| 60m | observed_action_change | changed | par_umol_m2_s | 11 | 69.5352 |
| 60m | observed_action_change | changed | relative_humidity_pct | 11 | 19.9002 |
| 60m | observed_action_change | changed | temperature_c | 11 | 1.2521 |
| 60m | observed_action_change | unchanged | co2_ppm | 2 | 225.7485 |
| 60m | observed_action_change | unchanged | par_umol_m2_s | 2 | 10.3041 |
| 60m | observed_action_change | unchanged | relative_humidity_pct | 2 | 13.9425 |
| 60m | observed_action_change | unchanged | temperature_c | 2 | 1.8877 |
| 60m | solar_regime | low_or_dark | co2_ppm | 3 | 145.6954 |
| 60m | solar_regime | low_or_dark | par_umol_m2_s | 3 | 9.3393 |
| 60m | solar_regime | low_or_dark | relative_humidity_pct | 3 | 11.7176 |
| 60m | solar_regime | low_or_dark | temperature_c | 3 | 0.8805 |
| 60m | solar_regime | sunlit | co2_ppm | 10 | 241.3255 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 10 | 75.7477 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 10 | 21.1634 |
| 60m | solar_regime | sunlit | temperature_c | 10 | 1.4906 |
| 6h | candidate_action_change | changed | co2_ppm | 13 | 96.9988 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 13 | 2.5000 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 13 | 24.4225 |
| 6h | candidate_action_change | changed | temperature_c | 13 | 0.5376 |
| 6h | observed_action_change | changed | co2_ppm | 13 | 96.9988 |
| 6h | observed_action_change | changed | par_umol_m2_s | 13 | 2.5000 |
| 6h | observed_action_change | changed | relative_humidity_pct | 13 | 24.4225 |
| 6h | observed_action_change | changed | temperature_c | 13 | 0.5376 |
| 6h | solar_regime | low_or_dark | co2_ppm | 13 | 96.9988 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 13 | 2.5000 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 13 | 24.4225 |
| 6h | solar_regime | low_or_dark | temperature_c | 13 | 0.5376 |
| 24h | candidate_action_change | changed | co2_ppm | 13 | 254.1647 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 13 | 90.1884 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 13 | 27.4311 |
| 24h | candidate_action_change | changed | temperature_c | 13 | 1.4412 |
| 24h | observed_action_change | changed | co2_ppm | 13 | 254.1647 |
| 24h | observed_action_change | changed | par_umol_m2_s | 13 | 90.1884 |
| 24h | observed_action_change | changed | relative_humidity_pct | 13 | 27.4311 |
| 24h | observed_action_change | changed | temperature_c | 13 | 1.4412 |
| 24h | solar_regime | sunlit | co2_ppm | 13 | 254.1647 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 13 | 90.1884 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 13 | 27.4311 |
| 24h | solar_regime | sunlit | temperature_c | 13 | 1.4412 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes cover 4 of 6 teams: agrifusion, ideas, mugrow, reference. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r36.json`
