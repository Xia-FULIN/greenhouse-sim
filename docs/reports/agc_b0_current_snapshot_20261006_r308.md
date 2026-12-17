# B0 当前工作区快照 r308

该快照记录 2026-10-06 当前工作区状态；它是可追溯快照，不替代冻结 V1。相较 r307，本次新增当前源码 Reference 双步长成功前缀与局部 RH 边界事件审计，并接入 B8 证据校验；未改物理方程或后台回放配置。

- 机器清单：[agc_b0_current_snapshot_20261006_r308.json](../results/agc_b0_current_snapshot_20261006_r308.json)
- 纳入源/运行文件哈希：841 项
- 发布数据文件：24 项；与数据 manifest 匹配
- 定向测试：`tests/test_b8_capture_builder.py` 82 项通过；全仓测试未重跑
- Reference 的 10 区间前缀通过双步长阈值，但两个完整运行均在同一 top-air RH 边界失败；上游成因仍未确认
- 正式预测验收未通过；模型保持 `experimental` / `hold`
