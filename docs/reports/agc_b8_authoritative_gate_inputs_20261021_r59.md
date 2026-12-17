# B8 权威门禁输入捕获 r59

捕获时间（UTC）：`2026-10-21T01:38:55.103225+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261008_r390.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：906；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：P1/V1/V2 and B8 focused regression: 241 passed, 20 xfailed; zero-flow audit registration: 21 passed；捕获器回归测试：historical stale hashes fail closed; current zero-flow audit registered；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not run。
- 全仓测试重跑：False；结果：not run。
- 独立证据注册：77 项接纳、40 项拒收并保留为待核查。

机器快照：[agc_b8_authoritative_gate_inputs_20261021_r59.json](../results/agc_b8_authoritative_gate_inputs_20261021_r59.json)。
