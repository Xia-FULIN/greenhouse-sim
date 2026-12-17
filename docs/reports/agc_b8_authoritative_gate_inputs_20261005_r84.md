# B8 权威门禁输入捕获 r84

捕获时间（UTC）：`2026-10-05T08:03:01.171009+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r220.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：799；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：57 focused EKF, UKF, closed-loop, delayed-session, and B8 tests passed before capture; 4 targeted ledger/V1/B8-builder tests passed after current-source audit refresh；捕获器回归测试：The current-source fine-step and V1 evidence binding builder test passed；管路参数溯源测试：4 passed；B6 迟到观测会话测试：Latest correction audit is persisted/restored for EKF and present for UKF; delayed closed-loop and no-future-leakage test passed; AGC validation remains open。
- 全仓测试重跑：False；结果：Last full suite: 1163 passed before current correction-ledger edits; full suite not rerun。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r84.json](../results/agc_b8_authoritative_gate_inputs_20261005_r84.json)。
