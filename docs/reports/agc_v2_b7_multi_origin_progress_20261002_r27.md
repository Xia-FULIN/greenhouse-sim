# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T17:44:41.812302+00:00`
- 已完成起点：`9/24`
- 已覆盖团队：`agrifusion, ideas, mugrow`（共 3/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3, ideas/origin_4, mugrow/origin_1`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`6ed7fbe6935624ccb27c5054b6f203d4400513510c0ec3261c95a4abfbe5d13b`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 9 | -121.1163 | 121.1163 | 19.7778 | +101.3385 |
| 5m | par_umol_m2_s | 9 | -77.4954 | 77.4954 | 7.0000 | +70.4954 |
| 5m | relative_humidity_pct | 9 | -1.2974 | 3.5978 | 1.2111 | +2.3867 |
| 5m | temperature_c | 9 | -2.0618 | 2.0618 | 0.1889 | +1.8729 |
| 30m | co2_ppm | 9 | -224.1797 | 224.1797 | 19.7778 | +204.4019 |
| 30m | par_umol_m2_s | 9 | -53.9404 | 53.9404 | 8.2222 | +45.7181 |
| 30m | relative_humidity_pct | 9 | -13.1644 | 13.9382 | 1.3333 | +12.6049 |
| 30m | temperature_c | 9 | -2.1495 | 2.1495 | 0.2778 | +1.8717 |
| 60m | co2_ppm | 9 | -217.1962 | 217.1962 | 27.7778 | +189.4185 |
| 60m | par_umol_m2_s | 9 | -39.8609 | 39.8609 | 53.7778 | -13.9168 |
| 60m | relative_humidity_pct | 9 | -20.4532 | 20.4532 | 1.6667 | +18.7865 |
| 60m | temperature_c | 9 | -0.6398 | 1.0020 | 0.4444 | +0.5576 |
| 6h | co2_ppm | 9 | +0.2545 | 97.1833 | 203.0000 | -105.8167 |
| 6h | par_umol_m2_s | 9 | -0.8889 | 0.8889 | 76.8889 | -76.0000 |
| 6h | relative_humidity_pct | 9 | -27.5663 | 27.5663 | 11.0111 | +16.5552 |
| 6h | temperature_c | 9 | +0.0877 | 0.3185 | 3.8444 | -3.5260 |
| 24h | co2_ppm | 9 | -267.2821 | 267.2821 | 43.3333 | +223.9488 |
| 24h | par_umol_m2_s | 9 | -56.9997 | 56.9997 | 33.2222 | +23.7774 |
| 24h | relative_humidity_pct | 9 | -31.5998 | 31.5998 | 7.8000 | +23.7998 |
| 24h | temperature_c | 9 | -0.6492 | 0.6730 | 1.2111 | -0.5381 |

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
| mugrow | 5m | co2_ppm | 1 | -43.4819 | 43.4819 | 11.0000 | +32.4819 |
| mugrow | 5m | par_umol_m2_s | 1 | -207.4219 | 207.4219 | 2.0000 | +205.4219 |
| mugrow | 5m | relative_humidity_pct | 1 | +4.1258 | 4.1258 | 1.2000 | +2.9258 |
| mugrow | 5m | temperature_c | 1 | -4.2658 | 4.2658 | 0.5000 | +3.7658 |
| mugrow | 30m | co2_ppm | 1 | -32.1537 | 32.1537 | 25.0000 | +7.1537 |
| mugrow | 30m | par_umol_m2_s | 1 | -214.9518 | 214.9518 | 6.0000 | +208.9518 |
| mugrow | 30m | relative_humidity_pct | 1 | -5.6357 | 5.6357 | 4.3000 | +1.3357 |
| mugrow | 30m | temperature_c | 1 | -3.3277 | 3.3277 | 0.6000 | +2.7277 |
| mugrow | 60m | co2_ppm | 1 | -13.8605 | 13.8605 | 31.0000 | -17.1395 |
| mugrow | 60m | par_umol_m2_s | 1 | -204.1379 | 204.1379 | 6.0000 | +198.1379 |
| mugrow | 60m | relative_humidity_pct | 1 | -11.9829 | 11.9829 | 3.8000 | +8.1829 |
| mugrow | 60m | temperature_c | 1 | -0.1026 | 0.1026 | 1.3000 | -1.1974 |
| mugrow | 6h | co2_ppm | 1 | +83.1633 | 83.1633 | 47.0000 | +36.1633 |
| mugrow | 6h | par_umol_m2_s | 1 | -8.0000 | 8.0000 | 204.0000 | -196.0000 |
| mugrow | 6h | relative_humidity_pct | 1 | -14.7568 | 14.7568 | 21.8000 | -7.0432 |
| mugrow | 6h | temperature_c | 1 | +0.5601 | 0.5601 | 3.7000 | -3.1399 |
| mugrow | 24h | co2_ppm | 1 | -30.4966 | 30.4966 | 28.0000 | +2.4966 |
| mugrow | 24h | par_umol_m2_s | 1 | -209.0234 | 209.0234 | 70.0000 | +139.0234 |
| mugrow | 24h | relative_humidity_pct | 1 | -13.9543 | 13.9543 | 15.0000 | -1.0457 |
| mugrow | 24h | temperature_c | 1 | -0.8873 | 0.8873 | 1.7000 | -0.8127 |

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
| mugrow | 5m | blackout_screen_position_pct | 1 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 5m | energy_screen_position_pct | 1 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| mugrow | 5m | led_activation_pct | 1 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 5m | roof_leeward_opening_pct | 1 | -6.0000 | 6.0000 | 0.0000 | +6.0000 |
| mugrow | 5m | roof_windward_opening_pct | 1 | -0.7000 | 0.7000 | 5.3000 | -4.6000 |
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
| mugrow | 24h | roof_leeward_opening_pct | 1 | -30.1005 | 30.1005 | 24.0000 | +6.1005 |
| mugrow | 24h | roof_windward_opening_pct | 1 | -14.7005 | 14.7005 | 22.5000 | -7.7995 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 6 | 144.7840 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 6 | 90.1950 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 6 | 4.3752 |
| 5m | candidate_action_change | changed | temperature_c | 6 | 2.5727 |
| 5m | candidate_action_change | unchanged | co2_ppm | 3 | 73.7808 |
| 5m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 52.0962 |
| 5m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 2.0431 |
| 5m | candidate_action_change | unchanged | temperature_c | 3 | 1.0401 |
| 5m | observed_action_change | changed | co2_ppm | 5 | 125.4371 |
| 5m | observed_action_change | changed | par_umol_m2_s | 5 | 82.5988 |
| 5m | observed_action_change | changed | relative_humidity_pct | 5 | 3.6863 |
| 5m | observed_action_change | changed | temperature_c | 5 | 2.4675 |
| 5m | observed_action_change | unchanged | co2_ppm | 4 | 115.7152 |
| 5m | observed_action_change | unchanged | par_umol_m2_s | 4 | 71.1161 |
| 5m | observed_action_change | unchanged | relative_humidity_pct | 4 | 3.4872 |
| 5m | observed_action_change | unchanged | temperature_c | 4 | 1.5548 |
| 5m | solar_regime | sunlit | co2_ppm | 9 | 121.1163 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 9 | 77.4954 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 9 | 3.5978 |
| 5m | solar_regime | sunlit | temperature_c | 9 | 2.0618 |
| 30m | candidate_action_change | changed | co2_ppm | 6 | 229.1006 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 6 | 62.4672 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 6 | 13.5526 |
| 30m | candidate_action_change | changed | temperature_c | 6 | 2.4430 |
| 30m | candidate_action_change | unchanged | co2_ppm | 3 | 214.3378 |
| 30m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 36.8867 |
| 30m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 14.7094 |
| 30m | candidate_action_change | unchanged | temperature_c | 3 | 1.5625 |
| 30m | observed_action_change | changed | co2_ppm | 6 | 262.4701 |
| 30m | observed_action_change | changed | par_umol_m2_s | 6 | 68.6397 |
| 30m | observed_action_change | changed | relative_humidity_pct | 6 | 16.8910 |
| 30m | observed_action_change | changed | temperature_c | 6 | 2.3131 |
| 30m | observed_action_change | unchanged | co2_ppm | 3 | 147.5989 |
| 30m | observed_action_change | unchanged | par_umol_m2_s | 3 | 24.5417 |
| 30m | observed_action_change | unchanged | relative_humidity_pct | 3 | 8.0325 |
| 30m | observed_action_change | unchanged | temperature_c | 3 | 1.8222 |
| 30m | solar_regime | sunlit | co2_ppm | 9 | 224.1797 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 9 | 53.9404 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 9 | 13.9382 |
| 30m | solar_regime | sunlit | temperature_c | 9 | 2.1495 |
| 60m | candidate_action_change | changed | co2_ppm | 6 | 205.4608 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 6 | 51.4781 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 6 | 21.3497 |
| 60m | candidate_action_change | changed | temperature_c | 6 | 0.6543 |
| 60m | candidate_action_change | unchanged | co2_ppm | 3 | 240.6672 |
| 60m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 16.6266 |
| 60m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 18.6602 |
| 60m | candidate_action_change | unchanged | temperature_c | 3 | 1.6974 |
| 60m | observed_action_change | changed | co2_ppm | 7 | 214.7527 |
| 60m | observed_action_change | changed | par_umol_m2_s | 7 | 48.3057 |
| 60m | observed_action_change | changed | relative_humidity_pct | 7 | 22.3134 |
| 60m | observed_action_change | changed | temperature_c | 7 | 0.7489 |
| 60m | observed_action_change | unchanged | co2_ppm | 2 | 225.7485 |
| 60m | observed_action_change | unchanged | par_umol_m2_s | 2 | 10.3041 |
| 60m | observed_action_change | unchanged | relative_humidity_pct | 2 | 13.9425 |
| 60m | observed_action_change | unchanged | temperature_c | 2 | 1.8877 |
| 60m | solar_regime | low_or_dark | co2_ppm | 2 | 113.8732 |
| 60m | solar_regime | low_or_dark | par_umol_m2_s | 2 | 9.7870 |
| 60m | solar_regime | low_or_dark | relative_humidity_pct | 2 | 7.1031 |
| 60m | solar_regime | low_or_dark | temperature_c | 2 | 1.0264 |
| 60m | solar_regime | sunlit | co2_ppm | 7 | 246.7171 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 7 | 48.4535 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 7 | 24.2675 |
| 60m | solar_regime | sunlit | temperature_c | 7 | 0.9950 |
| 6h | candidate_action_change | changed | co2_ppm | 9 | 97.1833 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 9 | 0.8889 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 9 | 27.5663 |
| 6h | candidate_action_change | changed | temperature_c | 9 | 0.3185 |
| 6h | observed_action_change | changed | co2_ppm | 9 | 97.1833 |
| 6h | observed_action_change | changed | par_umol_m2_s | 9 | 0.8889 |
| 6h | observed_action_change | changed | relative_humidity_pct | 9 | 27.5663 |
| 6h | observed_action_change | changed | temperature_c | 9 | 0.3185 |
| 6h | solar_regime | low_or_dark | co2_ppm | 9 | 97.1833 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 9 | 0.8889 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 9 | 27.5663 |
| 6h | solar_regime | low_or_dark | temperature_c | 9 | 0.3185 |
| 24h | candidate_action_change | changed | co2_ppm | 9 | 267.2821 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 9 | 56.9997 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 9 | 31.5998 |
| 24h | candidate_action_change | changed | temperature_c | 9 | 0.6730 |
| 24h | observed_action_change | changed | co2_ppm | 9 | 267.2821 |
| 24h | observed_action_change | changed | par_umol_m2_s | 9 | 56.9997 |
| 24h | observed_action_change | changed | relative_humidity_pct | 9 | 31.5998 |
| 24h | observed_action_change | changed | temperature_c | 9 | 0.6730 |
| 24h | solar_regime | sunlit | co2_ppm | 9 | 267.2821 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 9 | 56.9997 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 9 | 31.5998 |
| 24h | solar_regime | sunlit | temperature_c | 9 | 0.6730 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes cover 3 of 6 teams: agrifusion, ideas, mugrow. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r27.json`
