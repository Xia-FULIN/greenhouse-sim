# AGC B0–B8 完成证据审计 r94

审计对象：[B8 权威输入捕获 r187](../results/agc_b8_authoritative_gate_inputs_20261006_r187.json)。本轮已在当前工作树完成全仓回归，并保留既有物理/预测验收边界。

## 当前门槛

- 全仓 `python -m pytest -q`：**1,272 项通过**，1 项依赖库弃用警告，用时 885.26 秒。
- 9/9 批次仍有开放事项；登记证据缺失 0 项、无效 JSON 0 项。
- 正式预测验收仍为 `not_passed`；B8 `ready=false`；`model_status=experimental`、`promotion_status=hold`。

全仓测试证明软件断言通过，不证明 AGC 参数已校准、隐藏状态已辨识、Priva 控制逻辑已复原，或自由运行/留出预测达到验收标准。

## B1 Reference 边界审计

当前来源的 0.125 s 精确子步重放继续定位到 `top_air` RH 105.000417% 的边界失败；UTC 记录、实例配置指纹和输入来源哈希均已复核。该结果解释最后一步微冷却触发越界，但幕上空气状态仍无直接观测，轨迹接近饱和的原因尚未识别。没有改 RH 上限、物理参数或默认模型。

完整 B0–B8 仍受开放的计量/控制链、隐藏状态观测、校准和独立时间/隔间留出预测等门槛约束；全仓测试通过不改变这些状态。

机器结果：[完成证据审计 JSON r94](../results/agc_b0_b8_completion_evidence_audit_20261006_r94.json)。
