# B8 权威门禁输入捕获 r224

捕获时间（UTC）：`2026-10-06T22:44:32.634282+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261007_r349.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：861；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：236 related tests passed against capture r223, including source-hash pointer assertion; current r224 pointer verification pending；捕获器回归测试：Capture-builder tests included in the 236-passed related current-source regression；管路参数溯源测试：4 passed；B6 迟到观测会话测试：related sensor available-time scenario passed; delayed estimation-session suite not included。
- 全仓测试重跑：False；结果：not run; related module regression only。

机器快照：[agc_b8_authoritative_gate_inputs_20261007_r224.json](../results/agc_b8_authoritative_gate_inputs_20261007_r224.json)。
