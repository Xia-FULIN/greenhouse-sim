# B8 当前权威门禁输入快照（2026-10-01 r1）

此快照作为 B8 运行时门禁的默认输入，更新了跨日后最新 B0 工作区快照及 B7 检查点进度。2026-09-19 的完整 B0–B8 状态文件保留不变，作为历史证据源。

## 捕获时状态

- B5 参数验证：`not_passed`
- B6 状态估计：`research_candidate`
- B7 预测验证：`in_progress_not_passed`；多起点批次 24 个 episode 中完成 4 个
- `model_status=experimental`
- `promotion_status=hold`
- B8 放行：`false`

检查点及所引用源文件的捕获时 SHA-256 已记录于机器可读 JSON。检查点会继续变化；本文件所记 4/24 是不可改写的捕获时状态，不代表当前实时进度。B7 批次完成后仍需单独审查全部门槛，不能自动晋级。

机器输入：[agc_b8_authoritative_gate_inputs_20261001_r1.json](../results/agc_b8_authoritative_gate_inputs_20261001_r1.json)  
工作区快照：[agc_b0_current_snapshot_20261001_r1.json](../results/agc_b0_current_snapshot_20261001_r1.json)

该门禁仅说明目前证据不足以放行 B8；不证明预测控制有效、安全或具备收益。
