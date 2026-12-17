# B0 当前工作区快照 r193

捕获时间（UTC）：2026-10-05（精确时间见机器快照）

- Python 源码、实验、测试和工具：788 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 全量回归历史结果：`1135 passed, 1 failed`；唯一失败为 B8 r51 指针中的旧测试源码哈希。r52 刷新指针后，受影响组合测试 `93 passed`（包含指针完整性测试）。本轮 B0/B8 捕获器、面积分类审计及覆盖审计组合测试 `55 passed`，知识库验证 `VERIFY OK`；未重跑全量套件。
- 预测验收仍为 `not_passed`；工程回归不构成预测验证。V1 冻结输出与原始数据未覆盖。
- 模型保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261005_r193.json](../results/agc_b0_current_snapshot_20261005_r193.json)。
