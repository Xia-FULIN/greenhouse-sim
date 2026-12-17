# B8 权威门禁输入捕获 r110

捕获时间（UTC）：`2026-10-01T18:54:19.819790+00:00`  
工作区快照：`docs/results/agc_b0_dataset_integrity_20261002_r3.json`  
B7 检查点：`24/24`，SHA-256 `09dc7d043f1c5c4f84fbd7d869b28b672f9c659930d14936d51e85febaf43036`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：710；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：48 passed: focused shadow replay, climate-computer, authoritative B8 gate, capture builder, and six-team snapshot-resume audit regression；捕获器回归测试：included in 48-test combined run；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：not_run_at_capture。

机器快照：[agc_b8_authoritative_gate_inputs_20261002_r110.json](../results/agc_b8_authoritative_gate_inputs_20261002_r110.json)。
