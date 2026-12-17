# B8 当前权威门禁输入快照（2026-10-01 r9）

运行时门禁使用稳定路径 `docs/results/agc_b8_authoritative_gate_inputs_current.json`；本带日期快照保留捕获时证据，r8 历史版不覆盖。

- B5：`not_passed`
- B6：`research_candidate`
- B7：`in_progress_not_passed`，检查点 7/24，当前覆盖 Agrifusion 与 Ideas
- 全局：`model_status=experimental`、`promotion_status=hold`
- B8：拒绝放行（fail-closed）

最新中期摘要分别统计环境状态与执行器输出，均只覆盖 7 个起点端点、2/6 团队，不构成验证或晋级证据。由于用未来实测天气和历史设定进行回顾性条件运行，天气可用时间未知；自由运行动作由候选控制器生成，不是运营天气预报验证。

快照：[agc_b8_authoritative_gate_inputs_20261001_r9.json](../results/agc_b8_authoritative_gate_inputs_20261001_r9.json)；工作区基线：[agc_b0_current_snapshot_20261001_r9.json](../results/agc_b0_current_snapshot_20261001_r9.json)；阶段报告：[agc_v2_b7_multi_origin_progress_20261001_r7.md](agc_v2_b7_multi_origin_progress_20261001_r7.md)。
