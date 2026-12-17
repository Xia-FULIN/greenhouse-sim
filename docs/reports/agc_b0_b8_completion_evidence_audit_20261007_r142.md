# AGC B0–B8 完成证据清单审计 r142

基于 B8 不可变捕获 r238 与工作区快照 r355。清单审计检查登记证据的存在性与 JSON 可解析性，并保留每批开放项；不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失登记证据 0；非法 JSON 0。
- 9/9 批次仍有开放项；正式预测验收 `not_passed`；`completion_proven=false`。
- 本轮全仓测试：**1326 passed，837.69 秒**。这是工程/回归测试证据，不代表 AGC 预测验收通过，也不改变模型晋级状态。
- B1 登记证据 797 项、开放项 14 项。第二个 Reference 窗口的 Greenhouses 凝结方程配对结果和幕间流量系数敏感性均已纳入权威捕获；都属于回顾性候选敏感性，不是独立留出验证。
- B7 检查点 24/24，运行结束；不构成预测验证。B8 门禁继续 `ready=false`，模型 `experimental`、晋级 `hold`。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r142.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r142.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r238.md](agc_b8_authoritative_gate_inputs_20261007_r238.md)。
第二窗口凝结方程配对结果：[agc_b1_reference_glass_condensation_second_window_20261007_r1.md](agc_b1_reference_glass_condensation_second_window_20261007_r1.md)。
第二窗口幕间系数敏感性：[agc_b1_reference_second_screen_flow_sensitivity_20261007_r1.md](agc_b1_reference_second_screen_flow_sensitivity_20261007_r1.md)。
工作区快照：[agc_b0_current_snapshot_20261007_r355.md](agc_b0_current_snapshot_20261007_r355.md)。
