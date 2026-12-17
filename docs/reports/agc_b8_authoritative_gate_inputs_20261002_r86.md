# B8 权威门禁输入捕获 r86

捕获时间（UTC）：`2026-10-01T17:02:21.806701+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261002_r68.json`  
B7 检查点：`5/24`，SHA-256 `63460852b0df06129c855fdaa0b7d39d1b448bbb4d3d94812a98e0e42f347c39`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 仍在执行。此捕获记录的是检查点时刻的中间状态；不是预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：710；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：12 passed: tests/test_b8_authoritative_state_gate.py and tests/test_b8_capture_builder.py with B0-B8 completion-evidence tests；捕获器回归测试：12 passed: B8 capture builder and evidence tests；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：983 passed in 734.92s on current workspace (2026-10-02)。

机器快照：[agc_b8_authoritative_gate_inputs_20261002_r86.json](../results/agc_b8_authoritative_gate_inputs_20261002_r86.json)。
