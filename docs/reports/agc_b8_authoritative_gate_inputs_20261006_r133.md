# B8 权威门禁输入捕获 r133

捕获时间（UTC）：`2026-10-05T20:26:48.624329+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r261.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：834；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：B8 capture builder and B2 CO2/multinode focused regression suites: 159 passed; includes source-bound r2 registrations, five-step meter-dose integration, and sequential screen boundary accounting.；捕获器回归测试：tests/test_b8_capture_builder.py passed as part of 159 focused tests; both new current-source glass-condensation registrations were exercised.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Full suite not rerun after latest source changes. Focused current-source regression: 159 passed. Six-team r2 retrospective 1 s candidate sensitivity replays completed 12/12 intervals per team. No predictive validation or promotion.。

机器快照：[agc_b8_authoritative_gate_inputs_20261006_r133.json](../results/agc_b8_authoritative_gate_inputs_20261006_r133.json)。
