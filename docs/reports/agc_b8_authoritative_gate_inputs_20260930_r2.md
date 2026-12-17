# B8 当前权威门禁输入快照（2026-09-30 r2）

本快照替代 r1 成为 B8 运行时门禁的默认输入；r1 保留为历史捕获记录。门禁范围是读取当前证据并 fail-closed，不是预测控制晋级审计。

## 捕获时状态

- B5 参数验证：`not_passed`
- B6 状态估计：`research_candidate`
- B7 预测验证：`in_progress_not_passed`；多起点筛查完成 24 个 episode 中的 3 个
- `model_status=experimental`
- `promotion_status=hold`
- B8 放行：`false`

B7 的部分检查点仅证明计算正在推进，不是 B7 通过证据。多起点批次结束后仍须经过留出、分层指标和联合门槛审查。

## 溯源

- 机器可读快照：[agc_b8_authoritative_gate_inputs_20260930_r2.json](../results/agc_b8_authoritative_gate_inputs_20260930_r2.json)
- 当前 B0 基线：[agc_b0_current_snapshot_20260930_r3.json](../results/agc_b0_current_snapshot_20260930_r3.json)
- B7 检查点：`docs/results/agc_v2_b7_multi_origin_free_run_20260930_r1.json.checkpoint.json`
- 捕获输入的 SHA-256 记录在 JSON 的 `source_sha256_at_capture` 字段中。

旧的 2026-09-19 B0–B8 状态文件没有被修改。门禁只证明当前证据不足以放行 B8，不声称控制收益、预测性能或生产安全已验证。
