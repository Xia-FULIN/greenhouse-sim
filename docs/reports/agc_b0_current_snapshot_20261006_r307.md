# B0 当前工作区快照 r307

该快照记录 2026-10-06 当前工作区状态；它是可追溯快照，不替代冻结 V1。相较 r306，本次新增已完成三团队的 0.25/0.5 秒配对轨迹数值审计及 B8 完整性登记；未修改物理方程或后台回放输入。

- 机器清单：[agc_b0_current_snapshot_20261006_r307.json](../results/agc_b0_current_snapshot_20261006_r307.json)
- 纳入源/运行文件哈希：840 项
- 发布数据文件：24 项；与数据 manifest 匹配
- 定向测试：`tests/test_b8_capture_builder.py` 81 项通过；全仓测试未重跑
- 三团队全日配对检查通过预注册数值阈值；Reference 两步长边界失败，IDEAS/Trigger 仍缺失
- 该结果是回放中的数值一致性证据，不是预测验证；模型保持 `experimental` / `hold`
