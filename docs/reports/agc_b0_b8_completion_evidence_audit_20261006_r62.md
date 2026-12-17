# AGC 玻璃温室 B0–B8 当前完成证据审计 r62

审计输入：B8 权威门禁捕获 r147，对应 B0 工作区快照 r281。审计用途仅为检查登记证据是否存在、JSON 是否可解析、开放门槛是否保留。

## 总结

- 九个批次均仍有开放项；登记证据缺失 0 项、无效 JSON 0 项。
- 正式预测验收：`not_passed`；门禁：`ready=false`；模型：`experimental`；晋级：`hold`。
- 当前快照登记 836 个源码/实验/测试/工具文件，24 个发布数据项全部匹配现有 manifest。
- 当前聚焦测试：82 passed。完整测试套件没有在本轮新增诊断后重跑；较早的 1236 passed / 0 failed 仅作为之前版本的历史回归结果。

## B1 Reference 有效前缀诊断

权威 B1 登记现包含 [Reference 有效轨迹前缀比较](agc_b1_reference_valid_prefix_convergence_20261006_r1.md)：从当前源六队 r3 回放的签名检查点中比较 0.25 s 与 0.5 s 两条保存轨迹。两者在 10 个共同成功的五分钟端点上，最大热节点差为 0.000939 °C，顶部空气含湿比差为 5.22×10⁻⁷ kg/kg，CO₂差为 0.0124 ppm，通量平衡残差上界为 6.80×10⁻⁹；前缀范围内登记检查通过。

这并未修复或解除失败：两种全日运行仍在 `2024-10-15T00:50:00Z` 因 top-air RH 状态边界而中止。结果只支持“这段短共同前缀未见明显步长分叉”，不能证明隐藏节点真实、参数正确、整日数值稳定或预测有效。B1 仍为 `acceptance_open`，对应开放项保留。

## 批次状态与主要未决项

| 批次 | 状态 | 开放项 | 主要缺口 |
|---|---|---:|---|
| B0 | `partial` | 4 | 官方版本冲突、有效几何、V1同期独立冻结证据及字段语义/权限/时间/面积基准。 |
| B1 | `acceptance_open` | 10 | Reference RH 失败的上游原因和隐藏状态独立约束；天气预报 vintage；独立时间与隔间留出。 |
| B2 | `candidate_components_implemented_not_field_validated` | 7 | CO₂阀流量/计量边界、灌溉排水语义、雾化读回、侧幕状态。 |
| B3 | `multinode_candidates_crop_root_cross_condition_structural_closure_passed_field_validation_open` | 3 | 隐藏表面温度、管壁/凝结数据、作物/根区现场验证。 |
| B4 | `candidate_command_actuator_chain_audited_AGC_realized_chain_open` | 3 | AGC 命令—执行器动态/读回与独立响应留出。 |
| B5 | `not_passed` | 3 | 参数后验/延迟可辨识、独立留出、未触碰的最终测试集。 |
| B6 | `research_candidate_integration_open` | 3 | 逐记录可用时间/延迟、隐藏状态可观测性及留出滤波验证。 |
| B7 | `completed_validation_not_passed` | 5 | 最终时间/隔间测试、不确定度传播、预报 vintage、命令响应和联合预测门槛。 |
| B8 | `runtime_gate_and_robust_constrained_candidate_contract_implemented_fail_closed_not_AGC_validated` | 3 | B5–B7 联合就绪、经验证的预测接口/目标边界及多情景控制评估。 |

## 来源与复现

- [B8 门禁捕获 r147](../results/agc_b8_authoritative_gate_inputs_20261006_r147.json)
- [B0 工作区快照 r281](../results/agc_b0_current_snapshot_20261006_r281.json)
- [B1 有效前缀机器结果](../results/agc_b1_reference_valid_prefix_convergence_20261006_r1.json)
- [完成证据审计机器结果](../results/agc_b0_b8_completion_evidence_audit_20261006_r62.json)
- 复现：`python experiments/audit_b0_b8_completion_evidence.py --source-state docs/results/agc_b8_authoritative_gate_inputs_20261006_r147.json --output-json docs/results/agc_b0_b8_completion_evidence_audit_20261006_r62.json`

