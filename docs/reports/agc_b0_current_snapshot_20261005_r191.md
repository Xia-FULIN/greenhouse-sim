# B0 当前工作区快照 r191

捕获时间（UTC）：2026-10-05（快照机器时间见 JSON）

- Python 源码、实验、测试和工具：788 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 全量测试：`1135 passed, 1 failed`。唯一失败为 B8 current 指针仍绑定改动前的 `tests/test_b1_v1_default_replay_current_audit.py` 哈希，计划由 B8 r52 刷新后复测指针完整性；无预测验证结论。
- 预测验收：`not_passed; engineering regression is not predictive validation`。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或冻结的 V1 输出；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261005_r191.json](../results/agc_b0_current_snapshot_20261005_r191.json)。
