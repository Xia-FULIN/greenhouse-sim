# AGC B0 当前工作区快照 r34

冻结管温双状态别名校验、B8 稳定发现去重及定向回归测试。

- 源码/测试/实验/工具文件：**706** 项逐文件 SHA-256
- 发布数据：**24/24** 项与既有 manifest 匹配；原始数据未修改
- V2 守恒、多节点热模型、runtime/snapshot、V1 adapter、B8 捕获器定向测试：**133 passed**
- 管温别名：冲突状态拒绝；单独的未初始化兼容管温仍可用
- B7 多起点：**24/24** episode 完成，但不是预测验证
- 全仓测试：未重跑；总体状态保持 `experimental / hold`

机器快照：[agc_b0_current_snapshot_20261001_r34.json](../results/agc_b0_current_snapshot_20261001_r34.json)。

SHA-256：`c90a6432c808c69da8c519d7dfa6d2727eb83227e57660f50146e344c03c8ecb`。

此快照不代表 B1 整体验收或预测性能通过。
