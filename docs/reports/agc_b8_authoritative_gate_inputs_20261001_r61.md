# B8 权威门禁输入捕获 r61

捕获时间（UTC）：`2026-10-01T08:45:40.389139+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261001_r45.json`  
B7 检查点：`24/24`，SHA-256 `09dc7d043f1c5c4f84fbd7d869b28b672f9c659930d14936d51e85febaf43036`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：707；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Full suite included B8 tests; 955 pass with sole stale-pointer failure, then pointer integrity test passed after r60；捕获器回归测试：8 passed; focused B0/B1/B8 45 passed；管路参数溯源测试：4 passed；B6 迟到观测会话测试：Included in full suite; no isolated rerun。
- 全仓测试重跑：True；结果：Full suite 955 passed, 1 failed because pre-r60 B8 pointer retained stale builder hash; after r60 capture the exact pointer/hash test passed 1/1. Entire suite not rerun after recapture.。

机器快照：[agc_b8_authoritative_gate_inputs_20261001_r61.json](../results/agc_b8_authoritative_gate_inputs_20261001_r61.json)。
