# B0 当前工作区快照 r270

机器清单：[agc_b0_current_snapshot_20261006_r270.json](../results/agc_b0_current_snapshot_20261006_r270.json)。

- 源码、测试、实验和工具：833 项逐文件登记。
- 发布数据：24 项，全部与既有数据 manifest 匹配。
- 当前 V1 回放复核 r10：六团队 bitwise exact。
- 全仓 pytest 的最近一次完整结果（在 r270 后续审计接线修改之前）：1,217 项通过，18 项因当前 `conservation_solver.py` 与历史审计产物 SHA-256 不一致而失败。其后绝对零度 r4 已定向复核通过（76 项）；B8 捕获器定向运行仍发现其他旧源码绑定记录，故当前工作区尚未取得完整回归通过结果。
- 该快照不取代冻结 V1 基线。预测验收未通过；模型仍为 `experimental`，晋级状态为 `hold`。
