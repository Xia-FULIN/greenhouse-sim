# B8 权威门禁输入捕获 r117

捕获时间（UTC）：`2026-10-01T19:21:14.488893+00:00`  
工作区快照：`docs/results/agc_b0_dataset_integrity_20261002_r8.json`  
B7 检查点：`16/24`，SHA-256 `c155d92f116f1cf44ab39a3aa60180354d5087329f5ef6beb25e36b2677d7593`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 仍在执行。此捕获记录的是检查点时刻的中间状态；不是预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：714；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：55 focused typed schedule, ControlIntent bridge/provenance, shadow replay, B8 gate/builder, and six-team resume tests passed；捕获器回归测试：included in 55-test combined run；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：not_run_at_capture。

机器快照：[agc_b8_authoritative_gate_inputs_20261002_r117.json](../results/agc_b8_authoritative_gate_inputs_20261002_r117.json)。
