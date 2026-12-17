# AGC B0–B8 完成证据清单审计 r146

基于 B8 不可变捕获 r242。该审计核实已登记证据的存在性与 JSON 可解析性，并保留各批次开放事项；它不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失登记证据 0；非法 JSON 0；9/9 批次仍有开放项。
- `formal_prediction_acceptance=not_passed`，`completion_proven=false`；模型仍为 `experimental`，晋级状态为 `hold`。
- B0 开放项现为 6 项。新增的 4TU API 检查在三次短间隔请求中均收到 HTTP 200、JSON 空数组（每次 25 字节），而 WUR 记录列出 `Timeseries.zip` 和 `Canopy_camera.zip`。这是 DOI/版本到文件端点的未解矛盾；不能解释为“没有发布文件”，也没有审查 ZIP 内容或许可例外。
- B1 登记证据 799 项、开放项 14 项；B2 开放 7 项；B3 开放 3 项。新审计没有更改物理模型或预测验收状态。
- 本轮 11 项许可/API 定向测试通过。最近一次全仓测试 1338 项通过发生在此前，本轮没有重跑全仓测试。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r146.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r146.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r242.md](agc_b8_authoritative_gate_inputs_20261007_r242.md)。
4TU 访问审计：[agc_b0_4tu_release_access_20261007_r3.md](agc_b0_4tu_release_access_20261007_r3.md)。
本地归档范围审计：[agc_b0_source_dataset_archive_scope_20261007_r1.md](agc_b0_source_dataset_archive_scope_20261007_r1.md)。
