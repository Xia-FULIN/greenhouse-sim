# B0 当前工作区快照 r240

捕获时间（UTC）：2026-10-05T13:11:02.354483+00:00

- Python 源码、实验、测试和工具：814 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 测试证据：Full pytest after the first candidate integration: 1182 passed, 7 failed. Diagnosis: restoring the frozen shared replay source resolves six historical source-hash failures; one B8 pointer-hash check awaits recapture. Candidate targeted tests passed (74 relevant tests); no predictive acceptance implied.。
- 预测验收：not_passed; engineering regression is not predictive validation。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261005_r240.json](../results/agc_b0_current_snapshot_20261005_r240.json)。
