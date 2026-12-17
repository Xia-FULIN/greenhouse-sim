# AGC B0–B8 完成证据清单审计 r143

基于 B8 不可变捕获 r239 与工作区快照 r356。清单审计检查登记证据的存在性与 JSON 可解析性，并保留每批开放项；不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失登记证据 0；非法 JSON 0。
- 9/9 批次仍有开放项；正式预测验收 `not_passed`；`completion_proven=false`。
- 当前源码的六队 V1 冻结回放审计 r25 与 r239 捕获绑定；结果为 `passed_current_v1_replay_with_floating_point_roundoff`，历史基线未覆盖。
- 资源边界函数新增有限值和布尔输入拒绝；定向资源/计量回归 37 项通过。全仓复跑为 1337 通过、1 失败；该单项是因为 r239 创建后尚未有匹配其来源捕获的完成证据审计，现由 r143 补齐。需重跑全仓测试后才能记录全量通过。
- B1 当前登记证据 799 项、开放项 14 项；B8 `ready=false`。模型仍为 `experimental`、晋级 `hold`。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r143.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r143.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r239.md](agc_b8_authoritative_gate_inputs_20261007_r239.md)。
V1 回放复核：[agc_b1_v1_default_replay_current_audit_20261007_r25.md](agc_b1_v1_default_replay_current_audit_20261007_r25.md)。
