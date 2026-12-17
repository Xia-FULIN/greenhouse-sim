# AGC B0–B8 完成证据审计 r97

审计对象：[B8 权威输入捕获 r191](../results/agc_b8_authoritative_gate_inputs_20261007_r191.json)。本次按当前登记清单检查批次覆盖、文件存在性和 JSON 可解析性；结果不替代物理模型、预测或控制验收。

## 当前门槛

- 全仓 `python -m pytest -q`：**1,276 项通过**，1 项第三方 `fontTools` 弃用警告，用时 865.10 秒。
- 9/9 批次仍有开放事项；登记证据缺失 0 项、无效 JSON 0 项。
- 正式预测验收仍为 `not_passed`；B8 `ready=false`；`model_status=experimental`、`promotion_status=hold`。

全仓测试通过只证明当前软件断言通过，不证明 AGC 参数已校准、隐藏状态已辨识、Priva 控制逻辑已复原，或自由运行/留出预测达到验收标准。

## 本轮代码边界变更

- B2 CO₂区间剂量适配器拒绝“正剂量值 + 未解决计数器重置语义”的矛盾记录。
- B6 迟到观测同化和快照恢复校验观测记录中的 `controller_read_time` 与实际同化读取时间一致。
- B1 雾化/排液旧证据仍绑定原始结果；新增两个明确的未参与运行源码漂移说明，没有把历史结果伪装成当前源码重跑，也没有提升其 AGC 证据等级。
- 六队 V1 冻结回放在当前运行源码下仍为 `bitwise exact`（审计 r17）。

这些变化不关闭 B0 字段/几何证据缺口、B1 Reference 顶部空气 RH 边界和独立留出要求、B2 设备实测边界、B3 隐藏节点观测、B5 参数可辨识性、B6 延迟/可观测性或 B7 独立预测门槛。

机器结果：[完成证据审计 JSON r97](../results/agc_b0_b8_completion_evidence_audit_20261007_r97.json)。
