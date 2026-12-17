# AGC 玻璃温室 B0–B8 当前完成证据审计 r59

审计输入：2026-10-06 B8 当前捕获 r143（对应 B0 工作区快照 r277）。本审计仅检查登记的证据文件存在性、JSON 可解析性和开放门槛。

## 总结

- B0–B8 共 9 个批次，9 个批次仍有开放项；登记证据缺失 0 项、无效 JSON 0 项。
- 正式预测验收：`not_passed`；B8：`ready=false`；模型：`experimental`；晋级：`hold`。
- 当前工作区快照登记 836 个源码/实验/测试/工具文件及 24 个发布数据项；24 项均与既有数据 manifest 匹配。
- 先前完整回归为 1236 passed / 0 failed；该完整回归早于本轮补充。当前 B8 捕获及 B0–B1 诊断定向测试为 81 passed；完整套件本轮未重跑。

## B1 Reference 有效前缀补充诊断

本轮补充了 [有效轨迹前缀报告](agc_b1_reference_valid_prefix_convergence_20261006_r1.md)。其从 r3 保存的签名检查点中比较了 Reference 的 0.25 s 和 0.5 s 轨迹：共同成功前缀 10 个五分钟端点，最大热节点差 0.000939 °C、顶部空气含湿比差 5.22×10⁻⁷ kg/kg，登记前缀检查通过。

该结果仅表示短的共同成功前缀没有明显步长分叉；两种步长仍均于 2024-10-15 00:50 UTC 因 top-air RH 边界失败。它不证明隐藏状态或物理方程正确，也不解除 B1 的开放项、不构成整日收敛/独立留出/预测通过。当前 B8 门禁对原有 B1 开放项仍 fail-closed。

## 批次门槛概览

| 批次 | 状态 | 开放项数 | 核心缺口 |
|---|---|---:|---|
| B0 | `partial` | 4 | 文档冲突、关键几何、历史基线独立冻结证据、字段语义/权限/时间/面积基准。 |
| B1 | `acceptance_open` | 10 | Reference RH 边界失败、隐藏状态/热湿通量的独立约束、天气预报 vintage、未触碰时间和隔间留出。 |
| B2 | `candidate_components_implemented_not_field_validated` | 7 | CO₂实际质量流及区间语义、灌溉/排水边界、雾化实际输出、侧幕状态。 |
| B3 | `multinode_candidates_crop_root_cross_condition_structural_closure_passed_field_validation_open` | 3 | 隐藏表面温度、管壁/凝结观测、作物/根区跨条件现场验证。 |
| B4 | `candidate_command_actuator_chain_audited_AGC_realized_chain_open` | 3 | 实测命令—执行器响应与回读、独立命令响应留出、Priva 行为验证。 |
| B5 | `not_passed` | 3 | 参数后验/延迟可辨识、独立留出、真正未触碰的最终时间与隔间 cohort。 |
| B6 | `research_candidate_integration_open` | 3 | 逐记录可用时间/延迟分布、隐藏状态可观测性、AGC 留出滤波验证。 |
| B7 | `completed_validation_not_passed` | 5 | 未触碰测试集、不确定度传播、forecast vintage、命令响应留出、联合预测门槛。 |
| B8 | `runtime_gate_and_robust_constrained_candidate_contract_implemented_fail_closed_not_AGC_validated` | 3 | B5–B7 联合就绪、已验证预测接口和 AGC 目标边界、多情景闭环评估。 |

## 来源与复现

- [B8 门禁捕获 r143](../results/agc_b8_authoritative_gate_inputs_20261006_r143.json)
- [B0 工作区快照 r277](../results/agc_b0_current_snapshot_20261006_r277.json)
- [B1 有效前缀比较机器结果](../results/agc_b1_reference_valid_prefix_convergence_20261006_r1.json)
- [完成度机器审计](../results/agc_b0_b8_completion_evidence_audit_20261006_r59.json)
- 审计命令：`python experiments/audit_b0_b8_completion_evidence.py --source-state docs/results/agc_b8_authoritative_gate_inputs_20261006_r143.json --output-json docs/results/agc_b0_b8_completion_evidence_audit_20261006_r59.json`

