# B0 当前工作区快照 r310

该快照记录 2026-10-06 当前工作区状态；它是可追溯快照，不替代冻结 V1。相较 r309，本次更正 B6 审计中关于 UKF 闭环接入的事实判断，并更新 B8 注册器，未修改物理模型或正在运行的回放配置。

- 机器清单：[agc_b0_current_snapshot_20261006_r310.json](../results/agc_b0_current_snapshot_20261006_r310.json)
- 纳入源/运行文件哈希：841 项
- 发布数据文件：24 项；与数据 manifest 匹配
- `tests/test_b8_capture_builder.py`：83 项通过；UKF 闭环合成用例：1 项通过
- UKF 已有合成闭环软件路径；AGC 延迟、估计精度、隐藏态观测性及留出验证仍未证明
- 模型保持 `experimental` / `hold`
