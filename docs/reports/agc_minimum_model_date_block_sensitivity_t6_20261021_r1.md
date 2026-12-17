# T6 M0–M4 按日整组剔除稳定性审计

本分析只读取当前源码新跑并带来源指纹的固定窗口结果，不重跑模型、不拟合参数。它检查复杂方案相对 M0 的多步输出误差变化是否被单个日历日期驱动。模型仍为 `experimental / hold`。

来源窗口：10 个 12 小时起始块、5 个日期块、每块包含六队；内部步长 5 s。输入哈希与 manifest 匹配：`True`。

每次删除一个完整日期块（同时删除该日所有团队和日/夜窗口），在剩余日期上重新汇总同一模型配对窗口的 SSE/n 得到 RMSE。正差表示候选误差更高。M4 只在其成功窗口与 M0 配对；5 个失败窗口另行保留，不以零误差或插补替代。

## 配对覆盖

| 候选 | 共同完成窗 | 失败/拒绝窗 |
|---|---:|---:|
| M1 | 60 | 0 |
| M2 | 60 | 0 |
| M3 | 60 | 0 |
| M4 | 55 | 5 |

## 多步、多输出差值与按日敏感性

ΔRMSE = 候选 − M0；区间为分别删去一个日期后的最小/最大 ΔRMSE，不是置信区间。

| 候选 | 时域 | 输出 | 完整共同窗ΔRMSE | Δ占M0 | 删日后ΔRMSE范围 | 删日后方向一致 |
|---|---:|---|---:|---:|---:|:---:|
| M1 | 15 min | temperature_c | -1.78534e-05 | -0.004% | [-0.000366844, 0.000397781] | 否 |
| M1 | 15 min | relative_humidity_pct | 15.9288 | 433.053% | [14.4329, 17.5144] | 是 |
| M1 | 15 min | co2_ppm | 8.77982 | 9.009% | [3.79404, 13.6978] | 是 |
| M1 | 30 min | temperature_c | 0.000910218 | 0.123% | [0.000309493, 0.00109313] | 是 |
| M1 | 30 min | relative_humidity_pct | 18.6814 | 506.372% | [17.2588, 20.677] | 是 |
| M1 | 30 min | co2_ppm | 9.39664 | 7.693% | [4.71344, 14.1041] | 是 |
| M1 | 60 min | temperature_c | 0.00129648 | 0.109% | [0.000416539, 0.00168908] | 是 |
| M1 | 60 min | relative_humidity_pct | 20.051 | 424.273% | [18.9105, 22.374] | 是 |
| M1 | 60 min | co2_ppm | 10.6391 | 7.119% | [5.89981, 14.8401] | 是 |
| M1 | 120 min | temperature_c | 4.31439e-05 | 0.003% | [-0.00128627, 0.00190157] | 否 |
| M1 | 120 min | relative_humidity_pct | 20.4667 | 340.097% | [19.4144, 23.0113] | 是 |
| M1 | 120 min | co2_ppm | 12.3819 | 7.220% | [7.1873, 16.3884] | 是 |
| M2 | 15 min | temperature_c | -6.73326e-05 | -0.014% | [-0.000250826, 2.86647e-05] | 否 |
| M2 | 15 min | relative_humidity_pct | 0.00060939 | 0.017% | [-1.25223e-05, 0.000931751] | 否 |
| M2 | 15 min | co2_ppm | 0.00044099 | 0.000% | [0.0003226, 0.000510142] | 是 |
| M2 | 30 min | temperature_c | -0.000304172 | -0.041% | [-0.000388428, -0.000235461] | 是 |
| M2 | 30 min | relative_humidity_pct | 0.00170154 | 0.046% | [0.00125507, 0.00198751] | 是 |
| M2 | 30 min | co2_ppm | 0.000678271 | 0.001% | [0.00053262, 0.000770628] | 是 |
| M2 | 60 min | temperature_c | -0.000350251 | -0.030% | [-0.000406345, -0.000315443] | 是 |
| M2 | 60 min | relative_humidity_pct | 0.00266669 | 0.056% | [0.00183773, 0.00311704] | 是 |
| M2 | 60 min | co2_ppm | 0.000776106 | 0.001% | [0.000606431, 0.000895166] | 是 |
| M2 | 120 min | temperature_c | 9.37888e-05 | 0.006% | [9.67105e-06, 0.000130822] | 是 |
| M2 | 120 min | relative_humidity_pct | 0.00209472 | 0.035% | [0.00134116, 0.0024022] | 是 |
| M2 | 120 min | co2_ppm | 0.000753434 | 0.000% | [0.000400517, 0.000944065] | 是 |
| M3 | 15 min | temperature_c | -8.73355e-05 | -0.019% | [-0.000396028, 0.000144151] | 否 |
| M3 | 15 min | relative_humidity_pct | 15.9306 | 433.102% | [14.4348, 17.5163] | 是 |
| M3 | 15 min | co2_ppm | 8.78046 | 9.009% | [3.79437, 13.6985] | 是 |
| M3 | 30 min | temperature_c | 0.000596297 | 0.081% | [2.42501e-05, 0.000817855] | 是 |
| M3 | 30 min | relative_humidity_pct | 18.6843 | 506.449% | [17.2618, 20.6801] | 是 |
| M3 | 30 min | co2_ppm | 9.39762 | 7.693% | [4.71392, 14.1052] | 是 |
| M3 | 60 min | temperature_c | 0.000924814 | 0.078% | [7.59857e-05, 0.00134927] | 是 |
| M3 | 60 min | relative_humidity_pct | 20.0549 | 424.357% | [18.9146, 22.3784] | 是 |
| M3 | 60 min | co2_ppm | 10.6404 | 7.120% | [5.90027, 14.8417] | 是 |
| M3 | 120 min | temperature_c | 0.000116 | 0.007% | [-0.00120428, 0.00186428] | 否 |
| M3 | 120 min | relative_humidity_pct | 20.4697 | 340.145% | [19.4171, 23.0145] | 是 |
| M3 | 120 min | co2_ppm | 12.383 | 7.221% | [7.18758, 16.3899] | 是 |
| M4 | 15 min | temperature_c | 2.44917 | 555.464% | [2.13478, 2.61023] | 是 |
| M4 | 15 min | relative_humidity_pct | 6.44582 | 168.716% | [5.25938, 7.08935] | 是 |
| M4 | 15 min | co2_ppm | 10.5768 | 10.453% | [5.05349, 15.4118] | 是 |
| M4 | 30 min | temperature_c | 2.3525 | 328.681% | [2.0996, 2.5405] | 是 |
| M4 | 30 min | relative_humidity_pct | 9.89299 | 260.471% | [8.29822, 10.7412] | 是 |
| M4 | 30 min | co2_ppm | 22.8612 | 18.031% | [13.4392, 27.1022] | 是 |
| M4 | 60 min | temperature_c | 2.04422 | 173.310% | [1.86067, 2.25198] | 是 |
| M4 | 60 min | relative_humidity_pct | 11.5028 | 242.821% | [10.3019, 12.3602] | 是 |
| M4 | 60 min | co2_ppm | 27.2195 | 17.545% | [18.6085, 36.8975] | 是 |
| M4 | 120 min | temperature_c | 1.88603 | 123.846% | [1.68414, 2.05912] | 是 |
| M4 | 120 min | relative_humidity_pct | 11.8891 | 199.454% | [10.7655, 12.7821] | 是 |
| M4 | 120 min | co2_ppm | 30.6479 | 17.209% | [22.9491, 38.4038] | 是 |

## 解释边界

- Five calendar-date blocks are too few to treat leave-one-block-out ranges as confidence intervals or population uncertainty.
- These are internally exposed historical data and measured future weather/realized actuator conditional propagations, not independent external validation or operational forecasts.
- The assessment compartments overlap prior development exposure; block deletion does not remove all exposure or compartment confounding.
- M4 metrics use only M4-completed common windows; its failures remain in the separate coverage record and are not scored as missing-at-random.
- M4 is an integrated non-nested kernel, so its difference cannot be attributed to a single added hidden node.
- This analysis uses stored window RMSE sufficient statistics; it does not recreate row residuals, test a likelihood, or establish formal parameter identifiability.
- No parameter is refit, no window is selected by model error, and no greenhouse simulation is rerun.

机器结果：`agc_minimum_model_date_block_sensitivity_t6_20261021_r1.json`。输入运行结果：`agc_minimum_model_frozen_windows_t6_20261021_r1.json`。
