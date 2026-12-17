# B0 当前工作区快照 r305

该快照记录 2026-10-06 当前工作区状态；它是可追溯快照，不替代冻结 V1。相较 r304，本次新增了 Oct-15 r4 检查点矩阵的可重复时间点审计器及 B8 登记逻辑；没有更改运行中的物理方程、候选参数或回放输入。

- 机器清单：[agc_b0_current_snapshot_20261006_r305.json](../results/agc_b0_current_snapshot_20261006_r305.json)
- 纳入源/运行文件哈希：839 项
- 发布数据文件：24 项；与数据 manifest 匹配
- 定向测试：`tests/test_b8_capture_builder.py` 79 项通过；全仓测试未重跑
- B1 r4 时间点审计（r2）：捕获时 8/12 检查点已出现，6/12 完成整日；剩余单元与 Reference 边界失败保留
- 预测验收未通过；模型保持 `experimental` / `hold`
