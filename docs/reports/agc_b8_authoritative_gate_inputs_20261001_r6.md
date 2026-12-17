# B8 当前权威门禁输入快照（2026-10-01 r6）

运行时门禁使用稳定路径 `docs/results/agc_b8_authoritative_gate_inputs_current.json`；本带日期快照保留捕获时证据，历史版及完整 B0–B8 状态文件均未覆盖。

## 捕获时决策

- B5：`not_passed`
- B6：`research_candidate`
- B7：`in_progress_not_passed`，检查点 6/24
- 全局：`model_status=experimental`、`promotion_status=hold`
- B8：拒绝放行（fail-closed）

本轮 B7 只新增一个 Ideas 的 24 小时窗口。两团队、六个 episode 的端点误差仍是中期描述性筛查，不构成六队验证、未触碰测试集验证或晋级证据。哈希、运行指纹和 B0 快照均记录在机器 JSON 中。

快照：[agc_b8_authoritative_gate_inputs_20261001_r6.json](../results/agc_b8_authoritative_gate_inputs_20261001_r6.json)；当前指针：[agc_b8_authoritative_gate_inputs_current.json](../results/agc_b8_authoritative_gate_inputs_current.json)；工作区基线：[agc_b0_current_snapshot_20261001_r6.json](../results/agc_b0_current_snapshot_20261001_r6.json)；中期指标：[agc_v2_b7_multi_origin_progress_20261001_r4.md](agc_v2_b7_multi_origin_progress_20261001_r4.md)。
