# 玻璃凝结方程候选：六队共同端点复核 r2

生成时间（UTC）：2026-10-05T15:25:51.551754+00:00

此复核由 r1 已保存的轨迹重新计算共同端点 RMSE，不重跑仿真。r1 最后打印汇总时发生键冲突，但 JSON、报告和六队轨迹已在打印前保存；逐队复核见下表。
内部步长 1.0 s，六队固定 2024-10-15 00:00–01:00 UTC 窗口。该窗口先前已在 Reference 检查过，故不是盲测/未触碰留出。

| 队伍 | 共同端点 | T RMSE 基线→候选 (°C) | RH RMSE 基线→候选 (pp) | CO₂ RMSE 基线→候选 (ppm) |
|---|---:|---:|---:|---:|
| agrifusion | 12 | 2.6766→2.664 | 2.6548→4.9794 | 97.941→97.962 |
| ideas | 12 | 5.6421→5.6421 | 24.383→24.383 | 510.83→510.83 |
| mugrow | 12 | 2.3274→2.3273 | 12.914→12.9 | 28.352→28.352 |
| reference | 10 | 1.5583→1.5251 | 6.5037→1.7364 | 50.134→50.129 |
| tomatonuts | 12 | 1.2028→1.1965 | 4.2473→4.3377 | 22.815→22.816 |
| trigger | 12 | 2.3502→2.3502 | 32.15→32.15 | 58.449→58.449 |

六队指标方向计数（改善/恶化/近似不变，绝对 RMSE 差≤1e-10视为不变）：温度 4/0/2，RH 2/2/2，CO₂ 2/2/2。

所有实际报告的通量平衡残差均在 1e-8 内：True。这仅证明数值记账一致，不证明凝结机理真实。

## 解释边界

The candidate effect is not uniform across teams. RH error improves strongly on Reference's 10 common endpoints, but worsens on AgriFusion and Tomatonuts and is effectively unchanged on the other teams; temperature effects are small and CO2 is essentially unchanged. This is mechanism sensitivity under actual-output/weather conditional replay, not free-running prediction, hidden-state identification, calibration, an untouched holdout, or evidence for promotion.
隐藏的顶部空气湿度、玻璃温度和凝结水未观测；六队使用相同文献先验，且目标时间窗被事先用于 Reference 初查。结果不关闭 B7 门禁，不校准参数、不提升候选；维持 `experimental` / `hold`。

源运行：[r1 JSON](docs/results/agc_b1_glass_condensation_cross_team_fixed_window_20261005_r1.json)，SHA-256 `d329282c7d61793a31293b11e5bf73327898693c2d0e8a029564c3624f5d4093`。
