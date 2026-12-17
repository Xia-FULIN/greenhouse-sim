# B0 当前工作区快照 r249

此快照在 2026-10-05 UTC 记录本轮 B1 RH 边界热湿分解代码、测试及其输入账本；它是当前工作区快照，不替代冻结的 V1 基线。

- Python 源码、实验、测试和工具：822 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 定向回归：73 passed（RH 分解、B8 捕获/门禁、B0 几何证据测试；当时排除了待快照刷新后校验的当前 B8 指针哈希测试）。
- 预测验收：`not_passed`；工程回归通过不等于预测验证通过。
- 模型状态保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261006_r249.json](../results/agc_b0_current_snapshot_20261006_r249.json)。
