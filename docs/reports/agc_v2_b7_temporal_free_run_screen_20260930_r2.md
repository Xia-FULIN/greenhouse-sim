# V2 6 团队时间切分自由运行筛查（最长 24 小时）

运行时间：`2026-09-30T06:52:10.581255+00:00`。状态：`supplemental_all_six_team_conditional_free_run_screen`。模型状态保持 `experimental`，晋级保持 `hold`。

## 设计与边界

使用冻结回顾性 UTC 截止点 `2024-10-21T14:20:00+00:00`，对 6 支团队从截止点开始连续自由运行 24 小时；团队范围：`supplemental_all_six_teams_same_temporal_cutoff_not_compartment_holdout`。在 5m, 30m, 60m, 6h, 24h 时距取样。截止点物理状态和执行器观测用于初值；隐藏管温使用室内气温先验。以后每个 5 分钟区间由候选动态生成执行器，不回放后续实测动作。历史设定值按记录时刻进入候选控制器，未来实测天气按记录时刻作条件边界。

因此这不是从截止点发出的纯先验天气/控制预测：它是以未来实测天气和历史设定值计划为条件的自由运行筛查。真实 available_time/controller_read_time 未发布；分区虽冻结，但此前已检查全季，不能称为 untouched final test。

## 末端误差与 persistence 基线

每个数值是每队单一起点在指定预测时距的误差；括号内为该 horizon 纳入团队数 n。汇总是所选 6 队不加权统计，绝不是跨时间/多起点平均；同截止点六队扩展不是独立隔间留出。

| Horizon | 变量 | 候选自由运行 MAE / RMSE | Persistence MAE / RMSE |
|---|---|---:|---:|
| 5m | 温度 (°C) | 1.951 / 2.467 (n=6) | 0.1667 / 0.238 (n=6) |
| 5m | RH (百分点) | 5.768 / 6.559 (n=6) | 0.4833 / 0.677 (n=6) |
| 5m | CO₂ (ppm) | 122.9 / 162.1 (n=6) | 10.33 / 11.55 (n=6) |
| 5m | PAR (µmol m⁻² s⁻¹) | 73.96 / 109.9 (n=6) | 5 / 5.292 (n=6) |
| 30m | 温度 (°C) | 1.673 / 1.943 (n=6) | 0.3167 / 0.4021 (n=6) |
| 30m | RH (百分点) | 12.23 / 14.72 (n=6) | 3.483 / 3.684 (n=6) |
| 30m | CO₂ (ppm) | 182.3 / 226.5 (n=6) | 24.33 / 31.63 (n=6) |
| 30m | PAR (µmol m⁻² s⁻¹) | 58.02 / 91.65 (n=6) | 15.17 / 26.59 (n=6) |
| 60m | 温度 (°C) | 1.237 / 1.529 (n=6) | 0.7833 / 1.139 (n=6) |
| 60m | RH (百分点) | 16.17 / 18.66 (n=6) | 3.117 / 3.414 (n=6) |
| 60m | CO₂ (ppm) | 172.2 / 207.8 (n=6) | 96.17 / 110.4 (n=6) |
| 60m | PAR (µmol m⁻² s⁻¹) | 47.96 / 84.85 (n=6) | 19.67 / 34.13 (n=6) |
| 6h | 温度 (°C) | 0.9818 / 1.415 (n=6) | 2.9 / 3.019 (n=6) |
| 6h | RH (百分点) | 23.5 / 24.64 (n=6) | 9.75 / 11.63 (n=6) |
| 6h | CO₂ (ppm) | 66.4 / 81.64 (n=6) | 170.5 / 198.4 (n=6) |
| 6h | PAR (µmol m⁻² s⁻¹) | 2.25 / 3.769 (n=6) | 100.2 / 124.5 (n=6) |
| 24h | 温度 (°C) | 1.78 / 2.167 (n=6) | 3.033 / 3.297 (n=6) |
| 24h | RH (百分点) | 27.04 / 29.67 (n=6) | 13.67 / 15.61 (n=6) |
| 24h | CO₂ (ppm) | 209.5 / 246.2 (n=6) | 126.7 / 156.2 (n=6) |
| 24h | PAR (µmol m⁻² s⁻¹) | 77.1 / 100.3 (n=6) | 94.33 / 134 (n=6) |

### 实测物理执行器输出误差

| Horizon | 输出通道 | 候选执行器动态 MAE (百分点) | Persistence MAE (百分点) |
|---|---|---:|---:|
| 5m | roof_leeward_opening_pct | 3.999999999999942 (n=6) | 0.0 (n=6) |
| 5m | roof_windward_opening_pct | 3.2500000000001283 (n=6) | 0.0 (n=6) |
| 5m | energy_screen_position_pct | 1.099999999999802 (n=6) | 0.0 (n=6) |
| 5m | blackout_screen_position_pct | 0.20000000000000004 (n=6) | 0.0 (n=6) |
| 5m | led_activation_pct | 30.0 (n=6) | 0.0 (n=6) |
| 30m | roof_leeward_opening_pct | 12.78045210238934 (n=6) | 6.6499999999999995 (n=6) |
| 30m | roof_windward_opening_pct | 3.336214564277625 (n=6) | 3.850000000000001 (n=6) |
| 30m | energy_screen_position_pct | 4.116666666665872 (n=6) | 0.14999999999999977 (n=6) |
| 30m | blackout_screen_position_pct | 0.20000000000000004 (n=6) | 0.0 (n=6) |
| 30m | led_activation_pct | 16.666666666666668 (n=6) | 6.25 (n=6) |
| 60m | roof_leeward_opening_pct | 36.36285804679516 (n=6) | 15.433333333333332 (n=6) |
| 60m | roof_windward_opening_pct | 5.82952471346189 (n=6) | 5.400000000000001 (n=6) |
| 60m | energy_screen_position_pct | 8.099999999999428 (n=6) | 0.3333333333333333 (n=6) |
| 60m | blackout_screen_position_pct | 0.20000000000000004 (n=6) | 0.0 (n=6) |
| 60m | led_activation_pct | 16.666666666666668 (n=6) | 6.25 (n=6) |
| 6h | roof_leeward_opening_pct | 31.44060393316154 (n=6) | 17.616666666666664 (n=6) |
| 6h | roof_windward_opening_pct | 0.30939606683827076 (n=6) | 10.766666666666666 (n=6) |
| 6h | energy_screen_position_pct | 25.24999999999984 (n=6) | 24.316666666666666 (n=6) |
| 6h | blackout_screen_position_pct | 22.916666666666476 (n=6) | 87.78333333333335 (n=6) |
| 6h | led_activation_pct | 0.0 (n=6) | 42.5 (n=6) |
| 24h | roof_leeward_opening_pct | 17.5336810622924 (n=6) | 13.783333333333331 (n=6) |
| 24h | roof_windward_opening_pct | 10.78899826995646 (n=6) | 13.583333333333334 (n=6) |
| 24h | energy_screen_position_pct | 15.883333333333333 (n=6) | 39.550000000000004 (n=6) |
| 24h | blackout_screen_position_pct | 0.20000000000000004 (n=6) | 0.0 (n=6) |
| 24h | led_activation_pct | 16.666666666666668 (n=6) | 36.25 (n=6) |

逐团队在所列时距的预测值、观测值、残差、五个公开实际执行器输出的误差、命令/动作轨迹、子步数及源数据哈希见机器记录。未公开的加热阀位置、雾化实际输出和 CO₂质量流率不评分。比较候选与 persistence 只是描述性筛查；单一起点、回顾性分区以及 oracle weather/setpoint schedule 均不足以作推广结论。

## 当前可得结论

该实验推进了“未来实测执行器回放”之外的证据：它在统一时间截止点初始化后连续推进，控制动作来自 surrogate 与候选执行器动态。结果仅可用于检查指定条件下的自由运行误差及 persistence 对照；本轮已经覆盖单一起点的 5m、30m、60m、6h 和 24h 时距。若候选在此段落后于 persistence，应保留为负面证据，不得用调参消除而不另行冻结下一验证集。

机器记录为全部 6 队、1,728 个五分钟区间保存了按量分类的逐步守恒残差诊断。它们检查的是中央求解器状态增量与本步已提供通量之间的离散方程闭合；这不证明通量模型完整、参数真实或温室预测正确，也不替代逐边内部交换审计。该记录的 8 个源码/数据指纹均与复核时文件一致。

尚未覆盖多起点统计、独立天气预报驱动、同化运行或 compartment holdout 的同等自由运行比较。该截止点为回顾性冻结而非 untouched final test；历史设定值的真实可用/读取时间也未知。

复跑示例（将 N 替换为新的版本号）：`py -3.1 experiments/run_v2_b7_temporal_free_run_screen.py --output docs/results/agc_v2_b7_temporal_free_run_screen_20260918_rN.json --report docs/reports/agc_v2_b7_temporal_free_run_screen_20260918_rN.md`。已有目标将拒绝覆盖。

## 源码与数据指纹

- `experiments\run_v2_b7_temporal_free_run_screen.py`: `09c2f845a8b5bf119978eb515efa8a40a9560b1f4e95b407e3db26390aef8ff4`
- `experiments\run_v2_b7_free_run_agc_pilot.py`: `1e340ee04d7474bdfb870267d9f3163a8002b272c40fbe942b56fccf81f5fe50`
- `greenhouse_digital_twin\core\v2_runtime.py`: `16a63a4edbdcfd57c4f00f1d7c7a639d2f13917e886a009c0d910d5e2099ac2a`
- `greenhouse_digital_twin\core\v2_closed_loop.py`: `e841e5ae11bb83a1eb9ef59d11310a05cd83ddc6a17075ecf5f4742a3ae89b56`
- `greenhouse_digital_twin\climate\conservation_solver.py`: `d7ef585d2082a9ee46c8dc2d1116f89fb2ca5b3dbf870407bfc7d96ad9e08024`
- `greenhouse_digital_twin\data\command_adapters.py`: `b7ee5847625c5060b51de69e65e1843eed141cac614c6107ad01a16068595b22`
- `docs\data_manifest.json`: `dd97d62745f4cf3ce1c85e46961706fde842ab6a3ded03dd62ba4ddca2b19dc8`
- `docs\results\agc_calendar_split_registry_20260918.json`: `bd3f89ef6c7f94770186a2a40f168bc47db4fe767fe84fe08855efd291e38a0a`
