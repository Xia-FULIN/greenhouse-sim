# AGC B0 当前工作区快照 r48

日期：2026-10-01  
机器快照：[agc_b0_current_snapshot_20261001_r48.json](../results/agc_b0_current_snapshot_20261001_r48.json)  
SHA-256：`3094291FB5923148F8076B64CA96520E6B358E716CB04B7DDE46D18143376216`

- 707 个运行、测试、实验与工具 Python 源文件；24 个发布数据文件全部与现有 manifest 匹配。
- B1 状态边界修正通过 151 项聚焦回归测试，覆盖 V2-A 合同、守恒求解、运行时/快照、AGC 回放、数据合同和 P1 候选。
- `InventoryState` 现在在构造时拒绝非有限/负库存、非正干空气或 CO₂换算容量，以及非正的已知根区换算参数；`PhysicalState` 在入口拒绝无时区时间戳。
- 本次没有重跑全仓 pytest；不得解读为全仓全绿。

此快照用于更新证据指纹，不表示 B0/B1 完成、AGC 预测验证通过或候选模型晋级。模型仍为 `experimental`，晋级仍为 `hold`。
