# AGC B0–B8 完成证据审计 r90

审计对象：[B8 权威输入捕获 r183](../results/agc_b8_authoritative_gate_inputs_20261006_r183.json)。本审计检查登记证据存在性、JSON 可解析性与开放项；不会把数值稳定性或软件测试等同于预测/现场验证。

## 总门槛

- 9/9 批次仍有开放事项；登记证据缺失 0 项、无效 JSON 0 项。
- 正式预测验收 `not_passed`；B8 `ready=false`；`model_status=experimental`、`promotion_status=hold`。
- 当前捕获记录 V2 中央守恒/runtime/snapshot/closed-loop/composite-flux 测试 130 项通过，B0/B1/B8 注册测试 91 项通过；全仓测试未运行。

## B1 Oct-15 当前源矩阵

[最终矩阵报告](agc_b1_oct15_six_team_fine_step_convergence_20261006_r4.md)显示：12/12 团队-步长检查点均已生成，输入源码与数据哈希匹配；五个团队（Tomatonuts、Mugrow、AgriFusion、IDEAS、Trigger）各自完成 288 个区间的 0.25/0.5 s 两步长检查。Reference 的两个步长都在第 10 个区间、2024-10-15 00:50 UTC 因 `top_air` RH 超过 105% 状态边界而失败。因此 10/12 单元完成整日，整体 `all_checks_pass=false`；这是“运行覆盖完成但含失败”，不是全矩阵收敛通过。

五个通过团队的最大两步长差异：节点温度 0.0181 °C、室内含湿比 1.12e-5 kg/kg、幕上含湿比 1.01e-5 kg/kg、CO₂ 0.226 ppm；最大通量账本残差为 9.09e-9（按机器结果原记录）。这些只证明所选预先登记日历窗口的回顾性实测输入数值一致性，不证明模型方程充分、AGC 参数校准、留出预测或自由运行能力。

Reference 边界失败保留为后续调查对象；不能通过更改 RH 上限、Condensation 参数或隐藏初值来把矩阵改成“通过”。B1 仍需独立隐藏状态/通量观测和未触碰的时间/隔间留出验证。

机器结果：[agc_b0_b8_completion_evidence_audit_20261006_r90.json](../results/agc_b0_b8_completion_evidence_audit_20261006_r90.json)
