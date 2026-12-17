# AGC 玻璃温室 B0–B8 执行状态增补 r44

日期：2026-10-02。承接 r43；将 B3 r5 隐藏表面温度敏感性实验正式登记到 B8 的 B3 证据批次，并刷新门禁捕获。

- B3 r5 JSON、报告、审计入口和测试现已加入 B3 evidence inventory，并由 B8 r140 `source_sha256_at_capture` 逐项绑定。新增 finding 明确标记为 `candidate_hidden_state_sensitivity_exercised_not_AGC_validated`。
- B0 r91：720 个源码文件，数据 manifest 24/24 匹配。B8 r140：B7 checkpoint 24/24，SHA-256 与既有 source-coverage audit 匹配；`ready=false`。
- 本轮验证：B3/B7 pilot 定向回归 15 passed in 74.56s；加入 B3 注册合同后，B8 捕获器与 B3 报告测试 23 passed, 1 deselected in 0.41s。全仓测试未运行。
- 完成审计 r38：9/9 批次仍开放，登记证据缺失 0、非法 JSON 0；预测验收未通过，`completion_proven=false`。
- 结论不变：模型 `experimental`、晋级 `hold`。该敏感性实验不能识别真实表面温度或凝结，也不等于完整 B3 多节点网络/田间验证。

关键证据：[B3 r5 报告](agc_b3_surface_film_hidden_temperature_sensitivity_20261002_r5.md)、[B0 r91](agc_b0_current_snapshot_20261002_r91.md)、[B8 r140](agc_b8_authoritative_gate_inputs_20261002_r140.md)、[完成审计 r38](agc_b0_b8_completion_evidence_audit_20261002_r38.md)。

B0–B8 总目标继续开放；本轮只完成 B3 一条候选敏感性实验链的可复现运行及证据归档，不构成总体建模计划完成。
