# B8 当前权威门禁输入快照（2026-10-01 r5）

运行时门禁使用稳定路径 `docs/results/agc_b8_authoritative_gate_inputs_current.json`；本带日期快照保留捕获时证据，历史版及完整 B0–B8 状态文件均未覆盖。

## 捕获时决策

- B5：`not_passed`
- B6：`research_candidate`
- B7：`in_progress_not_passed`，检查点 5/24
- 全局：`model_status=experimental`、`promotion_status=hold`
- B8：拒绝放行（fail-closed）

本轮针对 B1 内核及 B2–B3 候选物理通路的目标测试通过，但这属于工程与组件集成证据，不构成预测验证或模型晋级依据。检查点 SHA-256、运行指纹及 B0 当前工作区快照哈希均记录在机器 JSON 中；5/24 只代表捕获时状态。

快照：[agc_b8_authoritative_gate_inputs_20261001_r5.json](../results/agc_b8_authoritative_gate_inputs_20261001_r5.json)；当前指针：[agc_b8_authoritative_gate_inputs_current.json](../results/agc_b8_authoritative_gate_inputs_current.json)；工作区基线：[agc_b0_current_snapshot_20261001_r5.json](../results/agc_b0_current_snapshot_20261001_r5.json)。
