# B0 当前工作区快照 r306

该快照记录 2026-10-06 当前工作区状态；它是可追溯快照，不替代冻结 V1。相较 r305，本次仅扩展 B8 对 r4 检查点审计 r3 的时间点证据绑定，并增加回归用例；未更改物理方程或正在运行的回放配置。

- 机器清单：[agc_b0_current_snapshot_20261006_r306.json](../results/agc_b0_current_snapshot_20261006_r306.json)
- 纳入源/运行文件哈希：839 项
- 发布数据文件：24 项；与数据 manifest 匹配
- 定向测试：`tests/test_b8_capture_builder.py` 80 项通过；全仓测试未重跑
- r4 矩阵 r3 时间点：8/12 格已有检查点，6/12 格完成整日；Reference 两步长均在 10 区间后出现边界失败；IDEAS/Trigger 尚无检查点
- 预测验收未通过；模型保持 `experimental` / `hold`
