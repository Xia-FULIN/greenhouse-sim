# B0 当前工作区快照 r244

捕获时间（UTC）：2026-10-05T14:32:32.110953+00:00

- Python 源码、实验、测试和工具：817 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 测试证据：Full pytest after candidate implementation: 1192 passed, 1 failed in 862.03s; sole failure was test_current_gate_pointer_matches_immutable_capture_and_source_hashes because the pointer still captured the pre-edit B8 builder hash. The B8 capture is now refreshed; rerun that test and focused gate tests. Targeted thermal plus capture-builder suites: 121 passed in 4.99s. Engineering regression only, not predictive acceptance.。
- 预测验收：not_passed; engineering regression is not predictive validation。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261005_r244.json](../results/agc_b0_current_snapshot_20261005_r244.json)。
