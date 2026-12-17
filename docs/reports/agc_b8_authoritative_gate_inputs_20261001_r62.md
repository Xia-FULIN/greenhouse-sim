# B8 权威门禁输入捕获 r62

捕获时间（UTC）：`2026-10-01T09:58:07.163278+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261001_r46.json`  
B7 检查点：`24/24`，SHA-256 `09dc7d043f1c5c4f84fbd7d869b28b672f9c659930d14936d51e85febaf43036`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：707；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：B8 tests were included in the prior full suite; 955 passed and the sole failure was a stale prior capture hash. The exact pointer test passed after r60; current r62 pointer test is being checked.；捕获器回归测试：8 passed in the prior focused builder regression; builder source unchanged since that run.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：Included in prior full suite; no isolated rerun in this capture.。
- 全仓测试重跑：True；结果：Latest full suite: 955 passed, 1 failed because the then-current B8 pointer retained a stale builder hash. Exact pointer/hash test passed after r60. Full suite not rerun after r62.。

机器快照：[agc_b8_authoritative_gate_inputs_20261001_r62.json](../results/agc_b8_authoritative_gate_inputs_20261001_r62.json)。
