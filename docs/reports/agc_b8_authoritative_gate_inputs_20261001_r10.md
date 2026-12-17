# B8 当前权威门禁输入快照（2026-10-01 r10）

稳定运行门禁指针 `docs/results/agc_b8_authoritative_gate_inputs_current.json` 已更新为本次快照；r9 历史快照保留不覆盖。

- B5：`not_passed`
- B6：`research_candidate`
- B7：`in_progress_not_passed`，检查点 9/24，覆盖 Agrifusion、Ideas、Mugrow（3/6 团队）
- 全局：`model_status=experimental`、`promotion_status=hold`
- B8：仍拒绝放行（fail-closed）

9 个起点来自检查点，针对首状态保持基线的中期端点误差摘要见[进度报告 r8](agc_v2_b7_multi_origin_progress_20261001_r8.md)。摘要只用于观察运行，不是 B7 验证或晋级证据。该 B7 进程 PID 4380 在捕获时仍存在且 CPU 时间增加；检查点自 03:00:54 UTC 后尚未更新，因此本快照记录 `in_progress`，不推断停滞或完成。

快照：[agc_b8_authoritative_gate_inputs_20261001_r10.json](../results/agc_b8_authoritative_gate_inputs_20261001_r10.json)；工作区快照：[agc_b0_current_snapshot_20261001_r9.json](../results/agc_b0_current_snapshot_20261001_r9.json)。
