# B8 权威门禁输入捕获 r88

捕获时间（UTC）：`2026-10-05T08:26:05.744539+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r224.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：799；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：122 affected B6/EKF/UKF/closed-loop/B8/V1/fogging audit tests passed after current-source refresh; full suite not rerun；捕获器回归测试：The current capture is r88 and its pointer/source hashes will be verified by the post-capture gate tests；管路参数溯源测试：4 passed；B6 迟到观测会话测试：122 affected tests pass including serializable correction audit, valid restore, invalid future-time snapshot rejection, and EKF/UKF paths; AGC validation remains open。
- 全仓测试重跑：False；结果：Before exact diagnostic-only source drift refresh: 1162 passed, 2 stale fogging-source failures. Relevant failure-area tests and all 122 affected tests pass after refresh; full suite not rerun.。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r88.json](../results/agc_b8_authoritative_gate_inputs_20261005_r88.json)。
