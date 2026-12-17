# B7 回顾性隔间留出自由运行筛查

`ideas` 和 `trigger` 是切分注册表预先登记的隔间留出团队。本结果在共同截止点连续运行 24 小时，覆盖 5 分钟、30 分钟、1 小时、6 小时和 24 小时。

该切分是在查看过全季数据后冻结的，因此是 retrospective compartment holdout screen，不是 untouched final test。天气使用未来实测值作为条件边界，后续实测执行器没有回放；不代表可部署天气预报或最终模型验证。

## 两队端点误差汇总

下表在每个预测时距分别汇总两队各一个端点残差（`n=2`），并与保持起点温度、RH、CO₂和 PAR 不变的 persistence 基线比较。它们是两个留出隔间的描述性指标，不是大量独立样本上的泛化置信区间。

| 时距 | 变量 | n | 候选 MAE | 候选 RMSE | persistence MAE | persistence RMSE | 候选−基线 MAE |
|---|---|---:|---:|---:|---:|---:|---:|
| 5m | temperature_c | 2 | 2.3028 | 2.7462 | 0.05 | 0.070711 | +2.2528 |
| 5m | rh_pct | 2 | 9.154 | 9.2498 | 0.35 | 0.49497 | +8.804 |
| 5m | co2_ppm | 2 | 256.75 | 258.48 | 14 | 15.652 | +242.75 |
| 5m | par_umol_m2_s | 2 | 85.878 | 118.35 | 4.5 | 4.5277 | +81.378 |
| 30m | temperature_c | 2 | 1.7185 | 1.8695 | 0.1 | 0.1 | +1.6185 |
| 30m | rh_pct | 2 | 20.839 | 20.999 | 2.6 | 2.8231 | +18.239 |
| 30m | co2_ppm | 2 | 319.59 | 326.71 | 33 | 44.598 | +286.59 |
| 30m | par_umol_m2_s | 2 | 18.395 | 23.19 | 5 | 5 | +13.395 |
| 60m | temperature_c | 2 | 1.1451 | 1.2613 | 0.2 | 0.2 | +0.94514 |
| 60m | rh_pct | 2 | 24.753 | 25.422 | 4.05 | 4.3732 | +20.703 |
| 60m | co2_ppm | 2 | 242.37 | 250.71 | 111 | 114.24 | +131.37 |
| 60m | par_umol_m2_s | 2 | 14.075 | 15.725 | 7 | 7 | +7.0754 |
| 6h | temperature_c | 2 | 0.62828 | 0.78502 | 3.45 | 3.4504 | -2.8217 |
| 6h | rh_pct | 2 | 21.332 | 21.594 | 11.5 | 11.528 | +9.8319 |
| 6h | co2_ppm | 2 | 16.862 | 18.151 | 198.5 | 210.32 | -181.64 |
| 6h | par_umol_m2_s | 2 | 0 | 0 | 155 | 156.16 | -155 |
| 24h | temperature_c | 2 | 1.988 | 2.0745 | 3 | 3.4482 | -1.012 |
| 24h | rh_pct | 2 | 19.764 | 24.417 | 18.15 | 19.039 | +1.6141 |
| 24h | co2_ppm | 2 | 210.82 | 249.25 | 138.5 | 169.38 | +72.318 |
| 24h | par_umol_m2_s | 2 | 42.023 | 56.466 | 43.5 | 48.974 | -1.4772 |

## 各团队端点残差（候选值 − 观测值）

以下是单一起点自由运行在各时距终点的有符号残差，不是 RMSE；PAR 夜间接近零时误差的解释也不同于日间光照条件。

| 团队 | 时距 | 变量 | 候选残差 | persistence 残差 |
|---|---|---:|---:|---:|
| ideas | 5m | temperature_c | -3.799 | -0.1 |
| ideas | 5m | rh_pct | -7.8258 | 1.4211e-14 |
| ideas | 5m | co2_ppm | -286.55 | 21 |
| ideas | 5m | par_umol_m2_s | -167.31 | 5 |
| ideas | 30m | temperature_c | -2.4547 | 0.1 |
| ideas | 30m | rh_pct | -23.424 | -1.5 |
| ideas | 30m | co2_ppm | -387.43 | 3 |
| ideas | 30m | par_umol_m2_s | -32.517 | -5 |
| ideas | 60m | temperature_c | -0.61652 | 0.2 |
| ideas | 60m | rh_pct | -30.545 | -2.4 |
| ideas | 60m | co2_ppm | -306.5 | 84 |
| ideas | 60m | par_umol_m2_s | -21.087 | 7 |
| ideas | 6h | temperature_c | 0.15761 | 3.5 |
| ideas | 6h | rh_pct | -24.685 | -10.7 |
| ideas | 6h | co2_ppm | 23.58 | 129 |
| ideas | 6h | par_umol_m2_s | 0 | 174 |
| ideas | 24h | temperature_c | -2.5808 | -4.7 |
| ideas | 24h | rh_pct | -34.103 | 12.4 |
| ideas | 24h | co2_ppm | -343.79 | 41 |
| ideas | 24h | par_umol_m2_s | -79.739 | 21 |
| trigger | 5m | temperature_c | -0.80655 | 0 |
| trigger | 5m | rh_pct | -10.482 | -0.7 |
| trigger | 5m | co2_ppm | -226.96 | -7 |
| trigger | 5m | par_umol_m2_s | 4.4484 | 4 |
| trigger | 30m | temperature_c | -0.98236 | 0.1 |
| trigger | 30m | rh_pct | -18.255 | -3.7 |
| trigger | 30m | co2_ppm | -251.76 | 63 |
| trigger | 30m | par_umol_m2_s | -4.273 | -5 |
| trigger | 60m | temperature_c | -1.6738 | 0.2 |
| trigger | 60m | rh_pct | -18.961 | -5.7 |
| trigger | 60m | co2_ppm | -178.25 | 138 |
| trigger | 60m | par_umol_m2_s | 7.0641 | 7 |
| trigger | 6h | temperature_c | -1.0989 | 3.4 |
| trigger | 6h | rh_pct | -17.979 | -12.3 |
| trigger | 6h | co2_ppm | -10.144 | 268 |
| trigger | 6h | par_umol_m2_s | 0 | 136 |
| trigger | 24h | temperature_c | -1.3952 | -1.3 |
| trigger | 24h | rh_pct | -5.4256 | 23.9 |
| trigger | 24h | co2_ppm | -77.843 | 236 |
| trigger | 24h | par_umol_m2_s | 4.3065 | -66 |

persistence 只保持起点观测，不代表生产控制策略。所有候选区间均由候选动作动态推进，没有回放未来实测执行器；质量、热量和水量闭合只说明本次数值账本闭合，不证明方程真实或参数已识别。

模型状态：`experimental`；晋级状态：`hold`。
