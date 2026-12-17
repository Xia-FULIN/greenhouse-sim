# AGC 六团队表面水膜候选敏感性检查

运行时间（UTC）：`2026-09-19T01:29:31.249024+00:00`。
窗口按六团队共同五分钟覆盖的 10%、50%、90%日历位置预先选择，每个窗口只运行一个连续区间；没有根据结果挑选窗口。

## 状态

本实验只比较默认瞬时排水、干膜候选和湿膜候选。膜面初始库存与排水时间是隐藏状态分析者情景，不是 AGC 观测或校准参数；不据此选择模型。状态保持 `experimental / hold`。

## 结果摘要

| 窗口 | 团队 | 情景 | 状态 | 温度 MAE | RH MAE | CO₂ MAE | 最大守恒残差 |
|---|---|---|---|---:|---:|---:|---:|
| W1 | tomatonuts | instant_drainage | completed | 0.20834 | 1.5187 | 1.6388 | 1.69e-09 |
| W1 | tomatonuts | film_dry_initial | completed | 0.20834 | 1.5187 | 1.6388 | 1.69e-09 |
| W1 | tomatonuts | film_wet_initial | completed | 0.20834 | 1.5171 | 1.6387 | 1.27e-09 |
| W1 | mugrow | instant_drainage | completed | 4.824 | 3.2328 | 19.212 | 1.38e-09 |
| W1 | mugrow | film_dry_initial | completed | 4.824 | 3.2328 | 19.212 | 1.38e-09 |
| W1 | mugrow | film_wet_initial | completed | 4.824 | 3.2346 | 19.212 | 1.11e-09 |
| W1 | agrifusion | instant_drainage | completed | 0.48524 | 2.6494 | 0.621 | 1.28e-09 |
| W1 | agrifusion | film_dry_initial | completed | 0.48524 | 2.6494 | 0.621 | 1.28e-09 |
| W1 | agrifusion | film_wet_initial | completed | 0.49394 | 2.1706 | 0.61644 | 1.44e-09 |
| W1 | reference | instant_drainage | completed | 0.18467 | 0.31563 | 4.3473 | 1.36e-09 |
| W1 | reference | film_dry_initial | completed | 0.18467 | 0.31563 | 4.3473 | 1.36e-09 |
| W1 | reference | film_wet_initial | completed | 0.18467 | 0.31538 | 4.3473 | 1.36e-09 |
| W1 | ideas | instant_drainage | completed | 2.2153 | 10.725 | 4.8446 | 1.33e-09 |
| W1 | ideas | film_dry_initial | completed | 2.2153 | 10.725 | 4.8446 | 1.33e-09 |
| W1 | ideas | film_wet_initial | completed | 2.2303 | 10.096 | 4.8447 | 1.43e-09 |
| W1 | trigger | instant_drainage | completed | 2.2092 | 16.304 | 0.58132 | 1.56e-09 |
| W1 | trigger | film_dry_initial | completed | 2.2092 | 16.304 | 0.58132 | 1.56e-09 |
| W1 | trigger | film_wet_initial | completed | 2.2214 | 15.783 | 0.58195 | 1.38e-09 |
| W2 | tomatonuts | instant_drainage | completed | 1.8322 | 12.091 | 48.821 | 1.7e-09 |
| W2 | tomatonuts | film_dry_initial | completed | 1.8322 | 12.091 | 48.821 | 1.7e-09 |
| W2 | tomatonuts | film_wet_initial | completed | 1.8322 | 12.086 | 48.821 | 1.63e-09 |
| W2 | mugrow | instant_drainage | completed | 2.3096 | 9.7046 | 13.083 | 1.79e-09 |
| W2 | mugrow | film_dry_initial | completed | 2.3096 | 9.7046 | 13.083 | 1.79e-09 |
| W2 | mugrow | film_wet_initial | completed | 2.3167 | 9.312 | 13.084 | 1.71e-09 |
| W2 | agrifusion | instant_drainage | completed | 0.16748 | 5.8182 | 44.545 | 1.65e-09 |
| W2 | agrifusion | film_dry_initial | completed | 0.16748 | 5.8182 | 44.545 | 1.65e-09 |
| W2 | agrifusion | film_wet_initial | completed | 0.15105 | 5.1419 | 44.446 | 1.84e-09 |
| W2 | reference | instant_drainage | completed | 0.29663 | 9.853 | 70.155 | 1.85e-09 |
| W2 | reference | film_dry_initial | completed | 0.29663 | 9.853 | 70.155 | 1.85e-09 |
| W2 | reference | film_wet_initial | completed | 0.29663 | 9.8503 | 70.155 | 1.88e-09 |
| W2 | ideas | instant_drainage | completed | 0.22268 | 3.1252 | 1.1908 | 1.98e-09 |
| W2 | ideas | film_dry_initial | completed | 0.22268 | 3.1252 | 1.1908 | 1.98e-09 |
| W2 | ideas | film_wet_initial | completed | 0.22268 | 3.1232 | 1.1908 | 1.48e-09 |
| W2 | trigger | instant_drainage | completed | 0.70524 | 8.4358 | 48.721 | 1.33e-09 |
| W2 | trigger | film_dry_initial | completed | 0.70524 | 8.4358 | 48.721 | 1.33e-09 |
| W2 | trigger | film_wet_initial | completed | 0.70524 | 8.4342 | 48.721 | 1.57e-09 |
| W3 | tomatonuts | instant_drainage | completed | 0.45957 | 0.52198 | 1.4043 | 2.31e-09 |
| W3 | tomatonuts | film_dry_initial | completed | 0.45957 | 0.52198 | 1.4043 | 2.31e-09 |
| W3 | tomatonuts | film_wet_initial | completed | 0.45957 | 0.52423 | 1.4044 | 2.65e-09 |
| W3 | mugrow | instant_drainage | completed | 3.9213 | 3.0466 | 15.751 | 2.73e-09 |
| W3 | mugrow | film_dry_initial | completed | 3.9213 | 3.0466 | 15.751 | 2.73e-09 |
| W3 | mugrow | film_wet_initial | completed | 3.9213 | 3.0546 | 15.751 | 2.34e-09 |
| W3 | agrifusion | instant_drainage | completed | 5.9513 | 6.9025 | 225.23 | 1.56e-09 |
| W3 | agrifusion | film_dry_initial | completed | 5.9513 | 6.9025 | 225.23 | 1.56e-09 |
| W3 | agrifusion | film_wet_initial | completed | 5.9513 | 6.893 | 225.23 | 1.72e-09 |
| W3 | reference | instant_drainage | completed | 4.3699 | 1.2345 | 166.55 | 1.86e-09 |
| W3 | reference | film_dry_initial | completed | 4.3699 | 1.2345 | 166.55 | 1.86e-09 |
| W3 | reference | film_wet_initial | completed | 4.3699 | 1.2413 | 166.55 | 1.82e-09 |
| W3 | ideas | instant_drainage | completed | 5.0552 | 2.5788 | 82.299 | 1.73e-09 |
| W3 | ideas | film_dry_initial | completed | 5.0552 | 2.5788 | 82.299 | 1.73e-09 |
| W3 | ideas | film_wet_initial | completed | 5.0552 | 2.5889 | 82.298 | 1.46e-09 |
| W3 | trigger | instant_drainage | completed | 4.5816 | 6.3302 | 79.308 | 1.62e-09 |
| W3 | trigger | film_dry_initial | completed | 4.5816 | 6.3302 | 79.308 | 1.62e-09 |
| W3 | trigger | film_wet_initial | completed | 4.5816 | 6.3394 | 79.308 | 1.59e-09 |

## 解释边界

该实验只能说明候选表面库存边界在不同预先选定时间窗和团队下的数值敏感性。它不能证明膜面存在、识别排水时间、解释残差因果，也不能替代连续时间留出或隔间留出验证。任何情景改善都不触发晋级。

复跑：`python experiments/run_v2_b5_surface_film_sensitivity.py`。脚本拒绝覆盖已有 JSON/Markdown 输出。
