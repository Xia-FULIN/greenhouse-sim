# B8 当前权威门禁输入快照（2026-10-01 r7）

运行时门禁使用稳定路径 `docs/results/agc_b8_authoritative_gate_inputs_current.json`；本带日期快照保留捕获时证据，历史版及完整 B0–B8 状态文件均未覆盖。

- B5：`not_passed`
- B6：`research_candidate`
- B7：`in_progress_not_passed`，检查点 6/24，覆盖 Agrifusion 与 Ideas
- 全局：`model_status=experimental`、`promotion_status=hold`
- B8：拒绝放行（fail-closed）

本轮修正中期摘要，使其按已完成团队分别输出误差汇总；当前仍仅有两个团队有可报告窗口。该覆盖范围不是六队验证、未触碰测试集验证或模型晋级证据。源哈希、运行指纹和 B0 快照列于机器结果。

快照：[agc_b8_authoritative_gate_inputs_20261001_r7.json](../results/agc_b8_authoritative_gate_inputs_20261001_r7.json)；工作区基线：[agc_b0_current_snapshot_20261001_r7.json](../results/agc_b0_current_snapshot_20261001_r7.json)；中期结果：[agc_v2_b7_multi_origin_progress_20261001_r5.md](agc_v2_b7_multi_origin_progress_20261001_r5.md)。
