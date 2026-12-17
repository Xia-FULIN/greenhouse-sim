# B8 权威门禁输入捕获 r106

捕获时间（UTC）：`2026-10-05T13:50:37.710938+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r241.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：814；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：not separately rerun; candidate covered by focused tests；捕获器回归测试：61 passed in 4.36s (complete tests/test_b8_capture_builder.py suite)；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Full pytest last passed before B8 evidence-registration-only change: 1189 passed in 1024.61s; after change, B8 capture builder 61 passed and multi-node thermal candidate tests 57 passed; full suite not rerun.。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r106.json](../results/agc_b8_authoritative_gate_inputs_20261005_r106.json)。
