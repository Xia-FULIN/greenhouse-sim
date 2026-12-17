# B0 当前工作区快照 r281

捕获时间（UTC）：2026-10-06T06:32:46.352341+00:00

- Python 源码、实验、测试和工具：836 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 测试证据：The B0-B8 completion audit regression now matches the latest audit by its source-state path instead of assuming equal version numbers. Prior focused run: 81 passed, 1 failed because that version-number assumption did not match. Final focused rerun after this capture will validate both pointer and evidence matching. Full suite not rerun.。
- 预测验收：not_passed; engineering regression is not predictive validation。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261006_r281.json](../results/agc_b0_current_snapshot_20261006_r281.json)。
