# B1 Greenhouses 凝结方程候选：共同时间窗复核 r2

生成时间（UTC）：2026-10-05T14:12:59.318261+00:00

本 r2 报告修正 r1 报告中直接并列不同完成区间数 RMSE 的呈现问题；不重跑仿真，不覆盖 r1 原始结果。r1 的完整候选 12 区间结果仍保留，以下先比较双方共同完成的 10 个端点，再单独列出完整轨迹结果。

共同端点：10 个，2024-10-15T00:05:00+00:00 至 2024-10-15T00:50:00+00:00。

| 指标 | 基线 RMSE（共同10点） | 方程候选 RMSE（共同10点） | 候选−基线 |
|---|---:|---:|---:|
| temperature_c (°C) | 1.55911 | 1.52579 | -0.0333195 |
| rh_pct (pp) | 6.50778 | 1.73706 | -4.77072 |
| co2_ppm (ppm) | 50.1406 | 50.1354 | -0.00518078 |

## 完整轨迹结果（不同支持长度，不可直接作配对 RMSE 比较）

基线在 00:50 UTC 于 top_air RH 边界停止（10/12 区间）；Greenhouses 方程候选完成 12/12 区间。基线 10 点 RMSE：T 1.5591 °C、RH 6.5078 pp、CO₂ 50.141 ppm。候选 12 点 RMSE：T 1.7292 °C、RH 2.4346 pp、CO₂ 63.264 ppm。候选全窗 T/CO₂ 指标比其自身共同前10点更差，故不能只报告延长窗口或只报告改善的 RH。

候选记录的 12 个五分钟端点幕上空气派生 RH 最大值为 90.3326%；运行器在所有内部子步均未触发 105% RH 边界。该隐状态仍不可观测。

最大通量平衡残差：基线 6.8e-09，候选 6.71e-09（容差 1e-08）。这是数值守恒检查，不代表方程真实或预测验证。

## 结论边界

On identical first-10 endpoints, the pinned-equation candidate lowers RH RMSE and slightly lowers temperature RMSE, while CO2 RMSE is effectively unchanged. It also completes two additional intervals, but its full-12-window temperature and CO2 metrics worsen relative to the first-10 window; these longer-horizon metrics are not paired with the baseline. This is a promising mechanism sensitivity, not validation: hidden top-air humidity/glass temperature/condensation are unobserved, the window is a retrospective single-team actual-actuator replay, and parameters are literature-derived priors.

该实验为 Reference 单队、回顾性实际执行器条件回放；幕上空气湿度、玻璃温度与实际凝结量未观测，单窗完成不能替代跨时段/隔间留出。候选保持默认关闭，`model_status=experimental`、`promotion_status=hold`。

源回放：[r1 JSON](docs/results/agc_b1_reference_glass_condensation_source_equation_candidate_20261005_r1.json)，SHA-256 `174f6298c7ce5d55bae81775c743f0967e6846ef57c7b2cb58ee8195b97267e8`。复核机器结果：[r2 JSON](docs/results/agc_b1_reference_glass_condensation_source_equation_candidate_20261005_r2.json)。
