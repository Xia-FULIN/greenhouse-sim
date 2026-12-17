# B0 当前工作区快照 r192

捕获时间（UTC）：2026-10-05（精确时间见机器快照）

- Python 源码、实验、测试和工具：788 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 全量回归结果：`1135 passed, 1 failed`；唯一失败是 B8 r51 current 指针仍记录改动前的测试源码哈希。B8 r52 刷新指针后，受影响的定向组合测试 `93 passed`（6.85 秒），包含 current 指针与源码哈希检查；全量套件未在刷新后重跑。
- 预测验收仍为 `not_passed`；工程回归不构成预测验证。
- 冻结 V1 输出和原始数据未被覆盖；模型保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261005_r192.json](../results/agc_b0_current_snapshot_20261005_r192.json)。
