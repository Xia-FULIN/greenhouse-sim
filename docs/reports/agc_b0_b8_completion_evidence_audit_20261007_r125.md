# AGC B0–B8 完成证据清单审计 r125

基于 B8 权威捕获 r220 与工作区快照 r345。清单审计核对登记证据存在性和 JSON 可解析性，不替代各批次科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失批次 0。
- 缺失证据 0；非法 JSON 0；仍有开放项 9/9 批次。
- B8 快照记录的当前相关工程回归：103 项通过，覆盖故障运行时、旧合成故障审计和 B8 捕获器；捕获后又运行包含权威门禁测试的同一相关测试组，107 项通过。本次未重跑全仓测试。
- V1 六团队当前默认路径审计 r23：无冻结字段差异，数值叶子只出现声明容差内的浮点舍入；这证明 V1 兼容，不证明 V2 等价或预测性能。
- 发布数据 manifest：24/24 文件哈希匹配。
- B7 新增五种合成执行器故障进入 V2 CO2 状态更新及资源账本，并验证检查点恢复；现场故障/命令读回证据仍开放。
- 正式预测验收 not_passed；completion_proven=false；模型 experimental；晋级 hold；B8 ready=false。
- B8 当前稳定指针与不可变捕获 r220 字节一致。

该证据推进了候选故障情景的端到端软件链，但没有关闭 B7 的现场响应、传感器故障或不确定性传播门槛，也没有完成整体 B0–B8 目标。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r125.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r125.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r220.md](agc_b8_authoritative_gate_inputs_20261007_r220.md)。
工作区快照：[agc_b0_current_snapshot_20261007_r345.json](../results/agc_b0_current_snapshot_20261007_r345.json)。
故障候选报告：[agc_b7_actuator_fault_runtime_candidate_20261007_r1.md](agc_b7_actuator_fault_runtime_candidate_20261007_r1.md)。
