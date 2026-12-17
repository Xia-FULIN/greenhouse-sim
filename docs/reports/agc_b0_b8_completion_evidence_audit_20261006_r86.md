# AGC B0–B8 完成证据审计 r86

审计对象：[B8 权威输入捕获 r179](../results/agc_b8_authoritative_gate_inputs_20261006_r179.json)。本审计检查登记证据文件存在性、JSON 可解析性和各批次未关闭事项；它不是预测验证或科学验收。

| 批次 | 状态 | 开放事项 | 主要未决边界 |
|---|---|---:|---|
| B0 | partial | 4 | 用户确认文档版本冲突；温室/设备几何；历史基线独立冻结身份；行级时间、权限和面积语义仍不完整 |
| B1 | acceptance_open | 12 | 六团队当前源细步长矩阵仍在运行；Reference 湿度边界故障；隐藏状态、独立观测和真正留出验证 |
| B2 | candidate_components_implemented_not_field_validated | 7 | CO₂ 重置/区间端点、雾化与灌溉实际量、侧幕执行链等缺少独立实测证据 |
| B3 | structural_closure_passed_field_validation_open | 3 | 隐藏表面温度、管壁/凝结证据、作物与根区跨条件现场验证 |
| B4 | candidate_command_actuator_chain_audited_AGC_realized_chain_open | 3 | AGC 命令至执行器及回读链、独立响应留出、Priva 行为验证 |
| B5 | not_passed | 3 | 后验/延迟可辨识性、独立留出成功、冻结且未触碰的最终测试集 |
| B6 | research_candidate_integration_open | 3 | 逐记录可用时间/延迟分布、隐藏状态可观测性、AGC 留出滤波验证 |
| B7 | completed_validation_not_passed | 5 | 独立最终留出、联合概率不确定性、预报版本、命令响应及联合预测门槛 |
| B8 | runtime_gate_and_robust_constrained_candidate_contract_implemented_fail_closed_not_AGC_validated | 3 | B5–B7 联合就绪、AGC 有据的预测接口/目标边界、不确定条件下的运行评估 |

## 审计结果

- 9/9 批次均有开放事项；登记证据缺失 0 项、无效 JSON 0 项。
- 全局正式预测验收为 `not_passed`；`model_status=experimental`，`promotion_status=hold`，B8 门禁 `ready=false`。
- B1 Oct-15 当前源细步长快照 r6：12 个单元预期、10 个已观测、8 个完整日单元；缺少 Ideas 与 Trigger 的 0.5 s 单元。已登记输入哈希匹配。任务进程在快照之后仍存活，因此数字表示快照时状态，不代表当前完成数。
- 该 B1 回放使用实测天气和执行器输出，属于历史回放/数值检查，不是自由运行预测，也不构成留出验证。

## 当前优先顺序判断

首先等待并审计剩余两个细步长单元，同时保留 Reference 湿度边界失败，不通过修改参数把失败“修好”。更根本的晋级阻断不是组件代码缺失，而是缺少逐记录时间/命令证据、独立隐藏状态/通量观测，以及预先冻结的独立时间和隔间留出集。后续实现可以继续扩展候选模型，但这些外部证据缺口不能由更复杂的状态方程或合成测试替代。

机器结果：[agc_b0_b8_completion_evidence_audit_20261006_r86.json](../results/agc_b0_b8_completion_evidence_audit_20261006_r86.json)
