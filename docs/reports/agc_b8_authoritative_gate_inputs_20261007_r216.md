# B8 权威门禁输入捕获 r216

捕获时间（UTC）：`2026-10-06T21:30:59.521768+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261007_r341.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：857；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：4 targeted authoritative-gate tests passed; included in 105-test focused bundle；捕获器回归测试：94 builder tests passed; included in 105-test focused bundle；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：Full pytest: 1299 passed in 724.39s; exit code 0. Engineering regression only; formal prediction acceptance remains not passed, candidate model experimental, promotion hold.。

机器快照：[agc_b8_authoritative_gate_inputs_20261007_r216.json](../results/agc_b8_authoritative_gate_inputs_20261007_r216.json)。
