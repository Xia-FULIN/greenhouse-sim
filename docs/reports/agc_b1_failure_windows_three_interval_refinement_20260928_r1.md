# B1 失败窗口三外层区间细步长复核

运行时间：`2026-09-28T13:48:23.720053+00:00`；步长 `[0.3125, 0.625]` 秒；每个失败窗口连续运行 `3` 个五分钟区间。

| 团队 | 窗口 | 区间序号 | 最大热节点差 (°C) | 首次超限区间 | 命令相同 | 热节点 | 湿度比差 | CO₂差 (ppm) | 最大守恒残差 |
|---|---|---:|---:|---:|---|---|---:|---:|---:|
| tomatonuts | daylight | 0 | 0.0012502 | None | 是 | thermal_screen | 1.4733e-06 | 0.0124349 | 6.04e-09 |
| tomatonuts | daylight | 1 | 0.00111118 | None | 否 | thermal_screen | 1.01801e-06 | 0.00444051 | 6.13e-09 |
| tomatonuts | daylight | 2 | 0.00119946 | None | 否 | top_air | 6.34592e-07 | 0.00387433 | 7.52e-09 |
| agrifusion | actuator_event | 0 | 0.00828431 | None | 是 | indoor_air | 4.6789e-06 | 0.00067845 | 8e-09 |
| agrifusion | actuator_event | 1 | 0.00140401 | None | 否 | indoor_air | 2.13245e-06 | 0.00629051 | 7.54e-09 |
| agrifusion | actuator_event | 2 | 0.00409011 | None | 否 | indoor_air | 4.30622e-06 | 0.00210372 | 8.32e-09 |
| ideas | daylight | 0 | 0.00141444 | None | 是 | thermal_screen | 1.73855e-06 | 0.0880941 | 5.35e-09 |
| ideas | daylight | 1 | 0.00125487 | None | 否 | top_air | 2.29697e-07 | 0.054451 | 5.92e-09 |
| ideas | daylight | 2 | 0.00529083 | None | 否 | top_air | 1.80361e-06 | 0.0194375 | 5.72e-09 |

区间命令差异与状态差异分开报告。若后续命令不相同，后续状态差异同时包含固定步长离散差异及控制反馈分叉；本实验不作因果拆分。即使所列短窗全部低于温度容差，也不能替代全日、跨团队/天气/动作条件的固定步长验收。

本次所有区间温差是否在 `0.05°C` 内：`True`。模型仍 `experimental/hold`。机器结果：[JSON](../results/agc_b1_failure_windows_three_interval_refinement_20260928_r1.json)。
