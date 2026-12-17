# V2 6 团队时间切分自由运行筛查（最长 24 小时）

运行时间：`2026-09-18T16:28:49.141718+00:00`。状态：`supplemental_all_six_team_conditional_free_run_screen`。模型状态保持 `experimental`，晋级保持 `hold`。

## 设计与边界

使用冻结回顾性 UTC 截止点 `2024-10-21T14:20:00+00:00`，对 6 支团队从截止点开始连续自由运行 24 小时；团队范围：`supplemental_all_six_teams_same_temporal_cutoff_not_compartment_holdout`。在 5m, 30m, 60m, 6h, 24h 时距取样。截止点物理状态和执行器观测用于初值；隐藏管温使用室内气温先验。以后每个 5 分钟区间由候选动态生成执行器，不回放后续实测动作。历史设定值按记录时刻进入候选控制器，未来实测天气按记录时刻作条件边界。

六队各 86,400 个子步全部完成；逐队最大守恒残差约为 2.90×10⁻⁹ 至 3.33×10⁻⁹。该残差只表示本次模拟账本闭合，不代表物理参数正确或预测准确。

因此这不是从截止点发出的纯先验天气/控制预测：它是以未来实测天气和历史设定值计划为条件的自由运行筛查。真实 available_time/controller_read_time 未发布；分区虽冻结，但此前已检查全季，不能称为 untouched final test。

## 末端误差与 persistence 基线

每个数值是每队单一起点在指定预测时距的误差；括号内为该 horizon 纳入团队数 n。汇总是所选 6 队不加权统计，绝不是跨时间/多起点平均；同截止点六队扩展不是独立隔间留出。

| Horizon | 变量 | 候选自由运行 MAE / RMSE | Persistence MAE / RMSE |
|---|---|---:|---:|
| 5m | 温度 (°C) | 2.341 / 2.945 (n=6) | 0.1667 / 0.238 (n=6) |
| 5m | RH (百分点) | 5.365 / 6.085 (n=6) | 0.4833 / 0.677 (n=6) |
| 5m | CO₂ (ppm) | 127.4 / 176.6 (n=6) | 10.33 / 11.55 (n=6) |
| 5m | PAR (µmol m⁻² s⁻¹) | 73.96 / 109.9 (n=6) | 5 / 5.292 (n=6) |
| 30m | 温度 (°C) | 2.089 / 2.464 (n=6) | 0.3167 / 0.4021 (n=6) |
| 30m | RH (百分点) | 9.781 / 12 (n=6) | 3.483 / 3.684 (n=6) |
| 30m | CO₂ (ppm) | 172 / 217.6 (n=6) | 24.33 / 31.63 (n=6) |
| 30m | PAR (µmol m⁻² s⁻¹) | 58.02 / 91.65 (n=6) | 15.17 / 26.59 (n=6) |
| 60m | 温度 (°C) | 1.866 / 2.042 (n=6) | 0.7833 / 1.139 (n=6) |
| 60m | RH (百分点) | 13.86 / 15.79 (n=6) | 3.117 / 3.414 (n=6) |
| 60m | CO₂ (ppm) | 163.8 / 200.4 (n=6) | 96.17 / 110.4 (n=6) |
| 60m | PAR (µmol m⁻² s⁻¹) | 47.96 / 84.85 (n=6) | 19.67 / 34.13 (n=6) |
| 6h | 温度 (°C) | 1.563 / 1.785 (n=6) | 2.9 / 3.019 (n=6) |
| 6h | RH (百分点) | 15.87 / 18.18 (n=6) | 9.75 / 11.63 (n=6) |
| 6h | CO₂ (ppm) | 79.56 / 105.5 (n=6) | 170.5 / 198.4 (n=6) |
| 6h | PAR (µmol m⁻² s⁻¹) | 2.25 / 3.769 (n=6) | 100.2 / 124.5 (n=6) |
| 24h | 温度 (°C) | 1.568 / 1.656 (n=6) | 3.033 / 3.297 (n=6) |
| 24h | RH (百分点) | 26.87 / 30.19 (n=6) | 13.67 / 15.61 (n=6) |
| 24h | CO₂ (ppm) | 205.1 / 240.8 (n=6) | 126.7 / 156.2 (n=6) |
| 24h | PAR (µmol m⁻² s⁻¹) | 77.7 / 101 (n=6) | 94.33 / 134 (n=6) |

### 24 小时逐团队末端误差

下表给出预测值减观测值的有符号误差；不是跨起点平均。正值表示候选预测偏高，负值表示偏低。完整的五个时距、各队预测/观测值和执行器输出均在机器结果中。

| 团队 | 温度 °C | RH 百分点 | CO₂ ppm | PAR µmol m⁻² s⁻¹ |
|---|---:|---:|---:|---:|
| agrifusion | -1.13 | -30.65 | -204.13 | -62.82 |
| ideas | -2.65 | -34.09 | -339.80 | -80.48 |
| mugrow | -1.78 | -11.70 | -30.26 | -210.56 |
| reference | -1.22 | -34.95 | -199.49 | -36.98 |
| tomatonuts | +1.17 | -44.50 | -379.42 | -71.47 |
| trigger | -1.46 | -5.31 | -77.53 | +3.91 |

### 实测物理执行器输出误差

| Horizon | 输出通道 | 候选执行器动态 MAE (百分点) | Persistence MAE (百分点) |
|---|---|---:|---:|
| 5m | roof_leeward_opening_pct | 0.0 (n=6) | 0.0 (n=6) |
| 5m | roof_windward_opening_pct | 0.0 (n=6) | 0.0 (n=6) |
| 5m | energy_screen_position_pct | 1.099999999999802 (n=6) | 0.0 (n=6) |
| 5m | blackout_screen_position_pct | 0.20000000000000004 (n=6) | 0.0 (n=6) |
| 5m | led_activation_pct | 30.0 (n=6) | 0.0 (n=6) |
| 30m | roof_leeward_opening_pct | 10.823430663611504 (n=6) | 6.6499999999999995 (n=6) |
| 30m | roof_windward_opening_pct | 3.2847046302192244 (n=6) | 3.850000000000001 (n=6) |
| 30m | energy_screen_position_pct | 4.116666666665872 (n=6) | 0.14999999999999977 (n=6) |
| 30m | blackout_screen_position_pct | 0.20000000000000004 (n=6) | 0.0 (n=6) |
| 30m | led_activation_pct | 16.666666666666668 (n=6) | 6.25 (n=6) |
| 60m | roof_leeward_opening_pct | 37.83926908848421 (n=6) | 15.433333333333332 (n=6) |
| 60m | roof_windward_opening_pct | 8.305935755150914 (n=6) | 5.400000000000001 (n=6) |
| 60m | energy_screen_position_pct | 8.099999999999428 (n=6) | 0.3333333333333333 (n=6) |
| 60m | blackout_screen_position_pct | 0.20000000000000004 (n=6) | 0.0 (n=6) |
| 60m | led_activation_pct | 16.666666666666668 (n=6) | 6.25 (n=6) |
| 6h | roof_leeward_opening_pct | 31.608932310472223 (n=6) | 17.616666666666664 (n=6) |
| 6h | roof_windward_opening_pct | 2.141067689527576 (n=6) | 10.766666666666666 (n=6) |
| 6h | energy_screen_position_pct | 25.24999999999984 (n=6) | 24.316666666666666 (n=6) |
| 6h | blackout_screen_position_pct | 22.916666666666476 (n=6) | 87.78333333333335 (n=6) |
| 6h | led_activation_pct | 0.0 (n=6) | 42.5 (n=6) |
| 24h | roof_leeward_opening_pct | 18.271004590750284 (n=6) | 13.783333333333331 (n=6) |
| 24h | roof_windward_opening_pct | 12.50564586844029 (n=6) | 13.583333333333334 (n=6) |
| 24h | energy_screen_position_pct | 15.883333333333333 (n=6) | 39.550000000000004 (n=6) |
| 24h | blackout_screen_position_pct | 0.20000000000000004 (n=6) | 0.0 (n=6) |
| 24h | led_activation_pct | 16.666666666666668 (n=6) | 36.25 (n=6) |

逐团队在所列时距的预测值、观测值、残差、五个公开实际执行器输出的误差、命令/动作轨迹、子步数及源数据哈希见机器记录。未公开的加热阀位置、雾化实际输出和 CO₂质量流率不评分。比较候选与 persistence 只是描述性筛查；单一起点、回顾性分区以及 oracle weather/setpoint schedule 均不足以作推广结论。

## 当前可得结论

该实验推进了“未来实测执行器回放”之外的证据：它在统一时间截止点初始化后连续自由运行 24 小时，控制动作来自 surrogate 与候选执行器动态。5、30、60 分钟的候选气候状态误差均高于 persistence；6 小时大多指标较好；24 小时温度与 PAR 的六队平均误差低于 persistence，但 RH 与 CO₂误差更高。逐队末端残差方向和幅度不同，不支持以总体均值声称普遍改进。该补充队列包含六团队，但与正式时间验证使用同一截止点，且不构成独立隔间留出；分区在先前查看全季后确定，天气和历史设定计划也按未来时间戳作为条件输入。尚未覆盖多起点、独立天气预报、同化运行或 compartment holdout。

复跑示例（将 N 替换为新的版本号）：`py -3.1 experiments/run_v2_b7_temporal_free_run_screen.py --output docs/results/agc_v2_b7_temporal_free_run_screen_20260918_rN.json --report docs/reports/agc_v2_b7_temporal_free_run_screen_20260918_rN.md`。已有目标将拒绝覆盖。

## 源码与数据指纹

- `experiments\run_v2_b7_temporal_free_run_screen.py`: `09c2f845a8b5bf119978eb515efa8a40a9560b1f4e95b407e3db26390aef8ff4`
- `experiments\run_v2_b7_free_run_agc_pilot.py`: `8e943a2ea6ebc3b6632964ae64ada2ed899387b953d2a2ff2b8825545b192430`
- `greenhouse_digital_twin\core\v2_runtime.py`: `059f7c0b6bd99d80f2485fc5bbc0a20b755cee6651b31c4c8ab71f774e9d14a7`
- `greenhouse_digital_twin\core\v2_closed_loop.py`: `bae7c1d2e7e04f723511ac5d983c27c9e42fbfd5ce65812c09839a59b185c44f`
- `greenhouse_digital_twin\climate\conservation_solver.py`: `a8066973e40e08bf3b2de98cd5dac37110bdf1c9c12fb0773952d0d316bd384f`
- `greenhouse_digital_twin\data\command_adapters.py`: `c47e25e6cdae19274124238fa460d474aa9dceb4f570237216dab4072851f07c`
- `docs\data_manifest.json`: `dd97d62745f4cf3ce1c85e46961706fde842ab6a3ded03dd62ba4ddca2b19dc8`
- `docs\results\agc_calendar_split_registry_20260918.json`: `bd3f89ef6c7f94770186a2a40f168bc47db4fe767fe84fe08855efd291e38a0a`
