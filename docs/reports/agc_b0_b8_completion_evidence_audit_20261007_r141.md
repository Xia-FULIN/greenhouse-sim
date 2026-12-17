# AGC B0–B8 完成证据清单审计 r141

基于 B8 不可变捕获 r237 与当前工作区快照 r355。此审计检查登记证据的存在性与 JSON 可解析性，并保留各批次开放事项；它不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失登记证据 0；非法 JSON 0。
- 9/9 批次仍有开放项；正式预测验收 `not_passed`；`completion_proven=false`。
- B1 新增第二个 Reference 玻璃凝结方程配对窗口：基线与 Greenhouses 方程候选在固定 0.25 s 步长下都完成同一组 12 个端点。候选 RH RMSE 为 2.946 个百分点，基线为 4.833；温度 RMSE 分别为 1.362°C 和 1.400°C。
- 这是已检查公开数据中的回顾性单团队条件回放，不是留出验证。玻璃温度、幕上空气状态、实际凝结水及幕位到物理闭合率的映射仍未观测/确认；不据此校准参数或晋级方程。
- B1 当前登记证据 797 项、开放项 14 项；B8 门禁继续 `ready=false`，全局模型 `experimental`、晋级 `hold`。
- B7 检查点 24/24，运行结束；不能据此声称预测验证通过。
- r237 后针对两个新增窗口、相关 B1/B8 注册与完成清单的定向测试：111 passed。全仓测试本轮未重跑。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r141.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r141.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r237.md](agc_b8_authoritative_gate_inputs_20261007_r237.md)。
第二窗口凝结方程配对结果：[agc_b1_reference_glass_condensation_second_window_20261007_r1.md](agc_b1_reference_glass_condensation_second_window_20261007_r1.md)。
第二窗口系数敏感性结果：[agc_b1_reference_second_screen_flow_sensitivity_20261007_r1.md](agc_b1_reference_second_screen_flow_sensitivity_20261007_r1.md)。
工作区快照：[agc_b0_current_snapshot_20261007_r355.md](agc_b0_current_snapshot_20261007_r355.md)。
