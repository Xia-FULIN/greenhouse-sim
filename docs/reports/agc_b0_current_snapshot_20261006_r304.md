# B0 当前工作区快照 r304

该快照记录 2026-10-06 当前工作区状态；它是可追溯快照，不替代冻结 V1。相较 r303，本次只增加并核验了 B8 对 Oct-15 r4 三份部分检查点的严格登记逻辑与测试；没有更改运行中的物理模型或活动回放输入。

- 机器清单：[agc_b0_current_snapshot_20261006_r304.json](../results/agc_b0_current_snapshot_20261006_r304.json)
- 纳入源/运行文件哈希：838 项
- 发布数据文件：24 项；与数据 manifest 匹配
- 定向测试：`tests/test_b8_capture_builder.py` 78 项通过；全仓测试未重跑
- 预测验收：未通过；本次改动只改善证据登记，不构成物理模型或预测验证
- B1 r4 检查点仍只有三团队的 0.25 秒部分矩阵，闭合状态为 `review_required`；模型维持 `experimental` / `hold`
