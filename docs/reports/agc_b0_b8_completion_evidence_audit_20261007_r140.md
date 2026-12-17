# AGC B0–B8 完成证据清单审计 r140

基于新的不可变 B8 捕获 r236 与当前工作区快照 r355。该审计只核验已登记文件是否存在、JSON 是否可解析以及开放项是否仍被保留，不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失证据 0；非法 JSON 0。
- 9/9 批次仍有开放项；正式预测验收 `not_passed`；`completion_proven=false`。
- B1 新增第二个 Reference 冷湿/高幕位窗口敏感性记录：2024-11-09 16:45 UTC。现有合成夹具跑完 12 个区间；两组上游材料表系数情景均在 7 个区间后、17:25 UTC 触发顶空气 RH 105% 边界。
- 该复现说明候选状态边界问题并非仅出现在 2024-10-15 单一窗口；由于窗口是回顾性筛选、隐藏状态未观测、两组情景与基线的完成时长不同，不能据此验证物理过程、选择幕布系数或比较误差优劣。B1 保持开放。
- B1 当前登记证据 791 项、开放项 13 项；其他批次的开放项继续保留。
- B7 检查点 24/24，运行结束；这不构成预测验证或控制效果证据。
- B8 门禁继续 `ready=false`；全局模型 `experimental`、晋级 `hold`。
- 本轮针对新增敏感性、既有敏感性、B8 捕获构建器、权威状态门禁及完成清单的定向测试：109 passed。全仓测试未在这轮重跑。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r140.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r140.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r236.md](agc_b8_authoritative_gate_inputs_20261007_r236.md)。
第二窗口敏感性：[agc_b1_reference_second_screen_flow_sensitivity_20261007_r1.md](agc_b1_reference_second_screen_flow_sensitivity_20261007_r1.md)。
工作区快照：[agc_b0_current_snapshot_20261007_r355.md](agc_b0_current_snapshot_20261007_r355.md)。
