# B7 多起点自由运行中期指标

> 仅为运行中检查点的描述性筛查；不是 B7 验证、模型晋级或全队结论。

- 捕获时间（UTC）：`2026-10-01T17:57:12.687171+00:00`
- 已完成起点：`10/24`
- 已覆盖团队：`agrifusion, ideas, mugrow`（共 3/6 个）
- 起点列表：`agrifusion/origin_1, agrifusion/origin_2, agrifusion/origin_3, agrifusion/origin_4, ideas/origin_1, ideas/origin_2, ideas/origin_3, ideas/origin_4, mugrow/origin_1, mugrow/origin_2`
- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`accf8288fab1aed78aa892186fb4498ac1061db77b36fc812079b7b794ff0293`
- 对照基线：初始状态保持（persistence）；不是使用天气预报和预测动作的运营基线。

| 时距 | 变量 | n | 候选偏差 | 候选 MAE | 初始状态保持 MAE | 候选−基线 |
|---|---|---:|---:|---:|---:|---:|
| 5m | co2_ppm | 10 | -123.1802 | 123.1802 | 29.3000 | +93.8802 |
| 5m | par_umol_m2_s | 10 | -94.1900 | 94.1900 | 8.2000 | +85.9900 |
| 5m | relative_humidity_pct | 10 | -1.2443 | 3.3147 | 1.1100 | +2.2047 |
| 5m | temperature_c | 10 | -2.0723 | 2.0723 | 0.1800 | +1.8923 |
| 30m | co2_ppm | 10 | -221.6633 | 221.6633 | 37.2000 | +184.4633 |
| 30m | par_umol_m2_s | 10 | -69.6392 | 69.6392 | 9.0000 | +60.6392 |
| 30m | relative_humidity_pct | 10 | -13.0138 | 13.7102 | 1.2800 | +12.4302 |
| 30m | temperature_c | 10 | -2.0935 | 2.0935 | 0.2500 | +1.8435 |
| 60m | co2_ppm | 10 | -209.9050 | 209.9050 | 33.5000 | +176.4050 |
| 60m | par_umol_m2_s | 10 | -55.4859 | 55.4859 | 51.6000 | +3.8859 |
| 60m | relative_humidity_pct | 10 | -19.6150 | 19.6150 | 2.0000 | +17.6150 |
| 60m | temperature_c | 10 | -0.7171 | 1.0431 | 0.5300 | +0.5131 |
| 6h | co2_ppm | 10 | -10.0759 | 97.7699 | 190.8000 | -93.0301 |
| 6h | par_umol_m2_s | 10 | -1.4000 | 1.4000 | 91.7000 | -90.3000 |
| 6h | relative_humidity_pct | 10 | -26.8193 | 26.8193 | 10.6900 | +16.1293 |
| 6h | temperature_c | 10 | +0.0330 | 0.3326 | 3.8800 | -3.5474 |
| 24h | co2_ppm | 10 | -249.9245 | 249.9245 | 42.3000 | +207.6245 |
| 24h | par_umol_m2_s | 10 | -71.0962 | 71.0962 | 32.7000 | +38.3962 |
| 24h | relative_humidity_pct | 10 | -28.5301 | 28.5301 | 7.1000 | +21.4301 |
| 24h | temperature_c | 10 | -0.7316 | 0.7530 | 1.2100 | -0.4570 |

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
| mugrow | 5m | co2_ppm | 2 | -92.6186 | 92.6186 | 63.0000 | +29.6186 |
| mugrow | 5m | par_umol_m2_s | 2 | -225.9315 | 225.9315 | 10.5000 | +215.4315 |
| mugrow | 5m | relative_humidity_pct | 2 | +1.6797 | 2.4461 | 0.7000 | +1.7461 |
| mugrow | 5m | temperature_c | 2 | -3.2163 | 3.2163 | 0.3000 | +2.9163 |
| mugrow | 30m | co2_ppm | 2 | -115.5849 | 115.5849 | 109.5000 | +6.0849 |
| mugrow | 30m | par_umol_m2_s | 2 | -212.9403 | 212.9403 | 11.0000 | +201.9403 |
| mugrow | 30m | relative_humidity_pct | 2 | -8.6473 | 8.6473 | 2.5500 | +6.0973 |
| mugrow | 30m | temperature_c | 2 | -2.4585 | 2.4585 | 0.3000 | +2.1585 |
| mugrow | 60m | co2_ppm | 2 | -79.0720 | 79.0720 | 58.0000 | +21.0720 |
| mugrow | 60m | par_umol_m2_s | 2 | -200.1243 | 200.1243 | 19.0000 | +181.1243 |
| mugrow | 60m | relative_humidity_pct | 2 | -12.0268 | 12.0268 | 4.4000 | +7.6268 |
| mugrow | 60m | temperature_c | 2 | -0.7578 | 0.7578 | 1.3000 | -0.5422 |
| mugrow | 6h | co2_ppm | 2 | -9.9429 | 93.1062 | 64.0000 | +29.1062 |
| mugrow | 6h | par_umol_m2_s | 2 | -7.0000 | 7.0000 | 214.5000 | -207.5000 |
| mugrow | 6h | relative_humidity_pct | 2 | -17.4264 | 17.4264 | 14.8000 | +2.6264 |
| mugrow | 6h | temperature_c | 2 | +0.0505 | 0.5096 | 3.9500 | -3.4404 |
| mugrow | 24h | co2_ppm | 2 | -62.1013 | 62.1013 | 30.5000 | +31.6013 |
| mugrow | 24h | par_umol_m2_s | 2 | -203.4940 | 203.4940 | 49.0000 | +154.4940 |
| mugrow | 24h | relative_humidity_pct | 2 | -7.4288 | 7.4288 | 7.9000 | -0.4712 |
| mugrow | 24h | temperature_c | 2 | -1.1801 | 1.1801 | 1.4500 | -0.2699 |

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
| mugrow | 5m | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 5m | energy_screen_position_pct | 2 | +0.0000 | 0.0000 | 0.0000 | +0.0000 |
| mugrow | 5m | led_activation_pct | 2 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 5m | roof_leeward_opening_pct | 2 | -0.0000 | 6.0000 | 0.0000 | +6.0000 |
| mugrow | 5m | roof_windward_opening_pct | 2 | +2.6500 | 3.3500 | 2.6500 | +0.7000 |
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
| mugrow | 6h | roof_leeward_opening_pct | 2 | -28.7000 | 28.7000 | 12.4000 | +16.3000 |
| mugrow | 6h | roof_windward_opening_pct | 2 | +0.0000 | 0.0000 | 20.8500 | -20.8500 |
| mugrow | 24h | blackout_screen_position_pct | 2 | -0.2000 | 0.2000 | 0.0000 | +0.2000 |
| mugrow | 24h | energy_screen_position_pct | 2 | +0.0500 | 0.1500 | 28.8500 | -28.7000 |
| mugrow | 24h | led_activation_pct | 2 | -100.0000 | 100.0000 | 0.0000 | +100.0000 |
| mugrow | 24h | roof_leeward_opening_pct | 2 | -15.0502 | 15.0502 | 12.0000 | +3.0502 |
| mugrow | 24h | roof_windward_opening_pct | 2 | -7.3502 | 7.3502 | 11.2500 | -3.8998 |

## 环境状态误差分层（仅候选 MAE）

太阳辐射阈值和动作变化判据为分析者定义；各分组可重叠，样本数是起点端点数。

| 时距 | 分层维度 | 分组 | 变量 | n | 候选 MAE |
|---|---|---|---|---:|---:|
| 5m | candidate_action_change | changed | co2_ppm | 7 | 144.3513 |
| 5m | candidate_action_change | changed | par_umol_m2_s | 7 | 112.2301 |
| 5m | candidate_action_change | changed | relative_humidity_pct | 7 | 3.8597 |
| 5m | candidate_action_change | changed | temperature_c | 7 | 2.5147 |
| 5m | candidate_action_change | unchanged | co2_ppm | 3 | 73.7808 |
| 5m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 52.0962 |
| 5m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 2.0431 |
| 5m | candidate_action_change | unchanged | temperature_c | 3 | 1.0401 |
| 5m | observed_action_change | changed | co2_ppm | 5 | 125.4371 |
| 5m | observed_action_change | changed | par_umol_m2_s | 5 | 82.5988 |
| 5m | observed_action_change | changed | relative_humidity_pct | 5 | 3.6863 |
| 5m | observed_action_change | changed | temperature_c | 5 | 2.4675 |
| 5m | observed_action_change | unchanged | co2_ppm | 5 | 120.9232 |
| 5m | observed_action_change | unchanged | par_umol_m2_s | 5 | 105.7811 |
| 5m | observed_action_change | unchanged | relative_humidity_pct | 5 | 2.9431 |
| 5m | observed_action_change | unchanged | temperature_c | 5 | 1.6772 |
| 5m | solar_regime | sunlit | co2_ppm | 10 | 123.1802 |
| 5m | solar_regime | sunlit | par_umol_m2_s | 10 | 94.1900 |
| 5m | solar_regime | sunlit | relative_humidity_pct | 10 | 3.3147 |
| 5m | solar_regime | sunlit | temperature_c | 10 | 2.0723 |
| 30m | candidate_action_change | changed | co2_ppm | 7 | 224.8028 |
| 30m | candidate_action_change | changed | par_umol_m2_s | 7 | 83.6760 |
| 30m | candidate_action_change | changed | relative_humidity_pct | 7 | 13.2821 |
| 30m | candidate_action_change | changed | temperature_c | 7 | 2.3210 |
| 30m | candidate_action_change | unchanged | co2_ppm | 3 | 214.3378 |
| 30m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 36.8867 |
| 30m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 14.7094 |
| 30m | candidate_action_change | unchanged | temperature_c | 3 | 1.5625 |
| 30m | observed_action_change | changed | co2_ppm | 6 | 262.4701 |
| 30m | observed_action_change | changed | par_umol_m2_s | 6 | 68.6397 |
| 30m | observed_action_change | changed | relative_humidity_pct | 6 | 16.8910 |
| 30m | observed_action_change | changed | temperature_c | 6 | 2.3131 |
| 30m | observed_action_change | unchanged | co2_ppm | 4 | 160.4532 |
| 30m | observed_action_change | unchanged | par_umol_m2_s | 4 | 71.1385 |
| 30m | observed_action_change | unchanged | relative_humidity_pct | 4 | 8.9391 |
| 30m | observed_action_change | unchanged | temperature_c | 4 | 1.7640 |
| 30m | solar_regime | sunlit | co2_ppm | 10 | 221.6633 |
| 30m | solar_regime | sunlit | par_umol_m2_s | 10 | 69.6392 |
| 30m | solar_regime | sunlit | relative_humidity_pct | 10 | 13.7102 |
| 30m | solar_regime | sunlit | temperature_c | 10 | 2.0935 |
| 60m | candidate_action_change | changed | co2_ppm | 7 | 196.7212 |
| 60m | candidate_action_change | changed | par_umol_m2_s | 7 | 72.1399 |
| 60m | candidate_action_change | changed | relative_humidity_pct | 7 | 20.0242 |
| 60m | candidate_action_change | changed | temperature_c | 7 | 0.7627 |
| 60m | candidate_action_change | unchanged | co2_ppm | 3 | 240.6672 |
| 60m | candidate_action_change | unchanged | par_umol_m2_s | 3 | 16.6266 |
| 60m | candidate_action_change | unchanged | relative_humidity_pct | 3 | 18.6602 |
| 60m | candidate_action_change | unchanged | temperature_c | 3 | 1.6974 |
| 60m | observed_action_change | changed | co2_ppm | 8 | 205.9441 |
| 60m | observed_action_change | changed | par_umol_m2_s | 8 | 66.7814 |
| 60m | observed_action_change | changed | relative_humidity_pct | 8 | 21.0331 |
| 60m | observed_action_change | changed | temperature_c | 8 | 0.8320 |
| 60m | observed_action_change | unchanged | co2_ppm | 2 | 225.7485 |
| 60m | observed_action_change | unchanged | par_umol_m2_s | 2 | 10.3041 |
| 60m | observed_action_change | unchanged | relative_humidity_pct | 2 | 13.9425 |
| 60m | observed_action_change | unchanged | temperature_c | 2 | 1.8877 |
| 60m | solar_regime | low_or_dark | co2_ppm | 2 | 113.8732 |
| 60m | solar_regime | low_or_dark | par_umol_m2_s | 2 | 9.7870 |
| 60m | solar_regime | low_or_dark | relative_humidity_pct | 2 | 7.1031 |
| 60m | solar_regime | low_or_dark | temperature_c | 2 | 1.0264 |
| 60m | solar_regime | sunlit | co2_ppm | 8 | 233.9129 |
| 60m | solar_regime | sunlit | par_umol_m2_s | 8 | 66.9106 |
| 60m | solar_regime | sunlit | relative_humidity_pct | 8 | 22.7429 |
| 60m | solar_regime | sunlit | temperature_c | 8 | 1.0473 |
| 6h | candidate_action_change | changed | co2_ppm | 10 | 97.7699 |
| 6h | candidate_action_change | changed | par_umol_m2_s | 10 | 1.4000 |
| 6h | candidate_action_change | changed | relative_humidity_pct | 10 | 26.8193 |
| 6h | candidate_action_change | changed | temperature_c | 10 | 0.3326 |
| 6h | observed_action_change | changed | co2_ppm | 10 | 97.7699 |
| 6h | observed_action_change | changed | par_umol_m2_s | 10 | 1.4000 |
| 6h | observed_action_change | changed | relative_humidity_pct | 10 | 26.8193 |
| 6h | observed_action_change | changed | temperature_c | 10 | 0.3326 |
| 6h | solar_regime | low_or_dark | co2_ppm | 10 | 97.7699 |
| 6h | solar_regime | low_or_dark | par_umol_m2_s | 10 | 1.4000 |
| 6h | solar_regime | low_or_dark | relative_humidity_pct | 10 | 26.8193 |
| 6h | solar_regime | low_or_dark | temperature_c | 10 | 0.3326 |
| 24h | candidate_action_change | changed | co2_ppm | 10 | 249.9245 |
| 24h | candidate_action_change | changed | par_umol_m2_s | 10 | 71.0962 |
| 24h | candidate_action_change | changed | relative_humidity_pct | 10 | 28.5301 |
| 24h | candidate_action_change | changed | temperature_c | 10 | 0.7530 |
| 24h | observed_action_change | changed | co2_ppm | 10 | 249.9245 |
| 24h | observed_action_change | changed | par_umol_m2_s | 10 | 71.0962 |
| 24h | observed_action_change | changed | relative_humidity_pct | 10 | 28.5301 |
| 24h | observed_action_change | changed | temperature_c | 10 | 0.7530 |
| 24h | solar_regime | sunlit | co2_ppm | 10 | 249.9245 |
| 24h | solar_regime | sunlit | par_umol_m2_s | 10 | 71.0962 |
| 24h | solar_regime | sunlit | relative_humidity_pct | 10 | 28.5301 |
| 24h | solar_regime | sunlit | temperature_c | 10 | 0.7530 |

## 解释边界

- 检查点尚未完成；这些数据不是 B7 验证或模型晋级证据。
- Completed episodes cover 3 of 6 teams: agrifusion, ideas, mugrow. 这是不完整样本，不能代表完整六团队结果。
- 每个 `n` 是已完成起点的端点数，不是五分钟记录数。
- Solar/action strata are descriptive and analyst-defined; no untouched final-test, compartment-holdout, or assimilation result is established here.

## 相关但不可直接比较的管温初值敏感性

已有独立实验在 Mugrow 的另一段 15 分钟、3 点切片中，将首行管温读数初值与室内气温先验进行对照；温度 MAE 分别为 3.751°C 和 1.927°C。该小样本只说明预测对隐藏管温初值敏感，不证明任一初值真实，也不能直接解释本报告的自由运行残差。来源：[agc_v2_b7_pipe_initialization_sensitivity_20260918.json](../results/agc_v2_b7_pipe_initialization_sensitivity_20260918.json)。

机器结果：`docs/results/agc_v2_b7_multi_origin_progress_20261002_r28.json`
