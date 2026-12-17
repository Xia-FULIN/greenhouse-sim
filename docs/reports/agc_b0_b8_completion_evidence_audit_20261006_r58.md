# AGC 玻璃温室 B0–B8 当前完成证据审计 r58

捕获时间（UTC）：2026-10-06；审计输入：`docs/results/agc_b8_authoritative_gate_inputs_20261006_r142.json`。

## 结论

当前九个批次均保留开放项。登记证据文件缺失 0 项、无效 JSON 0 项；正式预测验收为 `not_passed`，模型仍为 `experimental`，晋级仍为 `hold`。本审计检查证据登记和开放门槛，不证明模型预测有效。

本次刷新很重要：前一份 r57 审计输入仍指向 2026-09-19 的状态快照；r58 改用 2026-10-06 的权威门禁捕获。开放项数量不能与 r57 直接作“新增/关闭”比较，因为两次输入的状态结构和证据范围不同。

## 批次状态

| 批次 | 当前状态 | 开放项数 | 主要未决证据 |
|---|---|---:|---|
| B0 | `partial` | 4 | 文档冲突待确认；几何/有效面积和流量系数不足；历史基线的独立同期哈希不足；部分字段语义、权限、可用时间、区间边界和面积基准未定。 |
| B1 | `acceptance_open` | 10 | Reference 团队 top-air RH 边界失败尚未解决；隐藏状态初始化/热湿耦合需独立观测；天气预报版本时间缺失；独立时间与隔间留出未通过。 |
| B2 | `candidate_components_implemented_not_field_validated` | 7 | CO₂阀实际质量流、计量重置和区间端点；灌溉/排液计量分母；雾化实际输出；侧幕实际位置及动态等缺测。 |
| B3 | `multinode_candidates_crop_root_cross_condition_structural_closure_passed_field_validation_open` | 3 | 隐藏表面温度、管壁/凝结证据，以及完整作物/根区跨条件现场验证。 |
| B4 | `candidate_command_actuator_chain_audited_AGC_realized_chain_open` | 3 | AGC 实测命令—执行器动态/回读链、独立命令响应留出及 Priva 行为验证。 |
| B5 | `not_passed` | 3 | 参数后验和延迟感知可辨识性、独立留出、真正未触碰的时间/隔间测试集。 |
| B6 | `research_candidate_integration_open` | 3 | 逐记录可用时间与延迟分布、隐藏节点可观测性、AGC 留出滤波及不确定度验证。 |
| B7 | `completed_validation_not_passed` | 5 | 独立最终测试集、参数不确定度传播、预报版本时间、命令响应留出和联合预测门槛。 |
| B8 | `runtime_gate_and_robust_constrained_candidate_contract_implemented_fail_closed_not_AGC_validated` | 3 | B5–B7 联合就绪、经验证的预测接口/AGC 目标边界、多情景控制评估。 |

## 本轮数值证据的解释边界

2024-10-15 的六团队 0.25/0.5 s 回放是使用实测天气和实测执行器的回顾性步长敏感性检查，不是自由运行预测或留出验证。该窗口中 5/6 团队通过登记检查；Reference 在两种步长均于同一事件触发 top-air RH 边界错误。已有分解显示失败子步发生轻微降温且净移除水汽，冷却对 RH 的正向影响超过水汽移除的负向影响；这解释边界跨越的局部算术，不验证顶部空气初始湿度、隐藏状态真值或凝结参数。

因此不放宽 105% 边界、不裁剪水量，也不以移除玻璃/顶部空气换热作为修复。仍需独立顶部空气湿度、玻璃温度/凝结观测，或可验证的初始化与通量证据，才能区分隐藏状态先验与热湿方程误差。

## 复现与来源

- 证据门禁捕获：[agc_b8_authoritative_gate_inputs_20261006_r142.json](../results/agc_b8_authoritative_gate_inputs_20261006_r142.json)
- 当前源码/数据快照：[agc_b0_current_snapshot_20261006_r276.json](../results/agc_b0_current_snapshot_20261006_r276.json)
- 六团队步长检查：[agc_b1_oct15_six_team_fine_step_convergence_20261006_r3.md](agc_b1_oct15_six_team_fine_step_convergence_20261006_r3.md)
- 机器审计：[agc_b0_b8_completion_evidence_audit_20261006_r58.json](../results/agc_b0_b8_completion_evidence_audit_20261006_r58.json)
- 审计复现：`python experiments/audit_b0_b8_completion_evidence.py --source-state docs/results/agc_b8_authoritative_gate_inputs_20261006_r142.json --output-json docs/results/agc_b0_b8_completion_evidence_audit_20261006_r58.json`

