# B8 权威门禁输入捕获 r156

捕获时间（UTC）：`2026-10-06T10:21:17.623357+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r294.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：839；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：not rerun after current evidence refresh；捕获器回归测试：77 passed, 3 failed due expected stale fogging evidence and pointer registration；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not rerun after current evidence refresh。
- 全仓测试重跑：True；结果：1245 passed, 6 failed in 900.94s before evidence refresh; V1 current replay r14 bitwise exact; focused V2 climate-computer, closed-loop and V1 tests 52 passed; fogging/B8 source evidence still needs refresh.。

机器快照：[agc_b8_authoritative_gate_inputs_20261006_r156.json](../results/agc_b8_authoritative_gate_inputs_20261006_r156.json)。
