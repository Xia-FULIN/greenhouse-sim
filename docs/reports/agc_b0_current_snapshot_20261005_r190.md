# B0 当前工作区快照 r190

捕获时间（UTC）：2026-10-05T00:51:26.604629+00:00

- Python 源码、实验、测试和工具：788 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 测试证据：Full repository suite before the narrow B8 open-item wording patch: python -m pytest -q, 1132 passed, 0 failed in 879.78s on 2026-10-05. After that audit-only patch: tests/test_b8_capture_builder.py, 53 passed in 3.95s; full suite not rerun after this patch. No predictive validation claim.。
- 预测验收：not_passed; engineering regression is not predictive validation。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261005_r190.json](../results/agc_b0_current_snapshot_20261005_r190.json)。
