# T6 当前源码 M0/M4 运行成本与覆盖审计（r1）

仅使用冻结 T6 r7 的同一 2024-09-05 00:00 UTC 两小时窗口和六队数据。每队每模型运行一次、无预热；固定参数、相同实测天气与执行器输入。结果是本机工程运行观察，不是性能晋级或独立验证。

## 覆盖与耗时

| 模型 | 完成窗 | 失败窗 | 总墙钟秒 | 每队窗中位秒 | 每队窗范围秒 |
|---|---:|---:|---:|---:|---:|
| M0 | 6/6 | 0 | 2.321 | 0.382 | 0.373–0.420 |
| M4 | 6/6 | 0 | 103.732 | 17.165 | 16.963–18.046 |

本次 M4/M0 总墙钟时间比：`44.69×`。该比值只适用于这台机器、这个实现版本、窗口和步长。

## 120分钟可观测输出误差

| 模型 | 温度 RMSE (°C) | RH RMSE (百分点) | CO₂ RMSE (ppm) |
|---|---:|---:|---:|
| M0 | 0.5078 | 1.3279 | 47.7804 |
| M4 | 1.6994 | 4.4901 | 19.9654 |

## 解释边界

- single fixed two-hour block per team; one un-warmed run; wall time is a local engineering observation, not a stable benchmark
- M0 and M4 have different model scope; runtime ratio describes this implementation and setting only
- same previously exposed AGC block with measured weather and realized actuator forcing; not independent prediction validation
- M4 is integrated and non-nested; score differences cannot identify an individual component effect
- no parameter fitting, clipping, failed-window removal, or changes to V1/default configuration

机器结果：`docs/results/agc_t6_m0_m4_runtime_cost_current_source_20261020_r1.json`。
