# B0–B8 完成证据清单审计 r177

审计直接读取最新 B8 权威捕获 `agc_b8_authoritative_gate_inputs_20261007_r273.json`，检查其中登记的 9 个批次。

- 缺失批次：0；缺失证据文件：0；不可解析 JSON：0。
- 9 个批次均仍有开放事项。
- 正式预测验收：`not_passed`；模型状态：`experimental`；晋级状态：`hold`。
- 完成条件未满足。本审计只核对证据清单存在性与 JSON 可读性，不代表科学、预测或控制安全门槛通过。
- 本次 B1 新增 Reference 隐藏初态 3×3 敏感性证据登记；九个组合均在顶部空气 RH 数值边界处中止，因此只作为候选敏感性证据。
- 捕获关联 B0 快照：`agc_b0_current_snapshot_20261007_r378.json`，895 个源码文件；24 个数据文件均匹配既有 manifest 哈希。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r177.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r177.json)
