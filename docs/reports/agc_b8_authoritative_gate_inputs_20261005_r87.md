# B8 权威门禁输入捕获 r87

捕获时间（UTC）：`2026-10-05T08:24:50.420799+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r223.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：799；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：122 affected tests passed before latest tamper-case test; the tampered future-availability correction snapshot rejection test passed separately；捕获器回归测试：Capture builder refreshed to the current B0 source inventory and B1 evidence r19；管路参数溯源测试：4 passed；B6 迟到观测会话测试：Persisted/restored latest correction metadata, future-data tamper rejection, UKF coverage, and delayed-session tests are in current evidence; AGC validation open。
- 全仓测试重跑：False；结果：Full suite before source evidence refresh: 1162 passed, 2 stale fogging hash failures; full suite not rerun after exact drift registration.。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r87.json](../results/agc_b8_authoritative_gate_inputs_20261005_r87.json)。
