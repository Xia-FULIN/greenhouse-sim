# B8 权威门禁输入捕获 r100

捕获时间（UTC）：`2026-10-01T18:17:23.973081+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261002_r75.json`  
B7 检查点：`11/24`，SHA-256 `1c9b711eb7d2956dbe6ebc36bd6d4a5e3857658e843c6966e8284df3746be694`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 仍在执行。此捕获记录的是检查点时刻的中间状态；不是预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：713；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Action audit CLI and B8 capture-builder focused tests: 17 passed in 0.37s; full pointer suite pending r100；捕获器回归测试：Capture-builder tests included in combined 17-test result；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：984 passed in 734.97s in an earlier run; full suite not rerun。

机器快照：[agc_b8_authoritative_gate_inputs_20261002_r100.json](../results/agc_b8_authoritative_gate_inputs_20261002_r100.json)。
