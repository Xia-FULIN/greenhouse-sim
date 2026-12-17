# B8 权威门禁输入捕获 r189

捕获时间（UTC）：`2026-10-06T16:08:33.380806+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r314.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：846；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：not rerun in this turn；捕获器回归测试：92 passed: B8 capture-builder and V1 replay-audit tests；管路参数溯源测试：4 passed；B6 迟到观测会话测试：17 passed: delayed-estimation session tests, including read-time consistency and snapshot restore。
- 全仓测试重跑：False；结果：No full-suite rerun in this turn; prior recorded full suite 1272 passed before the CO2 metadata and B6 read-time guards.。

机器快照：[agc_b8_authoritative_gate_inputs_20261007_r189.json](../results/agc_b8_authoritative_gate_inputs_20261007_r189.json)。
