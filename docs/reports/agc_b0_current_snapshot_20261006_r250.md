# B0 当前工作区快照 r250

此快照在 2026-10-05 UTC 记录 Reference 顶部空气 RH 失败子步分解、B8 登记幂等性修正及相关回归。它是当前工作区快照，不替代冻结的 V1 基线。

- Python 源码、实验、测试和工具：822 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 定向回归：73 passed；为先捕获新的不可变 B8 指针，当前指针哈希测试在捕获前排除。
- 预测验收：`not_passed`；工程回归通过不等于预测验证通过。
- 模型状态保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261006_r250.json](../results/agc_b0_current_snapshot_20261006_r250.json)。
