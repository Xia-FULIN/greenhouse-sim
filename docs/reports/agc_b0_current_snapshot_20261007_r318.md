# B0 当前工作区快照 r318

捕获时间（UTC）：2026-10-06T18:21:21.019750+00:00

- Python 源码、实验、测试和工具：853 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 测试证据：Full pytest after P1 command-bound arbiter and audit-source refresh: 1287 passed, 2 failed only because the current B8 pointer predates the newly registered r25 fogging reconciliation and changed B1 audit test hash; focused arbiter/closed-loop/surrogate/fogging/V1/B8-builder tests: 153 passed before B8 refresh. Full suite rerun pending after immutable B8 capture refresh.。
- 预测验收：not_passed; engineering regression is not predictive validation。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261007_r318.json](../results/agc_b0_current_snapshot_20261007_r318.json)。
