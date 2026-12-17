# AGC B0–B8 完成证据审计 r87

审计对象：[B8 权威输入捕获 r180](../results/agc_b8_authoritative_gate_inputs_20261006_r180.json)。本审计核验登记文件存在性、JSON 可解析性和开放事项；不等同于物理模型、预测能力或现场可用性验收。

## 总状态

- 9/9 批次仍有开放事项；登记证据缺失 0 项、无效 JSON 0 项。
- 正式预测验收仍为 `not_passed`；`model_status=experimental`、`promotion_status=hold`、B8 门禁 `ready=false`。
- B0 仍有 4 项开放事项。新的 PDF 差异复核已更正一项旧标签：两版 Table 4 控制行相同；仍有两项测量定义差异待确认（灌溉累计分钟字段存在性、排液单位/分母）。20240614_2 继续作为主文档。
- B1 Oct-15 当前源矩阵最近的逐格快照 r6 记录 10/12 个检查点、8/12 完整日单元，缺 Ideas 与 Trigger 的 0.5 s 单元；已记录输入哈希匹配。该快照时原始计算进程仍活跃，数字不是当前最新完成数。结果是实测输入的回顾性数值回放，不是独立留出或自由运行预测。

## 批次开放项摘要

| 批次 | 当前状态 | 主要剩余门槛 |
|---|---|---|
| B0 | partial | 几何/面积参数、时间与权限语义、历史基线独立冻结身份、两项真实文档测量差异 |
| B1 | acceptance_open | 完成当前源细步长矩阵；Reference 顶层 RH 边界失败；独立隐藏状态/通量观测与留出验证 |
| B2 | candidate_components_implemented_not_field_validated | 计量重置/区间语义、实际设备输出、CO₂/灌溉/排液与雾化边界证据 |
| B3 | structural_closure_passed_field_validation_open | 隐藏表面状态、管壁/凝结观测、作物/根区跨条件现场验证 |
| B4 | candidate_command_actuator_chain_audited_AGC_realized_chain_open | 命令—执行器—回读链和独立响应验证 |
| B5 | not_passed | 参数/延迟可辨识性、独立留出及冻结最终测试集 |
| B6 | research_candidate_integration_open | 可用时间/延迟分布、隐藏状态观测性、AGC 留出滤波验证 |
| B7 | completed_validation_not_passed | 未触碰的最终留出、联合不确定性、预报版本、命令响应与联合预测门槛 |
| B8 | runtime_gate_and_robust_constrained_candidate_contract_implemented_fail_closed_not_AGC_validated | B5–B7 联合就绪、AGC 有据的预测目标与约束、参数/执行器不确定下评估 |

## 机器结果

[agc_b0_b8_completion_evidence_audit_20261006_r87.json](../results/agc_b0_b8_completion_evidence_audit_20261006_r87.json)
