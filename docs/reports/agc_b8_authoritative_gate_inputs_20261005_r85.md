# B8 权威门禁输入捕获 r85

捕获时间（UTC）：`2026-10-05T08:22:38.866277+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r221.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：799；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Full suite before diagnostic-only source drift registration: 1162 passed, 2 failed on stale fogging source hash; 6 focused reconciliation/V1/B8 binding tests passed after refresh；捕获器回归测试：Current-source fine-step/V1 binding passed; fogging B1 registration now uses refreshed reconciliation r19；管路参数溯源测试：4 passed；B6 迟到观测会话测试：Latest correction audit is persisted/restored through snapshots for EKF; UKF latest correction metadata is covered; delayed closed-loop and no-future-leakage tests pass. AGC validation remains open.。
- 全仓测试重跑：False；结果：Latest full suite before audit refresh: 1162 passed, 2 failed on stale fogging source hash. Focused failing-area tests pass after source drift registration; full suite not rerun.。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r85.json](../results/agc_b8_authoritative_gate_inputs_20261005_r85.json)。
