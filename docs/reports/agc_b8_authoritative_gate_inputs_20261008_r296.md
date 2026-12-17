# B8 权威门禁输入捕获 r296

捕获时间（UTC）：`2026-10-08T01:11:06.980457+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261008_r390.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：906；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：not rerun this capture；捕获器回归测试：94 passed, 20 strict expected-failure stale-historical-evidence rejection checks, 0 failed, 0 skipped (114 total)；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not rerun this capture。
- 全仓测试重跑：False；结果：Repository-wide suite not rerun; targeted tests/test_b8_capture_builder.py: 94 passed, 20 xfailed, 0 failed; actual r5 admission supersedes earlier transient missing-artifact rejection while keeping Reference RH failure open.。
- 独立证据注册：58 项接纳、25 项拒收并保留为待核查。

机器快照：[agc_b8_authoritative_gate_inputs_20261008_r296.json](../results/agc_b8_authoritative_gate_inputs_20261008_r296.json)。
