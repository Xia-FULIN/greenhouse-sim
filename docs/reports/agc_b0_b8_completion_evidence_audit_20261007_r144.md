# AGC B0–B8 完成证据清单审计 r144

基于 B8 不可变捕获 r240 与工作区快照 r355。清单审计检查登记证据的存在性与 JSON 可解析性，并保留每批开放项；不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失登记证据 0；非法 JSON 0。
- 9/9 批次仍有开放项；正式预测验收 `not_passed`；`completion_proven=false`。
- 全仓回归：**1338 passed，751.02 秒**。这是工程/回归证据，不代表 AGC 预测验收或模型晋级。
- 资源边界辅助函数现拒绝 `NaN`、无穷值和布尔输入；有效输入计算保持不变。专门资源/计量测试 37 项通过；六队 V1 回放新审计 r25 仍在既定浮点容差内一致，历史基线未覆盖。
- B1 登记证据 799 项、开放项 14 项；B2 开放 7 项；B3 开放 3 项。B8 `ready=false`，模型仍为 `experimental`、晋级 `hold`。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r144.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r144.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r240.md](agc_b8_authoritative_gate_inputs_20261007_r240.md)。
V1 回放复核：[agc_b1_v1_default_replay_current_audit_20261007_r25.md](agc_b1_v1_default_replay_current_audit_20261007_r25.md)。
