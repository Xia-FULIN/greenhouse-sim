# B8 权威门禁输入捕获 r86

捕获时间（UTC）：`2026-10-05T08:23:32.725846+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r222.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：799；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Affected B6/B8/V1/fogging audit and capture test set: 122 passed after current-source evidence refresh; full suite not rerun after refresh；捕获器回归测试：B8 capture builder binding and current pointer/source hashes passed within the 122-test set；管路参数溯源测试：4 passed；B6 迟到观测会话测试：122 relevant tests passed, including latest correction audit serialization/restore, UKF audit metadata, future-availability gate, delayed session, and checkpoint tests; AGC validation remains open。
- 全仓测试重跑：False；结果：Full suite before diagnostic-only source refresh: 1162 passed, 2 failed solely on stale fogging hash; focused failures resolved and 122 affected tests pass; full suite not rerun.。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r86.json](../results/agc_b8_authoritative_gate_inputs_20261005_r86.json)。
