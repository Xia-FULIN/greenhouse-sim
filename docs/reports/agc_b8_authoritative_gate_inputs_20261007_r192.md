# B8 权威门禁输入捕获 r192

捕获时间（UTC）：`2026-10-06T17:32:00.459607+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261007_r315.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：850；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：post-capture gate integrity pending; prior targeted gate tests exposed only the expected stale-pointer hash；捕获器回归测试：tests/test_b8_capture_builder.py plus new trajectory diagnostic: 92 passed in 8.39s；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：python -m pytest -q: 1278 passed, 1 third-party fontTools deprecation warning, 864.32 s. This full suite included the new trajectory diagnostic; B8 registration code was added afterward and its targeted builder tests then passed (92 passed).。

机器快照：[agc_b8_authoritative_gate_inputs_20261007_r192.json](../results/agc_b8_authoritative_gate_inputs_20261007_r192.json)。
