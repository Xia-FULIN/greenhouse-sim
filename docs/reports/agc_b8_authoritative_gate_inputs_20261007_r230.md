# B8 权威门禁输入捕获 r230

捕获时间（UTC）：`2026-10-07T00:22:59.802738+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261007_r353.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：861；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：tests/test_b8_authoritative_state_gate.py and tests/test_b0_b8_completion_evidence.py: 7 passed on prior r229 pointer; full suite then passed on same source tree；捕获器回归测试：tests/test_b8_capture_builder.py: 98 passed on same source tree；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：1319 passed, 1 third-party fontTools deprecation warning, 876.21s; full suite completed before immutable r230 capture generation。

机器快照：[agc_b8_authoritative_gate_inputs_20261007_r230.json](../results/agc_b8_authoritative_gate_inputs_20261007_r230.json)。
