# B0–B8 完成证据清单审计 r172

审计直接读取当前权威 B8 捕获 `agc_b8_authoritative_gate_inputs_20261007_r267.json`，检查其中登记的 9 个批次。

- 缺失批次：0；缺失证据文件：0；不可解析 JSON：0。
- 9 个批次均仍有开放事项。
- 正式预测验收：`not_passed`；模型状态：`experimental`；晋级状态：`hold`。
- B0–B8 完成条件未满足。本审计只验证清单与开放事项，不代表科学、预测或控制安全门槛通过。

工作区快照 `agc_b0_current_snapshot_20261007_r372.json` 记录 888 个源文件；24 个数据文件与数据清单哈希一致。9 月 5 日跨日期窗口中，凝结候选对三个可观测指标 RMSE 无变化；但候选凝结通量是否启动未被该试验直接记录，且该日期不是独立留出。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r172.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r172.json)
