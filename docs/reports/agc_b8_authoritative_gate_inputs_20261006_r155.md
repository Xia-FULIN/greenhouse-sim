# B8 权威门禁输入捕获 r155

捕获时间（UTC）：`2026-10-06T09:58:16.127732+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r293.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：839；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：targeted gate tests passed; authoritative predictive-control gate correctly remains not ready；捕获器回归测试：260 targeted tests passed for r154 capture; completion-audit artifact refreshed and tested afterward；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not rerun this capture。
- 全仓测试重跑：True；结果：Full pytest 1249 passed, 1 failed only because current-capture audit for r154 was not yet generated; generated audit r69 against r154 and reran failing file (3 passed). Full suite not rerun after audit artifact generation.。

机器快照：[agc_b8_authoritative_gate_inputs_20261006_r155.json](../results/agc_b8_authoritative_gate_inputs_20261006_r155.json)。
