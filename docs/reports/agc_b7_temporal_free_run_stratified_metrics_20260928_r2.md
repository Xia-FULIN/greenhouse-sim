# B7 六团队自由运行：昼夜与动作分层误差

来源：`docs/results/agc_v2_b7_temporal_free_run_screen_20260928_r1.json`；队列状态：`supplemental_all_six_teams_same_temporal_cutoff_not_compartment_holdout`；时长：24 小时。
切分状态：`retrospective_frozen_protocol_not_untouched_test_set`；模型：`experimental / hold`。

天气边界使用同一历史时段的实测天气，控制器按历史设定值运行；此分析是描述性条件筛查，不是运营天气预报、因果动作效应或未触碰测试。
每条区间在昼/夜划分中只计一次；动作划分独立交叉，因此不同动作行之间不能相加作为总样本数。RH/温度/CO₂/PAR 缺失分别计数。

| 团队 | 分层 | 区间 n | 温度 MAE °C | RH MAE 百分点 | CO₂ MAE ppm | PAR MAE μmol m⁻² s⁻¹ |
|---|---|---:|---:|---:|---:|---:|
| agrifusion | action:blackout_screen_deployed:active | 183 | 1.131 | 29.93 | 217.2 | 9.972 |
| agrifusion | action:blackout_screen_deployed:inactive | 105 | 2.223 | 18.51 | 205.3 | 96.37 |
| agrifusion | action:co2_active:active | 215 | 1.47 | 26.89 | 269.4 | 54.54 |
| agrifusion | action:co2_active:inactive | 73 | 1.704 | 22.45 | 46.33 | 2.978 |
| agrifusion | action:energy_screen_deployed:active | 222 | 1.381 | 26.94 | 221.6 | 13.11 |
| agrifusion | action:energy_screen_deployed:inactive | 66 | 2.025 | 21.81 | 183.4 | 136.9 |
| agrifusion | action:led_active:active | 92 | 0.388 | 37.91 | 346.5 | 14.82 |
| agrifusion | action:led_active:inactive | 196 | 2.064 | 20.07 | 150.1 | 53.98 |
| agrifusion | action:roof_window_open_any:active | 288 | 1.529 | 25.77 | 212.8 | 41.47 |
| agrifusion | day | 129 | 2.093 | 20.21 | 217 | 83.01 |
| agrifusion | night | 159 | 1.072 | 30.27 | 209.5 | 7.767 |
| ideas | action:blackout_screen_deployed:active | 88 | 0.9863 | 28.65 | 196.1 | 8.751 |
| ideas | action:blackout_screen_deployed:inactive | 200 | 2.549 | 17.37 | 201.2 | 124.8 |
| ideas | action:co2_active:active | 239 | 2.085 | 20.66 | 206.8 | 93.6 |
| ideas | action:co2_active:inactive | 49 | 2.009 | 21.59 | 164.8 | 68.72 |
| ideas | action:energy_screen_deployed:active | 59 | 2.091 | 24.47 | 233.1 | 46.1 |
| ideas | action:energy_screen_deployed:inactive | 229 | 2.067 | 19.87 | 191 | 100.5 |
| ideas | action:led_active:active | 68 | 0.7891 | 31.72 | 255.5 | 14.22 |
| ideas | action:led_active:inactive | 220 | 2.468 | 17.44 | 182.3 | 112.6 |
| ideas | action:roof_window_open_any:active | 108 | 2.915 | 20.47 | 231.2 | 129.9 |
| ideas | action:roof_window_open_any:inactive | 180 | 1.566 | 21.02 | 180.6 | 65.02 |
| ideas | day | 129 | 2.838 | 14.89 | 198.3 | 119.3 |
| ideas | night | 159 | 1.45 | 25.62 | 200.6 | 65.1 |
| mugrow | action:blackout_screen_deployed:active | 184 | 2.692 | 8.784 | 88.44 | 123.7 |
| mugrow | action:blackout_screen_deployed:inactive | 104 | 2.971 | 9.559 | 65.03 | 217.4 |
| mugrow | action:co2_active:active | 103 | 3.662 | 9.97 | 115.3 | 218.2 |
| mugrow | action:co2_active:inactive | 185 | 2.309 | 8.559 | 60.32 | 123.8 |
| mugrow | action:energy_screen_deployed:active | 87 | 2.088 | 6.89 | 56.96 | 150.2 |
| mugrow | action:energy_screen_deployed:inactive | 201 | 3.098 | 10 | 89.96 | 160.8 |
| mugrow | action:led_active:active | 18 | 1.188 | 21.98 | 93.04 | 42.94 |
| mugrow | action:led_active:inactive | 270 | 2.9 | 8.203 | 79.12 | 165.2 |
| mugrow | action:roof_window_open_any:active | 78 | 3.761 | 11.06 | 90.76 | 204 |
| mugrow | action:roof_window_open_any:inactive | 210 | 2.433 | 8.323 | 75.99 | 140.3 |
| mugrow | day | 129 | 3.06 | 9.454 | 73.12 | 211.9 |
| mugrow | night | 159 | 2.575 | 8.747 | 85.56 | 113.5 |
| reference | action:blackout_screen_deployed:active | 191 | 1.222 | 26.54 | 393.5 | 11.61 |
| reference | action:blackout_screen_deployed:inactive | 97 | 1.814 | 13.2 | 204.5 | 121.5 |
| reference | action:co2_active:active | 217 | 1.257 | 25.04 | 391 | 61.72 |
| reference | action:co2_active:inactive | 71 | 1.924 | 12.9 | 142.9 | 8.575 |
| reference | action:energy_screen_deployed:active | 163 | 1.118 | 28.43 | 452 | 15.91 |
| reference | action:energy_screen_deployed:inactive | 125 | 1.818 | 13.73 | 170.5 | 91.26 |
| reference | action:led_active:active | 154 | 1.017 | 29.55 | 455.8 | 14.79 |
| reference | action:led_active:inactive | 134 | 1.887 | 13.43 | 185.1 | 87.48 |
| reference | action:roof_window_open_any:active | 219 | 1.328 | 25.72 | 358.7 | 26.34 |
| reference | action:roof_window_open_any:inactive | 69 | 1.719 | 10.39 | 238.2 | 119.3 |
| reference | day | 129 | 1.881 | 14.55 | 270.4 | 97.12 |
| reference | night | 159 | 1.049 | 28.13 | 378 | 9.264 |
| tomatonuts | action:blackout_screen_deployed:active | 11 | 3.851 | 18.73 | 78.69 | 10.23 |
| tomatonuts | action:blackout_screen_deployed:inactive | 277 | 3.12 | 15.8 | 137.1 | 40.52 |
| tomatonuts | action:co2_active:active | 158 | 2.912 | 17.64 | 202.6 | 64.34 |
| tomatonuts | action:co2_active:inactive | 130 | 3.435 | 13.82 | 52.51 | 9.001 |
| tomatonuts | action:energy_screen_deployed:active | 48 | 1.523 | 31.66 | 328.8 | 161.6 |
| tomatonuts | action:energy_screen_deployed:inactive | 240 | 3.473 | 12.77 | 96.09 | 14.91 |
| tomatonuts | action:led_active:active | 98 | 4.37 | 32.02 | 140.1 | 50.64 |
| tomatonuts | action:led_active:inactive | 190 | 2.518 | 7.61 | 132.2 | 33.54 |
| tomatonuts | action:roof_window_open_any:active | 46 | 2.221 | 25.12 | 266.5 | 95.07 |
| tomatonuts | action:roof_window_open_any:inactive | 242 | 3.324 | 14.17 | 109.8 | 28.77 |
| tomatonuts | day | 129 | 2.047 | 16.19 | 218.2 | 77.52 |
| tomatonuts | night | 159 | 4.041 | 15.69 | 67.29 | 8.403 |
| trigger | action:blackout_screen_deployed:active | 170 | 2.946 | 9.383 | 75.89 | 75.78 |
| trigger | action:blackout_screen_deployed:inactive | 118 | 1.356 | 11.09 | 87.35 | 84.29 |
| trigger | action:co2_active:active | 76 | 1.345 | 7.519 | 77.35 | 123.7 |
| trigger | action:co2_active:inactive | 212 | 2.635 | 11 | 81.75 | 63.35 |
| trigger | action:energy_screen_deployed:active | 229 | 2.62 | 11 | 85.07 | 65.62 |
| trigger | action:energy_screen_deployed:inactive | 59 | 1.031 | 6.545 | 63.19 | 132.2 |
| trigger | action:led_active:active | 56 | 1.607 | 15.5 | 135.1 | 41.12 |
| trigger | action:led_active:inactive | 232 | 2.46 | 8.776 | 67.42 | 88.48 |
| trigger | action:roof_window_open_any:active | 169 | 2.03 | 11.77 | 79.38 | 62.28 |
| trigger | action:roof_window_open_any:inactive | 119 | 2.671 | 7.681 | 82.3 | 103.4 |
| trigger | day | 129 | 1.835 | 9.72 | 91.63 | 98.55 |
| trigger | night | 159 | 2.667 | 10.38 | 71.63 | 63.62 |

## 方法边界

- 昼/夜按区间起始时刻实测总辐射 >0 W/m² 划分；动作 active 按区间末端候选实际输出 >0 判定。
- 分层存在强烈天气、时刻、团队与控制状态混杂；不能解释为某动作导致误差变化。
- 这只是误差定位/数据覆盖描述；不能用于筛选参数、证明控制收益或升级模型。
- 机器明细保留每队实际 trace 覆盖、缺天气数、各变量缺失数和逐层偏差/RMSE。

