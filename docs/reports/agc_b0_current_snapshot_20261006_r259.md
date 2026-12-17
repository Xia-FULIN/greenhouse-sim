# B0 当前工作区快照 r259

捕获时间（UTC）：2026-10-05T19:50:43.728943+00:00

- Python 源码、实验、测试和工具：833 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 测试证据：2026-10-06: four focused V2 regression modules (multi-node thermal flux, shared ventilation, B3 scenario stability, runtime/snapshot): 102 passed; screen-boundary switch test now checks sequential closed-open-partial steps against centralized heat and per-node mass flux integration. Engineering evidence only; full suite not rerun, no predictive validation or model promotion.。
- 预测验收：not_passed; engineering regression is not predictive validation。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261006_r259.json](../results/agc_b0_current_snapshot_20261006_r259.json)。
