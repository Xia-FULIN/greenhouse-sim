# AGC B0 当前工作区快照 r56

日期：2026-10-01  
机器快照：[agc_b0_current_snapshot_20261001_r56.json](../results/agc_b0_current_snapshot_20261001_r56.json)  
SHA-256：`F0887934AA6EEFE2763C93E05F1A7F8E64D6AD6AA8EF6DC3A100C26CC1E82DA5`

- 706 个运行、测试、实验与工具 Python 源文件；24 个发布数据文件全部匹配数据 manifest。
- 本轮定向 B8、回放测试共 27 passed；另有 1 项在刷新 B8 指针前因捕获源码哈希尚未更新而按预期失败，随后需以刷新后的指针重新验证。
- 本次调整仅移除对不存在的 `batches.B3` 键的写入；B3 表面水膜场景仍以审计发现及来源哈希记录，不新增阶段批次，也不改变物理通量或 V1 默认路径。
- 最新完整全仓测试未重跑。

快照不表示 B0/B1/B3 完成、预测验证通过或模型晋级。模型状态仍为 `experimental/hold`。
