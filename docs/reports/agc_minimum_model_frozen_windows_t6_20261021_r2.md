# AGC 最小模型 M0–M4 共同冻结窗口回放（T6 先导）

结果类型：基于现有数据的条件传播比较；不是独立外部验证、不是命令响应辨识。模型状态 `experimental / hold`。

窗口数：60 个 team×calendar block；共同输入合格 60 个。每段 120 min，外层 5 min，内部步长 30 s。

所有模型使用实测未来天气与实际执行器输出，且只在窗口起点读取室内 T/RH/CO₂。P1 参数在不同训练窗口选择，M1/M3 使用明确的几何情景。M4 是集成分支，不是只增加热节点的嵌套对照。

## 汇总 RMSE

| 模型 | 时域 | 温度 RMSE | RH RMSE | CO₂ RMSE | 完成窗数（总窗数） |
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

## 比较边界与解释

- M0-M3 share the V1 climate kernel and differ by explicit candidate switches; M4 is a different integrated kernel and has additional crop, radiation and water mechanisms, so M4 gaps cannot be attributed to multi-node thermal structure alone.
- M1/M3 airflow geometry is scenario-only; results show sensitivity under that scenario, not identified AGC air exchange.
- P1 structure parameters were selected on the earlier fixed T5 windows and are evaluated here on different calendar starts; team overlap means the internal compartment assessment is not independent validation.
- A model window failure is retained in coverage; pooled RMSE is computed only for completed transitions and must be read with coverage counts.
- Conditional replay with measured future forcing is not operational forecast skill or setpoint-to-actuator prediction.

逐团队×窗口的运行状态、失败、覆盖与所有输出保存在 JSON。未根据本次评估结果重新选参或更改默认模型。

机器结果：`agc_minimum_model_frozen_windows_t6_20261021_r2.json`。
