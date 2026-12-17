# AGC 玻璃温室 B0–B8 执行状态增补 r45

日期：2026-10-02。承接 r44；完成旧版 Reference B4 影子回放后，核实并登记其结果边界。

- Reference 五情景回放现已结束：0/5/10/20/30 min 每种情景 21,168 次决策（21,181 条源记录），每种缺少时间对齐天气 13 条。输出 `status=completed_candidate_decision_diagnostics`。
- 该回放的 `run_provenance` 为空，因为进程早于来源哈希合同启动；不回填或伪造哈希。五个情景把相同延迟同时施加到设定值和传感器观察，不能分离传感器可用性、VIP、执行器因果延迟。
- B4 报告、机器 JSON 已登记在 B8 r142，并绑定哈希；finding 更正为“回放完成但无运行时 provenance”。控制行为验证仍开放：这是 surrogate 决策诊断，不推进物理状态、不模拟执行器动态，也不等价于 Priva 复原。
- B3 r5 的四项证据继续登记，状态仍是隐藏状态敏感性候选、非 AGC 验证。
- B0 r93：720 源文件、manifest 24/24；B8 r142：B7 24/24、`ready=false`。定向测试记录为 B3/B7 套件 15 passed in 74.56s，及更新后 B8/B3 合同 23 passed, 1 deselected in 0.39s；全仓测试未运行。
- 完成审计 r39：9/9 批次仍开放，登记证据缺失 0、非法 JSON 0，预测验收未通过，`completion_proven=false`；模型 `experimental`、晋级 `hold`。

关键证据：[B3 r5 报告](agc_b3_surface_film_hidden_temperature_sensitivity_20261002_r5.md)、[B4 Reference 回放报告](agc_b4_shadow_controller_replay_20261002_r1.md)、[B0 r93](agc_b0_current_snapshot_20261002_r93.md)、[B8 r142](agc_b8_authoritative_gate_inputs_20261002_r142.md)、[完成审计 r39](agc_b0_b8_completion_evidence_audit_20261002_r39.md)。

B0–B8 总目标继续开放。本轮完成的是候选水膜敏感性工具链修复/登记和旧 B4 回放的边界审计，不是完整建模计划或预测验收完成。
