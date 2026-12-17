# AGC B0–B8 完成证据清单审计 r123

基于 B8 权威捕获 r218。此审计核对登记证据存在性和 JSON 可解析性；不替代各批次的科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次登记完整；缺失批次 0。
- 缺失证据：0；非法 JSON：0。
- 仍有开放项：9/9 批次。
- 当前源码全仓回归：**1304 passed**（731.58 秒，退出码 0）。这是软件工程回归，不是预测验收。
- 数据集清单：24/24 文件与既有 manifest 哈希一致。
- B3 已登记隔离的管路湿膜候选及其库存/潜热守恒测试；默认 pilot runner 未装配该组件。管壁温度、实际润湿/冷凝观测、AGC 参数校准和跨条件现场验证仍未具备，相关 B3 开放项保留。
- 正式预测验收：`not_passed`；`completion_proven=false`。
- 模型状态：`experimental`；晋级：`hold`；B8 门禁：`ready=false`。
- B8 稳定指针与不可变捕获 r218 字节一致。

因此，本次全仓通过只关闭了对应软件回归检查，不关闭 B0–B8 的数据语义、独立留出预测、物理状态可观测性或虚拟控制验收门槛。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r123.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r123.json)

权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r218.md](agc_b8_authoritative_gate_inputs_20261007_r218.md)

工作区快照：[agc_b0_current_snapshot_20261007_r343.json](../results/agc_b0_current_snapshot_20261007_r343.json)

候选结构审查：[agc_b3_pipe_film_candidate_closure_20261007_r1.md](agc_b3_pipe_film_candidate_closure_20261007_r1.md)
