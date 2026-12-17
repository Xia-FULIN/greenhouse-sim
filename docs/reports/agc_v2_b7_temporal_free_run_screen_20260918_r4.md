# V2 三团队时间留出自由运行筛查（最长 24 小时）

运行时间：`2026-09-18T13:08:41.622110+00:00`。状态：`retrospective_temporal_holdout_conditional_free_run_screen`。模型状态保持 `experimental`，晋级保持 `hold`。

## 设计与边界

使用冻结回顾性 UTC 截止点 `2024-10-21T14:20:00+00:00`，对三支 temporal-validation 团队从截止点开始连续自由运行 24 小时；在 5m, 30m, 60m, 6h, 24h 时距取样。截止点物理状态和执行器观测用于初值；隐藏管温使用室内气温先验。以后每个 5 分钟区间由候选动态生成执行器，不回放后续实测动作。历史设定值按记录时刻进入候选控制器，未来实测天气按记录时刻作条件边界。

因此这不是从截止点发出的纯先验天气/控制预测：它是以未来实测天气和历史设定值计划为条件的自由运行筛查。真实 available_time/controller_read_time 未发布；分区虽冻结，但此前已检查全季，不能称为 untouched final test。

## 末端误差与 persistence 基线

每个数值是每队单一起点在指定预测时距的误差；括号内为该 horizon 纳入团队数 n。汇总是三队不加权统计，绝不是跨时间/多起点平均。

| Horizon | 变量 | 候选自由运行 MAE / RMSE | Persistence MAE / RMSE |
|---|---|---:|---:|
| 5m | 温度 (°C) | 2.007 / 2.739 (n=3) | 0.2333 / 0.3109 (n=3) |
| 5m | RH (百分点) | 2.847 / 3.364 (n=3) | 0.7 / 0.866 (n=3) |
| 5m | CO₂ (ppm) | 48.98 / 61.73 (n=3) | 8 / 8.367 (n=3) |
| 5m | PAR (µmol m⁻² s⁻¹) | 82.38 / 120.9 (n=3) | 4.667 / 5.099 (n=3) |
| 30m | 温度 (°C) | 2.385 / 2.735 (n=3) | 0.5333 / 0.5598 (n=3) |
| 30m | RH (百分点) | 5.633 / 7.282 (n=3) | 4 / 4.155 (n=3) |
| 30m | CO₂ (ppm) | 97.96 / 140.1 (n=3) | 22 / 24.7 (n=3) |
| 30m | PAR (µmol m⁻² s⁻¹) | 92.22 / 126.7 (n=3) | 5.667 / 5.686 (n=3) |
| 60m | 温度 (°C) | 1.355 / 1.523 (n=3) | 1.267 / 1.577 (n=3) |
| 60m | RH (百分点) | 9.875 / 11.11 (n=3) | 3.067 / 3.149 (n=3) |
| 60m | CO₂ (ppm) | 86.62 / 139.3 (n=3) | 71.67 / 95.59 (n=3) |
| 60m | PAR (µmol m⁻² s⁻¹) | 80.42 / 118.8 (n=3) | 7.333 / 7.439 (n=3) |
| 6h | 温度 (°C) | 2.155 / 2.323 (n=3) | 3.1 / 3.133 (n=3) |
| 6h | RH (百分点) | 10.87 / 13.81 (n=3) | 11.03 / 13.41 (n=3) |
| 6h | CO₂ (ppm) | 91.92 / 118.3 (n=3) | 124.7 / 167.6 (n=3) |
| 6h | PAR (µmol m⁻² s⁻¹) | 3 / 4.655 (n=3) | 86.67 / 120 (n=3) |
| 24h | 温度 (°C) | 1.36 / 1.393 (n=3) | 2.867 / 3.082 (n=3) |
| 24h | RH (百分点) | 28.95 / 31.92 (n=3) | 11.9 / 14.57 (n=3) |
| 24h | CO₂ (ppm) | 204.6 / 249.4 (n=3) | 85 / 111.1 (n=3) |
| 24h | PAR (µmol m⁻² s⁻¹) | 115 / 133.4 (n=3) | 157.7 / 185.2 (n=3) |

### 实测物理执行器输出误差

| Horizon | 输出通道 | 候选执行器动态 MAE (百分点) | Persistence MAE (百分点) |
|---|---|---:|---:|
| 5m | roof_leeward_opening_pct | 0.0 (n=3) | 0.0 (n=3) |
| 5m | roof_windward_opening_pct | 0.0 (n=3) | 0.0 (n=3) |
| 5m | energy_screen_position_pct | 0.10000000000000094 (n=3) | 0.0 (n=3) |
| 5m | blackout_screen_position_pct | 0.20000000000000004 (n=3) | 0.0 (n=3) |
| 5m | led_activation_pct | 33.333333333333336 (n=3) | 0.0 (n=3) |
| 30m | roof_leeward_opening_pct | 4.866666666668027 (n=3) | 8.933333333333334 (n=3) |
| 30m | roof_windward_opening_pct | 3.500000000000359 (n=3) | 6.500000000000001 (n=3) |
| 30m | energy_screen_position_pct | 0.13333333333333475 (n=3) | 0.29999999999999954 (n=3) |
| 30m | blackout_screen_position_pct | 0.20000000000000004 (n=3) | 0.0 (n=3) |
| 30m | led_activation_pct | 33.333333333333336 (n=3) | 0.0 (n=3) |
| 60m | roof_leeward_opening_pct | 27.233333333333334 (n=3) | 9.699999999999998 (n=3) |
| 60m | roof_windward_opening_pct | 11.333333333333334 (n=3) | 2.5666666666666678 (n=3) |
| 60m | energy_screen_position_pct | 0.10000000000000094 (n=3) | 0.6666666666666666 (n=3) |
| 60m | blackout_screen_position_pct | 0.20000000000000004 (n=3) | 0.0 (n=3) |
| 60m | led_activation_pct | 33.333333333333336 (n=3) | 0.0 (n=3) |
| 6h | roof_leeward_opening_pct | 30.066666666666666 (n=3) | 17.066666666666666 (n=3) |
| 6h | roof_windward_opening_pct | 3.999999999999974 (n=3) | 13.9 (n=3) |
| 6h | energy_screen_position_pct | 0.13333333333333428 (n=3) | 15.966666666666667 (n=3) |
| 6h | blackout_screen_position_pct | 12.466666666666677 (n=3) | 79.13333333333334 (n=3) |
| 6h | led_activation_pct | 0.0 (n=3) | 33.333333333333336 (n=3) |
| 24h | roof_leeward_opening_pct | 16.033333333333335 (n=3) | 10.366666666666667 (n=3) |
| 24h | roof_windward_opening_pct | 8.694507745721983 (n=3) | 10.733333333333334 (n=3) |
| 24h | energy_screen_position_pct | 0.10000000000000002 (n=3) | 45.86666666666667 (n=3) |
| 24h | blackout_screen_position_pct | 0.20000000000000004 (n=3) | 0.0 (n=3) |
| 24h | led_activation_pct | 33.333333333333336 (n=3) | 33.333333333333336 (n=3) |

逐团队在三个时距的预测值、观测值、残差、五个公开实际执行器输出的误差、完整 12 段命令/动作轨迹、子步数及源数据哈希见机器记录。未公开的加热阀位置、雾化实际输出和 CO₂质量流率不评分。比较候选与 persistence 只是描述性筛查；单一起点、三队、回顾性分区以及 oracle weather/setpoint schedule 均不足以作推广结论。

## 当前可得结论

该实验推进了“未来实测执行器回放”之外的证据：它在统一时间截止点初始化后连续推进 24 小时，控制动作来自 surrogate 与候选执行器动态，并在 5 分钟、30 分钟、1 小时、6 小时和 24 小时报告误差及 persistence 对照。若候选在此段落后于 persistence，应保留为负面证据，不得用调参消除而不另行冻结下一验证集。它仍不是 untouched final test，也未覆盖独立天气预报、同化运行或 compartment holdout。

复跑示例（将 N 替换为新的版本号）：`py -3.1 experiments/run_v2_b7_temporal_free_run_screen.py --output docs/results/agc_v2_b7_temporal_free_run_screen_20260918_rN.json --report docs/reports/agc_v2_b7_temporal_free_run_screen_20260918_rN.md`。已有目标将拒绝覆盖。

## 源码与数据指纹

- `experiments\run_v2_b7_temporal_free_run_screen.py`: `baa008f0ed444936cfe60be1b64b162e7f606219dc18ec0999d12ce768548db5`
- `experiments\run_v2_b7_free_run_agc_pilot.py`: `8ea7d058c154e279bfaf525d9c8d65b7fd1166fd5b8da8103e2b5cc84ca46427`
- `greenhouse_digital_twin\core\v2_runtime.py`: `059f7c0b6bd99d80f2485fc5bbc0a20b755cee6651b31c4c8ab71f774e9d14a7`
- `greenhouse_digital_twin\core\v2_closed_loop.py`: `bae7c1d2e7e04f723511ac5d983c27c9e42fbfd5ce65812c09839a59b185c44f`
- `greenhouse_digital_twin\climate\conservation_solver.py`: `d28141c3595889f1b639d607f6917d4d5a7ad9569fe3009459c8d718c905b83a`
- `greenhouse_digital_twin\data\command_adapters.py`: `c47e25e6cdae19274124238fa460d474aa9dceb4f570237216dab4072851f07c`
- `docs\data_manifest.json`: `dd97d62745f4cf3ce1c85e46961706fde842ab6a3ded03dd62ba4ddca2b19dc8`
- `docs\results\agc_calendar_split_registry_20260918.json`: `bd3f89ef6c7f94770186a2a40f168bc47db4fe767fe84fe08855efd291e38a0a`
