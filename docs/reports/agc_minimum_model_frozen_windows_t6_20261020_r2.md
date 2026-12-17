# AGC 最小模型 M0–M4 共同冻结窗口回放（T6 先导，配对汇总）

本文件是同一批 r1 单窗输出的审计汇总，没有重跑模型或改变任何参数。基于现有数据的条件传播比较，不是独立外部验证。候选仍为 `experimental / hold`。

共同输入合格 60/60 个 team×calendar block。M4 在 30 秒内部步长下成功完成 35 窗；其余窗口全部保留为数值/物理边界失败。

## 所有可用窗口汇总（覆盖数须与误差一起看）

| 模型 | 时域 | 温度 RMSE | RH RMSE | CO₂ RMSE | 完成窗/60 |
|---|---:|---:|---:|---:|---:|
| M0 | 15min | 0.466 | 3.678 | 98.47 | 60/60 |
| M0 | 30min | 0.7389 | 3.689 | 122.8 | 60/60 |
| M0 | 60min | 1.185 | 4.726 | 149.9 | 60/60 |
| M0 | 120min | 1.548 | 6.019 | 171.8 | 60/60 |
| M1 | 15min | 0.466 | 19.79 | 107.4 | 60/60 |
| M1 | 30min | 0.7398 | 22.49 | 132.3 | 60/60 |
| M1 | 60min | 1.186 | 24.84 | 160.5 | 60/60 |
| M1 | 120min | 1.548 | 26.52 | 184.2 | 60/60 |
| M2 | 15min | 0.4659 | 3.679 | 98.47 | 60/60 |
| M2 | 30min | 0.7386 | 3.691 | 122.8 | 60/60 |
| M2 | 60min | 1.185 | 4.729 | 149.9 | 60/60 |
| M2 | 120min | 1.548 | 6.021 | 171.8 | 60/60 |
| M3 | 15min | 0.4659 | 19.79 | 107.4 | 60/60 |
| M3 | 30min | 0.7395 | 22.49 | 132.3 | 60/60 |
| M3 | 60min | 1.186 | 24.85 | 160.5 | 60/60 |
| M3 | 120min | 1.548 | 26.52 | 184.2 | 60/60 |
| M4 | 15min | 2.003 | 7.417 | 110.6 | 35/60 |
| M4 | 30min | 2.272 | 11.65 | 155 | 35/60 |
| M4 | 60min | 2.578 | 14.81 | 191.1 | 35/60 |
| M4 | 120min | 2.996 | 16.84 | 230.2 | 35/60 |

## M4 成功窗口上的配对比较（35 个共同窗口）

此表用完全相同的 35 个 team×calendar windows 计算 M0–M4，避免把 M0–M3 的 60 窗误差与 M4 的 35 窗误差直接排名。M4 失败的 25 窗不在误差统计中消失：它们仍计入上表覆盖与下文失败类别。

| 模型 | 时域 | 温度 RMSE | RH RMSE | CO₂ RMSE | 完成窗/35 |
|---|---:|---:|---:|---:|---:|
| M0 | 15min | 0.3373 | 1.893 | 104.4 | 35/35 |
| M0 | 30min | 0.3859 | 2.242 | 132.8 | 35/35 |
| M0 | 60min | 0.6141 | 2.844 | 167.4 | 35/35 |
| M0 | 120min | 0.8201 | 3.853 | 198 | 35/35 |
| M1 | 15min | 0.3373 | 17.31 | 118.7 | 35/35 |
| M1 | 30min | 0.386 | 21.57 | 147.2 | 35/35 |
| M1 | 60min | 0.6137 | 24.68 | 181.5 | 35/35 |
| M1 | 120min | 0.8194 | 26.97 | 214.6 | 35/35 |
| M2 | 15min | 0.337 | 1.893 | 104.4 | 35/35 |
| M2 | 30min | 0.3855 | 2.244 | 132.8 | 35/35 |
| M2 | 60min | 0.6138 | 2.847 | 167.4 | 35/35 |
| M2 | 120min | 0.8201 | 3.855 | 198 | 35/35 |
| M3 | 15min | 0.3371 | 17.31 | 118.7 | 35/35 |
| M3 | 30min | 0.3856 | 21.57 | 147.2 | 35/35 |
| M3 | 60min | 0.6134 | 24.68 | 181.5 | 35/35 |
| M3 | 120min | 0.8194 | 26.97 | 214.6 | 35/35 |
| M4 | 15min | 2.003 | 7.417 | 110.6 | 35/35 |
| M4 | 30min | 2.272 | 11.65 | 155 | 35/35 |
| M4 | 60min | 2.578 | 14.81 | 191.1 | 35/35 |
| M4 | 120min | 2.996 | 16.84 | 230.2 | 35/35 |

## 解释边界

- M0-M3 share the V1 climate kernel and differ by explicit candidate switches; M4 is a different integrated kernel and has additional crop, radiation and water mechanisms, so M4 gaps cannot be attributed to multi-node thermal structure alone.
- M1/M3 airflow geometry is scenario-only; results show sensitivity under that scenario, not identified AGC air exchange.
- P1 structure parameters were selected on the earlier fixed T5 windows and are evaluated here on different calendar starts; team overlap means the internal compartment assessment is not independent validation.
- A model window failure is retained in coverage; pooled RMSE is computed only for completed transitions and must be read with coverage counts.
- Conditional replay with measured future forcing is not operational forecast skill or setpoint-to-actuator prediction.
- M4 失败分类：`{"StateBoundaryError::CO2-mass update crossed zero": 1, "StateBoundaryError::water-mass update crossed zero": 14, "StateBoundaryError::proposed air state exceeds the configured relative-humidity boundary at 'top_air'": 9, "StateBoundaryError::proposed air state reaches the boiling-point psychrometric domain at 'top_air'": 1}`。异常为正值库存边界在 30 秒显式 Euler 步长下被跨越；不能据此断言小步长也失败。

M1/M3 的通风窗面积来自单一 analyst scenario，RH与CO₂结果不能外推为共享流方程一般性无效；需先扫描有效流量组合。M4 是多机理整合分支，不能把差异单独归因于多节点热结构。

逐窗口结果源：`agc_minimum_model_frozen_windows_t6_20261020_r1.json`；本配对汇总：`agc_minimum_model_frozen_windows_t6_20261020_r2.json`。
