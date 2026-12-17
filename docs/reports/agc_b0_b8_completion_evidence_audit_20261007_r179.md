# B0–B8 完成证据清单审计 r179

审计直接读取最新 B8 权威捕获 `agc_b8_authoritative_gate_inputs_20261007_r275.json`，检查其中登记的 9 个批次。

- 缺失批次：0；缺失证据文件：0；不可解析 JSON：0。
- 9 个批次均仍有开放事项。
- 正式预测验收：`not_passed`；模型状态：`experimental`；晋级状态：`hold`。
- 全仓软件测试上次于 B0 r379 运行：1,378 项通过、0 项失败。当前管温零值六团队敏感性及其 B7/B8 登记相关定向测试：106 项通过；全仓测试未在本次诊断源码变更后重跑。
- 新增 B7 六团队管温零值敏感性：五个零值团队的“保留数值零”候选运行均触发 RH 边界；非零管温负控制两策略轨迹相同。该结果不能裁定零值语义或泵状态。
- 捕获关联 B0 快照：`agc_b0_current_snapshot_20261007_r380.json`，897 个源码文件；24 个数据文件均匹配既有 manifest 哈希。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r179.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r179.json)
