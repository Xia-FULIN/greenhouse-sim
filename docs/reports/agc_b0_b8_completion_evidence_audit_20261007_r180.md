# B0–B8 完成证据清单审计 r180

本次审计读取 B8 权威捕获 `agc_b8_authoritative_gate_inputs_20261007_r276.json`，检查 9 个批次登记的证据文件。

- 缺失批次：0；缺失证据文件：0；不可解析 JSON：0。
- 9 个批次均仍有开放事项，整体尚未完成。
- 当前源码全量 pytest：1,381 项通过、0 项失败，耗时 741.92 秒。该结果是软件回归证据，不代表预测验证或实测场验证。
- 正式预测验收：`not_passed`；模型状态：`experimental`；晋级状态：`hold`。
- B0 快照 r381 登记 897 个源码/实验/测试/工具文件；24 个数据文件均与既有 manifest 哈希匹配。
- 本轮未修改物理方程、模型默认值或状态晋级；V1 对照与既有开放问题保持不变。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r180.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r180.json)
