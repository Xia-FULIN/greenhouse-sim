# AGC B0 当前工作区快照 r36

冻结 V1 legacy thermal-storage 与 V2 拓扑状态的显式迁移合同及专项回归测试。

- 源码/测试/实验/工具文件：**706** 项逐文件 SHA-256
- 发布数据：**24/24** 项与既有 manifest 匹配；原始数据未修改
- V1 thermal physics/observer、typed contracts、V2 adapter、conservation kernel、runtime/snapshot、多节点热模型专项：**185 passed**
- V2 拒绝未映射的 legacy 热储能状态；适配器只在调用者显式指定有容量的目标热节点时迁移
- B7 多起点：**24/24** episode 完成，但未通过预测验证门槛
- 全仓测试：未重跑；总体状态保持 `experimental / hold`

机器快照：[agc_b0_current_snapshot_20261001_r36.json](../results/agc_b0_current_snapshot_20261001_r36.json)。

SHA-256：`f96a95e06d15c79945be3b2c8c36c7d6fddfa60219b31690b2ba6771b81890d0`。

此快照只记录兼容字段迁移合同和当前工作区证据；B1 整体验收及预测性能仍未通过。
