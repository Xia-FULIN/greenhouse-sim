# AGC 最小模型 M0–M4 共同冻结窗口回放（T6 先导，配对汇总）

本文件是同一批 r1 单窗输出的审计汇总，没有重跑模型或改变任何参数。基于现有数据的条件传播比较，不是独立外部验证。候选仍为 `experimental / hold`。

共同输入合格 60/60 个 team×calendar block。M4 在 5 秒内部步长下成功完成 55 窗；其余窗口全部保留为状态边界失败。

## 所有可用窗口汇总（覆盖数须与误差一起看）

| 模型 | 时域 | 温度 RMSE | RH RMSE | CO₂ RMSE | 完成窗/60 |
|---|---:|---:|---:|---:|---:|
| M0 | 15min | 0.466 | 3.678 | 97.46 | 60/60 |
| M0 | 30min | 0.7389 | 3.689 | 122.2 | 60/60 |
| M0 | 60min | 1.185 | 4.726 | 149.4 | 60/60 |
| M0 | 120min | 1.548 | 6.018 | 171.5 | 60/60 |

## M4 成功窗口上的配对比较（55 个共同窗口）

此表用完全相同的 55 个 team×calendar windows 计算 M0–M4，避免把 M0–M3 的全覆盖误差与 M4 的部分覆盖误差直接排名。M4 失败的 5 窗仍计入上表覆盖与下文失败类别。

| 模型 | 时域 | 温度 RMSE | RH RMSE | CO₂ RMSE | 完成窗/55 |
|---|---:|---:|---:|---:|---:|
| M1 | 15min | 0.466 | 19.61 | 106.2 | 60/60 |
| M1 | 30min | 0.7398 | 22.37 | 131.5 | 60/60 |
| M1 | 60min | 1.186 | 24.78 | 160.1 | 60/60 |
| M1 | 120min | 1.548 | 26.48 | 183.9 | 60/60 |

## M4 成功窗口上的配对比较（55 个共同窗口）

此表用完全相同的 55 个 team×calendar windows 计算 M0–M4，避免把 M0–M3 的全覆盖误差与 M4 的部分覆盖误差直接排名。M4 失败的 5 窗仍计入上表覆盖与下文失败类别。

| 模型 | 时域 | 温度 RMSE | RH RMSE | CO₂ RMSE | 完成窗/55 |
|---|---:|---:|---:|---:|---:|
| M2 | 15min | 0.4659 | 3.679 | 97.46 | 60/60 |
| M2 | 30min | 0.7386 | 3.691 | 122.2 | 60/60 |
| M2 | 60min | 1.185 | 4.729 | 149.4 | 60/60 |
| M2 | 120min | 1.548 | 6.02 | 171.5 | 60/60 |

## M4 成功窗口上的配对比较（55 个共同窗口）

此表用完全相同的 55 个 team×calendar windows 计算 M0–M4，避免把 M0–M3 的全覆盖误差与 M4 的部分覆盖误差直接排名。M4 失败的 5 窗仍计入上表覆盖与下文失败类别。

| 模型 | 时域 | 温度 RMSE | RH RMSE | CO₂ RMSE | 完成窗/55 |
|---|---:|---:|---:|---:|---:|
| M3 | 15min | 0.4659 | 19.61 | 106.2 | 60/60 |
| M3 | 30min | 0.7395 | 22.37 | 131.5 | 60/60 |
| M3 | 60min | 1.186 | 24.78 | 160.1 | 60/60 |
| M3 | 120min | 1.548 | 26.49 | 183.9 | 60/60 |

## M4 成功窗口上的配对比较（55 个共同窗口）

此表用完全相同的 55 个 team×calendar windows 计算 M0–M4，避免把 M0–M3 的全覆盖误差与 M4 的部分覆盖误差直接排名。M4 失败的 5 窗仍计入上表覆盖与下文失败类别。

| 模型 | 时域 | 温度 RMSE | RH RMSE | CO₂ RMSE | 完成窗/55 |
|---|---:|---:|---:|---:|---:|
| M4 | 15min | 2.89 | 10.27 | 111.8 | 55/60 |
| M4 | 30min | 3.068 | 13.69 | 149.6 | 55/60 |
| M4 | 60min | 3.224 | 16.24 | 182.4 | 55/60 |
| M4 | 120min | 3.409 | 17.85 | 208.7 | 55/60 |

## M4 成功窗口上的配对比较（55 个共同窗口）

此表用完全相同的 55 个 team×calendar windows 计算 M0–M4，避免把 M0–M3 的全覆盖误差与 M4 的部分覆盖误差直接排名。M4 失败的 5 窗仍计入上表覆盖与下文失败类别。

| 模型 | 时域 | 温度 RMSE | RH RMSE | CO₂ RMSE | 完成窗/55 |
|---|---:|---:|---:|---:|---:|
| M0 | 15min | 0.4409 | 3.821 | 101.2 | 55/55 |
| M0 | 30min | 0.7157 | 3.798 | 126.8 | 55/55 |
| M0 | 60min | 1.18 | 4.737 | 155.1 | 55/55 |
| M0 | 120min | 1.523 | 5.961 | 178.1 | 55/55 |
| M1 | 15min | 0.4407 | 20.46 | 110.4 | 55/55 |
| M1 | 30min | 0.7164 | 23.35 | 136.6 | 55/55 |
| M1 | 60min | 1.181 | 25.85 | 166.2 | 55/55 |
| M1 | 120min | 1.522 | 27.61 | 190.8 | 55/55 |
| M2 | 15min | 0.4409 | 3.821 | 101.2 | 55/55 |
| M2 | 30min | 0.7154 | 3.8 | 126.8 | 55/55 |
| M2 | 60min | 1.179 | 4.74 | 155.1 | 55/55 |
| M2 | 120min | 1.523 | 5.963 | 178.1 | 55/55 |
| M3 | 15min | 0.4406 | 20.46 | 110.4 | 55/55 |
| M3 | 30min | 0.7161 | 23.35 | 136.6 | 55/55 |
| M3 | 60min | 1.18 | 25.86 | 166.2 | 55/55 |
| M3 | 120min | 1.522 | 27.62 | 190.8 | 55/55 |
| M4 | 15min | 2.89 | 10.27 | 111.8 | 55/55 |
| M4 | 30min | 3.068 | 13.69 | 149.6 | 55/55 |
| M4 | 60min | 3.224 | 16.24 | 182.4 | 55/55 |
| M4 | 120min | 3.409 | 17.85 | 208.7 | 55/55 |

## 解释边界

- M0-M3 share the V1 climate kernel and differ by explicit candidate switches; M4 is a different integrated kernel and has additional crop, radiation and water mechanisms, so M4 gaps cannot be attributed to multi-node thermal structure alone.
- M1/M3 airflow geometry is scenario-only; results show sensitivity under that scenario, not identified AGC air exchange.
- P1 structure parameters were selected on the earlier fixed T5 windows and are evaluated here on different calendar starts; team overlap means the internal compartment assessment is not independent validation.
- A model window failure is retained in coverage; pooled RMSE is computed only for completed transitions and must be read with coverage counts.
- Conditional replay with measured future forcing is not operational forecast skill or setpoint-to-actuator prediction.
- M4 失败分类：`{"StateBoundaryError::proposed air state exceeds the configured relative-humidity boundary at 'top_air'": 5}`。需结合该版本的内部步长和错误诊断解释。

M1/M3 的通风窗面积来自单一 analyst scenario，RH与CO₂结果不能外推为共享流方程一般性无效；需先扫描有效流量组合。M4 是多机理整合分支，不能把差异单独归因于多节点热结构。

逐窗口结果源：`agc_minimum_model_frozen_windows_t6_20261020_r3.json`；本配对汇总：`agc_minimum_model_frozen_windows_t6_20261020_r6.json`。
