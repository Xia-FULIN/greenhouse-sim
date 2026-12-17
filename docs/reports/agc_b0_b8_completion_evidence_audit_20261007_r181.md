# B0–B8 完成证据清单审计 r181

本次审计读取 B8 权威捕获 agc_b8_authoritative_gate_inputs_20261007_r277.json，检查 9 个批次登记的证据文件。

- 缺失批次：0；缺失证据文件：0；不可解析 JSON：0。
- 9 个批次仍有开放事项，整体尚未完成。
- B0 的 4TU 时点状态已纠正：官方记录 API 现可解析到 DOI v1、记录级 CC BY 4.0 和三个文件清单项；移除了“当前接口仍在维护、记录映射未解决”的过时开放项。
- 未下载或检查 Timeseries/Canopy Camera ZIP 成员；文件级许可、第三方材料和再分发范围仍未核实。
- 最新全仓 pytest（B0 r381）：1,381 项通过、0 项失败，早于本轮 B0 审计代码变更；本轮相关定向测试 8 项通过、0 项失败。物理模型代码未变，本轮不声称全仓回归已覆盖新审计代码。
- 正式预测验收：not_passed；模型状态：experimental；晋级状态：hold。
- B0 快照 r382 登记 897 个源码/实验/测试/工具文件；24 个数据文件均与既有 manifest 哈希匹配。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r181.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r181.json)
