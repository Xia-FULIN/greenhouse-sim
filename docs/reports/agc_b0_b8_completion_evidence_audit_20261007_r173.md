# B0–B8 完成证据清单审计 r173

本审计直接读取当前权威 B8 捕获 `agc_b8_authoritative_gate_inputs_20261007_r268.json`，核对其中登记的 9 个批次。

- 缺失批次：0；缺失证据文件：0；不可解析 JSON：0。
- 9 个批次均仍有开放事项。
- 正式预测验收：`not_passed`；模型状态：`experimental`；晋级状态：`hold`。
- 整体完成条件未满足。本审计只核对证据清单存在性、JSON 可解析性与开放事项，不代表科学、预测或控制安全门槛通过。

工作区快照 `agc_b0_current_snapshot_20261007_r373.json` 记录 890 个源文件，24 个数据文件哈希与清单一致。新增机制级审计仅覆盖 9 月 5 日 Reference 一小时控制窗口；该窗口的基线与候选凝结通量均为零，不能解释 10 月 RH 越界窗口中候选的作用。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r173.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r173.json)
