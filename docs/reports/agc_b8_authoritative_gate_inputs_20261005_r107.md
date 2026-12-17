# B8 权威门禁输入捕获 r107

捕获时间（UTC）：`2026-10-05T13:52:12.809578+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r241.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：814；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：B8 full suite not rerun; focused registration and thermal checks passed；捕获器回归测试：118 passed in 5.13s combined: complete tests/test_b8_capture_builder.py and tests/test_v2_multinode_thermal_flux.py；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Full pytest last passed before B8 evidence-registration changes: 1189 passed in 1024.61s; after changes, B8 builder plus multi-node thermal tests 118 passed in 5.13s; full suite not rerun.。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r107.json](../results/agc_b8_authoritative_gate_inputs_20261005_r107.json)。
