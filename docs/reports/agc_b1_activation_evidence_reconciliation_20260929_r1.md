# B1 基础回放零值边与显式动作情景对账

本审计把两种不能混为一谈的证据并列：基础边图来自选定区间的发布天气/执行器回放；组合动作矩阵则在仲裁后注入合成候选命令。后者可证明候选软件路径在该情景中输出通量，不会把基础回放的零值重写成 AGC 已观察动作。

| 路径 | 基础回放状态 | 候选动作情景 | 正通量运行数 | 目标执行器响应 | 守恒/相变 | 候选通量范围 |
|---|---|---|---:|---:|---:|---:|
| hydronic_supply_to_pipe | `not_observed_activation_unproven` | `roof_ventilation_plus_hydronic_heating` | 18/18 | 18/18 | 18/18 / 18/18 | 81583.7–102309 J m-2 |
| co2_injection | `observed_zero_only` | `ventilation_co2_and_irrigation` | 18/18 | 18/18 | 18/18 / 18/18 | 7.99218e-05–8e-05 kg CO2 m-2 |
| irrigation_delivery | `observed_zero_only` | `ventilation_co2_and_irrigation` | 18/18 | 18/18 | 18/18 / 18/18 | 0.0012–0.0012 kg water m-2 |
| fogging_vaporization | `not_observed_activation_unproven` | `ventilation_plus_fogging_pulses` | 18/18 | 18/18 | 18/18 / 18/18 | 0.00299961–0.009625 kg water m-2 |

## 解释边界

- 加热、CO₂、灌溉和雾化候选路径在该六队×三窗口合成矩阵中均有正通量；每类 18 条运行均完成且目标执行器/路径指标、全局热/干空气/水/CO₂余额和相变配对门槛通过。
- 这不是现场动作回放：命令在约束后注入；窗位、加热、CO₂、灌溉和雾化使用的候选请求/场景不能用于辨识真实气候计算机逻辑或因果响应。
- 雾化未蒸发液体排出到排液边界的正通量没有被该对账证明，继续标为 activation unproven。
- 所有基础回放的 `observed_zero_only` / `not_observed_activation_unproven` 标签保留；正情景证据是独立字段，不能替代实际 AGC 观测。
- 结果仅是软件路径与记账合同证据，不验证参数物理真值、边界完整性、预测准确度或策略安全性。

机器证据：`docs/results/agc_b1_activation_evidence_reconciliation_20260929_r1.json`
来源：`docs/results/agc_b1_expected_edge_spec_audit_20260929_r1.json`；`docs/results/agc_b1_composite_cross_condition_matrix_v2.json`

模型状态：`experimental`；晋级状态：`hold`。
