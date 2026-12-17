# V2 六团队时间留出自由运行筛查（5–60 分钟）

> 已作废：此版 RH 候选误差汇总读取了错误字段名，导致 RH 的 n=0。请勿引用数值；修正版见 `agc_v2_b7_temporal_free_run_screen_20260918_r2.md`，机器结果见同名 r2 JSON。

运行时间：`2026-09-18T12:44:32.487199+00:00`。状态：`retrospective_temporal_holdout_conditional_free_run_screen`。模型状态保持 `experimental`，晋级保持 `hold`。

## 设计与边界

使用冻结回顾性 UTC 截止点 `2024-10-21T14:20:00+00:00`，仅对三支 temporal-validation 团队在截止点后的前 60 分钟进行一次连续自由运行。截止点物理状态和执行器观测用于初值；隐藏管温使用室内气温先验。以后每个 5 分钟区间由候选动态生成执行器，不回放后续实测动作。历史设定值按记录时刻进入候选控制器，未来实测天气按记录时刻作条件边界。

因此这不是从截止点发出的纯先验天气/控制预测：它是以未来实测天气和历史设定值计划为条件的自由运行筛查。真实 available_time/controller_read_time 未发布；分区虽冻结，但此前已检查全季，不能称为 untouched final test。

## 末端误差与 persistence 基线

每个数值是每队单一起点在指定预测时距的误差；括号内为该 horizon 纳入团队数 n。汇总是三队不加权统计，绝不是跨时间/多起点平均。

| Horizon | 变量 | 候选自由运行 MAE / RMSE | Persistence MAE / RMSE |
|---|---|---:|---:|
| 5m | 温度 (°C) | 2.007 / 2.739 (n=3) | 0.2333 / 0.3109 (n=3) |
| 5m | RH (百分点) | NA | 0.7 / 0.866 (n=3) |
| 5m | CO₂ (ppm) | 48.98 / 61.73 (n=3) | 8 / 8.367 (n=3) |
| 5m | PAR (µmol m⁻² s⁻¹) | 82.38 / 120.9 (n=3) | 4.667 / 5.099 (n=3) |
| 30m | 温度 (°C) | 2.385 / 2.735 (n=3) | 0.5333 / 0.5598 (n=3) |
| 30m | RH (百分点) | NA | 4 / 4.155 (n=3) |
| 30m | CO₂ (ppm) | 97.96 / 140.1 (n=3) | 22 / 24.7 (n=3) |
| 30m | PAR (µmol m⁻² s⁻¹) | 92.22 / 126.7 (n=3) | 5.667 / 5.686 (n=3) |
| 60m | 温度 (°C) | 1.355 / 1.523 (n=3) | 1.267 / 1.577 (n=3) |
| 60m | RH (百分点) | NA | 3.067 / 3.149 (n=3) |
| 60m | CO₂ (ppm) | 86.62 / 139.3 (n=3) | 71.67 / 95.59 (n=3) |
| 60m | PAR (µmol m⁻² s⁻¹) | 80.42 / 118.8 (n=3) | 7.333 / 7.439 (n=3) |

逐团队在三个时距的预测值、观测值、残差、末端执行器、完整 12 段命令/动作轨迹、子步数及源数据哈希见机器记录。比较候选与 persistence 只是描述性筛查；单一起点、三队、回顾性分区以及 oracle weather/setpoint schedule 均不足以作推广结论。

## 当前可得结论

该实验推进了“未来实测执行器回放”之外的证据：它在统一时间截止点初始化后连续推进，控制动作来自 surrogate 与候选执行器动态。结果仅可用于检查指定条件下的短时自由运行误差及 persistence 对照。若候选在此段落后于 persistence，应保留为负面证据，不得用调参消除而不另行冻结下一验证集。尚未覆盖多起点、6/24 小时、独立天气预报、同化运行或 compartment holdout 的同等自由运行比较。

复跑示例：`py -3.1 experiments/run_v2_b7_temporal_free_run_screen.py --output docs/results/agc_v2_b7_temporal_free_run_screen_20260918_r1.json --report docs/reports/agc_v2_b7_temporal_free_run_screen_20260918_r1.md`。已有目标将拒绝覆盖。

## 源码与数据指纹

- `experiments\run_v2_b7_temporal_free_run_screen.py`: `88c085028e44845f2b328579514d3cc81c83bc613e2a50df2ac6c7fa4bd41d54`
- `experiments\run_v2_b7_free_run_agc_pilot.py`: `8ea7d058c154e279bfaf525d9c8d65b7fd1166fd5b8da8103e2b5cc84ca46427`
- `greenhouse_digital_twin\core\v2_runtime.py`: `059f7c0b6bd99d80f2485fc5bbc0a20b755cee6651b31c4c8ab71f774e9d14a7`
- `greenhouse_digital_twin\core\v2_closed_loop.py`: `bae7c1d2e7e04f723511ac5d983c27c9e42fbfd5ce65812c09839a59b185c44f`
- `greenhouse_digital_twin\climate\conservation_solver.py`: `d28141c3595889f1b639d607f6917d4d5a7ad9569fe3009459c8d718c905b83a`
- `docs\data_manifest.json`: `dd97d62745f4cf3ce1c85e46961706fde842ab6a3ded03dd62ba4ddca2b19dc8`
- `docs\results\agc_calendar_split_registry_20260918.json`: `bd3f89ef6c7f94770186a2a40f168bc47db4fe767fe84fe08855efd291e38a0a`
