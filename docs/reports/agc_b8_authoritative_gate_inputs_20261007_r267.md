# B8 权威门禁输入捕获 r267

捕获时间（UTC）：`2026-10-07T08:58:05.463397+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261007_r372.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：888；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：113 focused tests passed before pointer refresh; exact pointer source-hash guard to be rerun against this capture；捕获器回归测试：capture-builder tests included in the 113 passing focused tests；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not rerun this turn。
- 全仓测试重跑：False；结果：Focused B7 equation sensitivity/prior and B0/B8 gate suite: 113 passed; exact B8 pointer source-hash assertion deferred until refreshed capture. Full pytest not rerun.。

机器快照：[agc_b8_authoritative_gate_inputs_20261007_r267.json](../results/agc_b8_authoritative_gate_inputs_20261007_r267.json)。
