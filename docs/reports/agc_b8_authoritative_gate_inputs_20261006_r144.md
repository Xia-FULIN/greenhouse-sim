# B8 权威门禁输入捕获 r144

捕获时间（UTC）：`2026-10-06T06:29:48.355477+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r278.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：836；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：B8 capture builder and state-gate tests passed in the focused run; full focused result 81 passed before the expected pre-capture stale-pointer hash check.；捕获器回归测试：B8 capture builder registration tests passed in the focused run; new valid-prefix finding is now registered without closing B1 failure.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Prior full suite: 1236 passed, 0 failed before current diagnostic additions; full suite not rerun. Current focused run had 81 passing tests and one expected stale-pointer integrity failure before recapture.。

机器快照：[agc_b8_authoritative_gate_inputs_20261006_r144.json](../results/agc_b8_authoritative_gate_inputs_20261006_r144.json)。
