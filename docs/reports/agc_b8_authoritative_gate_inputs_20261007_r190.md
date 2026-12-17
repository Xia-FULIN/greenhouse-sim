# B8 权威门禁输入捕获 r190

捕获时间（UTC）：`2026-10-06T16:28:28.818088+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r314.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：846；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：not rerun in this turn；捕获器回归测试：110 passed: B8 capture-builder, V1 replay-audit, and B6 delayed-session tests；管路参数溯源测试：4 passed；B6 迟到观测会话测试：B6 tests included in the 110-pass focused set; current-source pointer verification follows capture。
- 全仓测试重跑：False；结果：Full suite: 1273 passed, 3 failed before the follow-up evidence/test fixes; focused tests for the 3 failure classes then passed (8 passed), but the full suite has not yet been rerun.。

机器快照：[agc_b8_authoritative_gate_inputs_20261007_r190.json](../results/agc_b8_authoritative_gate_inputs_20261007_r190.json)。
