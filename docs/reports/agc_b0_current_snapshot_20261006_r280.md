# B0 当前工作区快照 r280

捕获时间（UTC）：2026-10-06T06:31:56.972753+00:00

- Python 源码、实验、测试和工具：836 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 测试证据：Evidence-generation code and B8 current-audit test now derive the current versioned audit from the stable capture pointer, avoiding stale hard-coded version references. Focused result from prior source state: 82 passed; final focused verification follows the next capture. Prior full suite: 1236 passed before current diagnostic additions; full suite not rerun.。
- 预测验收：not_passed; engineering regression is not predictive validation。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261006_r280.json](../results/agc_b0_current_snapshot_20261006_r280.json)。
