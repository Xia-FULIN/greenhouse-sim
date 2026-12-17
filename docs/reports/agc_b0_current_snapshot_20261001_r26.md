# AGC B0 当前工作区快照 r26

本快照更新 B6 迟到观测估计会话候选的协方差不变量检查，并记录候选仍独立于运行时。

- 源码/测试/实验/工具文件：**706** 项逐文件哈希
- 发布数据：**24/24** 项与现有 manifest 匹配
- 定向 B6 会话、既有延迟重传播、EKF/UKF 测试：**23 passed**
- 全仓测试：未重跑
- B7 多起点检查点仍为 **16/24**；运行时代码未修改
- 模型状态 `experimental`；晋级 `hold`

机器快照：[agc_b0_current_snapshot_20261001_r26.json](../results/agc_b0_current_snapshot_20261001_r26.json)。

机器快照 SHA-256：`a6266efb9c81891d0fac08fcc3c10e4198e95e19d922f839f017a54249afa3a9`。

该快照只冻结文件与数据证据，不代表 B6 AGC 验证、B7 预测验证或 B0–B8 总体验收。
