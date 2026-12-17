# B1 六队全日多节点步长收敛审计（元数据勘误 r5）

勘误时间（UTC）：2026-10-02T01:17:56.142030+00:00

## 勘误范围

r1 的六队、288 区间数值结果和 12 个 checkpoint 均保留不变；本版修正证据边界中的遗留 open item，并补充 checkpoint 执行源码指纹。r1 错误地把“六队全日覆盖”继续列为待办，但记录的六队全日检查已通过。12 个 checkpoint 文件 SHA-256 已重新核验。

## 结果（从 r1 原样继承）

| 队伍 | 状态 | 最大节点温差 (°C) | 最大含湿比差 | 最大 CO₂ 差 (ppm) | 最大通量残差 |
|---|---|---:|---:|---:|---:|
| tomatonuts | PASS | 0.023665937 | 1.7645517e-05 | 0.050095045 | 4.68108e-09 |
| mugrow | PASS | 0.029966763 | 4.2671279e-06 | 0.04668614 | 6.2482e-09 |
| agrifusion | PASS | 0.027073398 | 4.0993966e-06 | 0.034969485 | 5.49414e-09 |
| reference | PASS | 0.030431321 | 1.9777204e-05 | 0.033785658 | 6.1585e-09 |
| ideas | PASS | 0.025905450 | 1.0743879e-05 | 0.070884949 | 4.53142e-09 |
| trigger | PASS | 0.032411674 | 4.3769771e-06 | 0.036675383 | 6.07329e-09 |

## 修正后的未决事项

- repeat full-day multi-node convergence under additional weather/actuator scenarios; current six-team matrix covers only 2024-09-03
- validate an independently reserved temporal and compartment holdout
- retain explicit positivity-boundary failures in fixed-step policy

## 解释边界

结果只支持 2024-09-03 六队实测天气/执行器回放下，0.5 s 与 1.0 s 固定步长的候选数值轨迹一致性和通量账本残差检查。它不证明方程充分性、参数校准、隐藏状态可观测性、跨日期泛化或自由运行预测能力。`model_status=experimental`、`promotion_status=hold` 保持不变。

执行源码边界：checkpoint 记录的审计脚本 SHA-256 为 `776e8e351c3215d4ac906222a0f46501df17758b0045e8148257d9d7a9735816`，当前源码 SHA-256 为 `f5992080461103a1dd00e2e79e6528e221c74bdf0b6f7c634f186982575cd80f`。两者不同时，本勘误只保留既有完成运行及其缓存，不声称使用当前修正源码重新运行；若要重跑，需新建独立版本并重新审计。

## 来源与复现

- 原始结果：`docs/results/agc_b1_multinode_six_team_full_day_convergence_20261002_r1.json`（SHA-256 `c75f60dddca3fd7ba7145cb93a0fe299f668f624c4e6d9bc160ff17a4424ea09`）
- 运行脚本：`experiments/run_b1_multinode_six_team_full_day_convergence.py`
- checkpoint 目录：`docs/results/agc_b1_multinode_six_team_full_day_checkpoints_20261002/`（12 个文件，哈希见本版 r5 JSON）
