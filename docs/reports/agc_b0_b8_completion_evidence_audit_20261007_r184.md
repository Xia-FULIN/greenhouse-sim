# B0–B8 完成证据清单审计 r184

本次审计读取 B8 权威捕获 `agc_b8_authoritative_gate_inputs_20261007_r280.json`。本轮仅更新 B0 的 4TU 发布文件范围证据登记和门禁快照。

- B8：24/24 个 B7 episode；`ready=false`；模型状态 `experimental`；晋级状态 `hold`。
- 本轮定向测试：4TU 文件范围审计 9 项通过；B8 捕获器测试 101 项通过。上一次全仓测试 1,383 项通过、0 项失败，但早于本轮审计代码改动，未在本次重跑。
- 缺失批次：0；缺失证据文件：0；不可解析 JSON：0。
- 9 个批次仍有开放事项；正式预测验收仍为 `not_passed`；完成证明为 `false`。
- 4TU DOI 记录声明 CC BY 4.0，记录级文件清单可读；本次对 Timeseries ZIP 和发布版 README 的有界请求返回 HTTP 503（存储维护）。大型 Canopy Camera 归档未请求。本地 README 校验和与发布记录不匹配，不能替代发布文件审查。因此归档成员、文件级许可范围及再分发许可仍未核实。
- 本轮没有修改物理方程、模型参数、默认模型或原始数据，也没有新增预测验证结论。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r184.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r184.json)
