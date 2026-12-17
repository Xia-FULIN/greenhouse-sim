# B0 当前工作区快照 r224

捕获时间（UTC）：2026-10-05T08:26:05.504003+00:00

- Python 源码、实验、测试和工具：799 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 测试证据：Affected B6/EKF/UKF/closed-loop/B8/V1/fogging audit suite: 122 passed, including latest-correction snapshot restore and tampered future-availability rejection. Full suite prior to exact diagnostic-only drift refresh: 1162 passed, 2 stale fogging-source failures; full suite not rerun after refresh. Dataset manifest 24/24 matches.。
- 预测验收：not_passed; engineering regression is not predictive validation。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261005_r224.json](../results/agc_b0_current_snapshot_20261005_r224.json)。
