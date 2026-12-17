# B0–B8 完成证据清单审计 r168

本次清单审计基于 B8 当前捕获 `agc_b8_authoritative_gate_inputs_20261007_r265.json` 和登记状态文件 `agc_b0_b8_current_state_20260919_r1.json`。

- 9 个批次均已登记；缺失批次 0。
- 缺失证据文件 0；无法解析的 JSON 0。
- 9 个批次仍有未关闭事项。
- 正式预测验收仍为 `not_passed`；模型状态 `experimental`，晋级状态 `hold`。
- 因此 B0–B8 完成条件未满足；本审计只验证证据清单的存在性、可解析性和开放事项，不代表科学或预测门槛通过。

当前工作区快照为 `agc_b0_current_snapshot_20261007_r370.json`（数据清单 24 个文件，哈希一致）。本轮 B7 多先验候选试验与定向测试属于诊断/工程证据，未改变候选默认关闭或晋级门槛。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r168.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r168.json)
