# B0 当前工作区快照 r221

捕获时间（UTC）：2026-10-05T08:21:25.774255+00:00

- Python 源码、实验、测试和工具：799 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 测试证据：Full pytest before refreshing one known diagnostic-only source drift: 1162 passed, 2 failed in fogging-drainage reconciliation because v2_closed_loop.py hash was stale. Added exact old/current hash scope to the audit, regenerated reconciliation r19, and its focused reconciliation/V1/B8 source-binding tests passed (6 passed). The entire suite was not rerun after this evidence refresh; dataset manifest 24/24 matches.。
- 预测验收：not_passed; engineering regression is not predictive validation。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261005_r221.json](../results/agc_b0_current_snapshot_20261005_r221.json)。
