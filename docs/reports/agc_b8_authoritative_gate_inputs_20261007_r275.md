# B8 权威门禁输入捕获 r275

捕获时间（UTC）：`2026-10-07T10:32:40.646699+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261007_r380.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：897；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：B8 full test suite last ran at B0 r379; current related gate tests are included in 106 focused passing tests, no AGC control validation；捕获器回归测试：106 focused pipe-zero and B8 capture-builder tests passed; full suite not rerun after current changes；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Full pytest r379: 1378 passed, 0 failed before current B7 diagnostic changes; current focused suite: 106 passed; not a predictive or field-validation result。

机器快照：[agc_b8_authoritative_gate_inputs_20261007_r275.json](../results/agc_b8_authoritative_gate_inputs_20261007_r275.json)。
