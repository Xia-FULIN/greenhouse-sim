# B8 权威门禁输入捕获 r52

捕获时间（UTC）：`2026-10-05T01:47:07.085367+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r191.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：788；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：tests/test_b8_authoritative_state_gate.py: full-suite current-pointer hash check failed only because pointer predates current source; focused rerun pending after capture；捕获器回归测试：tests/test_b8_capture_builder.py: passed in full-suite run; focused combined rerun pending；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：python -m pytest -q: 1135 passed, 1 failed in 991.91s; sole failure was expected stale B8 current-pointer source hash, to be retested after this capture; no prediction validation claim。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r52.json](../results/agc_b8_authoritative_gate_inputs_20261005_r52.json)。
