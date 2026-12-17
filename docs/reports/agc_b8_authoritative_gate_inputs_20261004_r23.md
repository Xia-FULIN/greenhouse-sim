# B8 权威门禁输入捕获 r23

捕获时间（UTC）：`2026-10-04T14:40:51.366330+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261004_r163.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：767；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Closed-loop and B8 evidence regression: 95 passed in 5.63s on 2026-10-04 across tests/test_b8_capture_builder.py, tests/test_b8_authoritative_state_gate.py, B0/B1 registry tests, tests/test_v2_closed_loop_runtime.py, tests/test_v2_shared_ventilation_flux.py, and tests/test_v2_roof_window_actuator.py; targeted, not full suite.；捕获器回归测试：not_run_at_capture；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：not_run_at_capture。

机器快照：[agc_b8_authoritative_gate_inputs_20261004_r23.json](../results/agc_b8_authoritative_gate_inputs_20261004_r23.json)。
