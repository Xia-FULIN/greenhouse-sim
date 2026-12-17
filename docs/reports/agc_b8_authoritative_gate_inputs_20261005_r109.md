# B8 权威门禁输入捕获 r109

捕获时间（UTC）：`2026-10-05T14:33:30.032945+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r241.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：814；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：125 passed in 6.47s across authoritative state gate, capture builder, and multi-node thermal tests; includes pointer/hash integrity；捕获器回归测试：tests/test_b8_capture_builder.py included in 125 passing tests；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：Full pytest: 1192 passed, 1 failed in 862.03s before refreshing B8 capture; sole stale-pointer hash failure was resolved by capture refresh. After refresh, the B8 state gate, capture builder, and multi-node thermal tests passed 125/125 in 6.47s; full suite not rerun after refresh.。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r109.json](../results/agc_b8_authoritative_gate_inputs_20261005_r109.json)。
