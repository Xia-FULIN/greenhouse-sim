# B0–B8 完成证据清单审计 r182

本次审计读取 B8 权威捕获 `agc_b8_authoritative_gate_inputs_20261007_r278.json`，检查 B0–B8 共 9 个批次登记的证据文件是否存在且可解析。

- 缺失批次：0；缺失证据文件：0；不可解析 JSON：0。
- 9 个批次仍有开放事项，故 B0–B8 整体完成状态仍为 `not_complete_open_items_remain`，不能据此认定科学或预测验收通过。
- B0 的 4TU 官方记录 API 当前可解析到公开记录、DOI v1、记录级 CC BY 4.0 和 3 个文件清单项。此前维护状态是历史时点捕获，不再作为当前记录不可访问的结论。
- Timeseries ZIP、Canopy Camera ZIP 均未下载或检查压缩包成员；文件级许可、第三方材料和再分发范围仍未核实。4TU 记录级许可不单独证明每个归档成员均可再分发。
- 本轮 B0/B8 相关定向回归：19 项通过、0 项失败。此前全仓 pytest 为 1,381 项通过、0 项失败，但该结果早于本轮 B0 审计代码变更；全仓测试未在本轮重跑。物理模型方程未修改。
- B0 快照 r382 登记 897 个源码/实验/测试/工具文件；24 个数据文件与已登记 manifest 哈希匹配。
- 正式预测验收：`not_passed`；模型状态：`experimental`；晋级状态：`hold`；B0–B8 完成证明：`false`。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r182.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r182.json)
