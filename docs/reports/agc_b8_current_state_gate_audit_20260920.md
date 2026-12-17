# B8 当前状态准入审计（2026-09-20）

## 结论

基于当前权威状态文件，B8 预测控制仍被运行时准入门槛阻断。该结论来自对 B0–B8 状态文件的自动读取，不是手工复述报告中的 `hold` 标记。

当前状态：

```text
model_status = experimental
promotion_status = hold
b5_parameter_validation = not_passed
b6_state_estimation_validation = research_candidate
b7_predictive_validation = not_passed
```

因此不能构造当前 AGC 预测控制器。

## 证据边界

本审计证明：当前项目状态能够 fail-closed 地阻止 B8 控制器进入运行时。

运行时现在提供 `ConstrainedPredictiveController.from_authoritative_state()`，它只能从当前 B0–B8 状态文件读取 B5、B6、B7 和全局晋级状态；当前文件仍会在控制器构造前抛出准入错误。通用字符串映射接口保留给隔离的合成合同测试，不作为当前 AGC 运行时证据。

本审计不证明：AGC 预测精度、控制收益、运行安全性、天气不确定性下的控制效果，或已经获得生产控制许可。

`agc_b8_constrained_predictive_controller_contract_20260919.json` 中的全通过夹具只用于验证控制器接口合同，不代表当前 AGC 证据通过。新的当前状态审计为：

- `docs/results/agc_b8_current_state_gate_audit_20260920.json`
- `experiments/audit_b8_current_state_gate_20260920.py`
- `tests/test_b8_current_state_gate_audit.py`
- `tests/test_b8_authoritative_state_gate.py`

模型和晋级状态继续保持 `experimental / hold`。
