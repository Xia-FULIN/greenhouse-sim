# B0 当前工作区快照 r293

捕获时间（UTC）：2026-10-06T09:58:11.997372+00:00

- Python 源码、实验、测试和工具：839 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 测试证据：Full pytest: 1249 passed, 1 failed. The sole failure was a missing completion-evidence audit for the then-current B8 capture r154 (not a model/runtime failure). Audit r69 was generated specifically against immutable r154 and the failing completion-audit test then passed (3 tests total). The full suite was not rerun after generation; no B0-B8 completion or predictive-validation claim.。
- 预测验收：not_passed; engineering regression is not predictive validation。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261006_r293.json](../results/agc_b0_current_snapshot_20261006_r293.json)。
