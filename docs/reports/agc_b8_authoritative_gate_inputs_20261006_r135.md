# B8 权威门禁输入捕获 r135

捕获时间（UTC）：`2026-10-05T20:31:08.621384+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r263.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：834；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Current B8 capture-builder and authoritative pointer/source-hash tests: 76 passed. Current-source B1 daytime and cold-humid r2 candidate replay evidence plus B2 CO2 multi-substep contract are registered.；捕获器回归测试：B8 capture-builder and authoritative gate suites passed: 76 tests; r2 source fingerprints verified.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Full suite not rerun after latest edits. B8 capture-builder and current-pointer/hash suite: 76 passed. B0 manifest 24/24. B1 candidate sensitivity replays are retrospective and not prediction validation; gate stays closed.。

机器快照：[agc_b8_authoritative_gate_inputs_20261006_r135.json](../results/agc_b8_authoritative_gate_inputs_20261006_r135.json)。
