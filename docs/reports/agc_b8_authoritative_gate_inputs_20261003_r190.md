# B8 权威门禁输入捕获 r190

捕获时间（UTC）：`2026-10-03T09:24:08.642207+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261003_r147.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：750；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：55 passed in 2.37s: targeted B1 fine-step/convergence/refinement and B8 builder/authoritative gate suite; followed by full 1078-test suite；捕获器回归测试：55 passed in 2.37s: targeted B1 fine-step/convergence/refinement and B8 builder/authoritative gate suite; followed by full 1078-test suite；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：1078 passed in 949.21s (0:15:49), full workspace pytest suite, 2026-10-03。

机器快照：[agc_b8_authoritative_gate_inputs_20261003_r190.json](../results/agc_b8_authoritative_gate_inputs_20261003_r190.json)。
