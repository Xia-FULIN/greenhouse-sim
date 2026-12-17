# B8 权威门禁输入捕获 r148

捕获时间（UTC）：`2026-10-06T06:36:46.839641+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r282.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：836；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Focused B8/state and evidence tests passed in prior r147 verification; post-r148 integrity test rerun pending.；捕获器回归测试：Capture builder tests passed in prior r147 verification; post-r148 integrity test rerun pending.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：22 passed across tests/test_b6_delayed_estimation_session.py, tests/test_b6_delayed_observation_repropagation_candidate.py, tests/test_delayed_observation_repropagation.py, and tests/test_b6_observation_quality_boundary.py on 2026-10-06. Synthetic/code-contract evidence only; not AGC timing or prediction validation.。
- 全仓测试重跑：False；结果：Historical full-suite result: 1236 passed, 0 failed before current diagnostic additions. Not rerun for r148; do not interpret as current full-suite verification.。

机器快照：[agc_b8_authoritative_gate_inputs_20261006_r148.json](../results/agc_b8_authoritative_gate_inputs_20261006_r148.json)。
