# AGC B0 当前工作区快照 r25

本快照登记独立的 B6 迟到观测估计会话候选及其测试，并保留 B7 正在运行时的代码边界。

- 源码/测试/实验/工具文件：**706** 项逐文件哈希
- 发布数据：**24/24** 项与现有 manifest 匹配
- 定向测试：B6 会话、既有延迟重传播、EKF/UKF、B8 捕获器和管路参数溯源共 **28 passed**
- 全仓测试：未重跑
- B7 多起点检查点：**16/24**，仍在执行；本次未改动其已导入运行时代码
- 全局状态仍为 `model_status=experimental`、`promotion_status=hold`

机器快照：[agc_b0_current_snapshot_20261001_r25.json](../results/agc_b0_current_snapshot_20261001_r25.json)。

机器快照 SHA-256：`0c9db4491eddd24993216992e22ec3689c6d5d562a0a032e2f8a81347d73772e`。

本快照只记录文件和数据证据，不代表 B0–B8 总体验收、B6 AGC 验证、B7 预测验证或模型晋级。
