# B8 权威门禁输入捕获 r145

捕获时间（UTC）：`2026-10-06T06:30:52.943986+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r279.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：836；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Focused B8 capture/state and B0-B1 prefix evidence tests: 82 passed after r144 generation.；捕获器回归测试：B8 capture builder tests passed; Reference valid-prefix diagnostic registered while full-run failure remains open.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Previously recorded full suite: 1236 passed, 0 failed before current diagnostic additions. Focused current tests: 82 passed; full suite not rerun.。

机器快照：[agc_b8_authoritative_gate_inputs_20261006_r145.json](../results/agc_b8_authoritative_gate_inputs_20261006_r145.json)。
