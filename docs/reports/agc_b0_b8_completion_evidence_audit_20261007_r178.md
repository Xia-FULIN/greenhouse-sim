# B0–B8 完成证据清单审计 r178

审计直接读取最新 B8 权威捕获 `agc_b8_authoritative_gate_inputs_20261007_r274.json`，检查其中登记的 9 个批次。

- 缺失批次：0；缺失证据文件：0；不可解析 JSON：0。
- 9 个批次均仍有开放事项。
- 正式预测验收：`not_passed`；模型状态：`experimental`；晋级状态：`hold`。
- 全仓软件测试：1,378 项通过、0 项失败（842.98 秒）；这不代表物理方程、独立留出预测或自动控制通过验收。
- B1 已登记当前源码下的 Reference 隐藏初态 3×3 敏感性证据；九个情景都在 RH 数值边界处中止，仍属候选诊断。
- 捕获关联 B0 快照：`agc_b0_current_snapshot_20261007_r379.json`，895 个源码文件；24 个数据文件均匹配既有 manifest 哈希。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r178.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r178.json)
