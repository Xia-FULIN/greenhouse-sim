# AGC B0–B8 完成证据清单审计 r138

基于 B8 不可变捕获 r233 和当前工作区快照 r355。该清单审计检查已登记证据的存在性与 JSON 可解析性；不替代批次科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失证据 0；非法 JSON 0。
- 9/9 批次仍有开放项；正式预测验收 `not_passed`；`completion_proven=false`。
- B1 新增 Reference 幕间空气交换系数敏感性证据：比较测试夹具值与 Greenhouses Library 材料表中的两个系数情景；三种配置的 RH 越界时点非单调。新增结果不能识别 AGC 幕布材料或隐藏状态，B1 保留开放。
- B1 当前登记证据 785 项、开放项 12 项；其余批次仍保持各自开放状态。
- B7 检查点 24/24，运行结束；这不构成预测验证或控制效果证据。
- B8 门禁继续 `ready=false`；全局模型 `experimental`、晋级 `hold`。
- 本轮权威捕获、门禁、完成清单及相关敏感性注册回归测试：**107 passed**。全仓 1320 项测试通过发生在本轮新增敏感性实验之前，因此不作为本次新增代码的全量回归结果。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r138.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r138.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r233.md](agc_b8_authoritative_gate_inputs_20261007_r233.md)。
工作区快照：[agc_b0_current_snapshot_20261007_r355.md](agc_b0_current_snapshot_20261007_r355.md)。
