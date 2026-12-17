# B8 权威门禁输入捕获 r158

捕获时间（UTC）：`2026-10-06T10:39:39.726858+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r296.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：839；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：137 passed in targeted completion, capture builder, gate, V1, climate computer and closed-loop suite；捕获器回归测试：Included in 137 passing targeted suite；管路参数溯源测试：4 passed；B6 迟到观测会话测试：Full suite passed; no separate B6 rerun this capture。
- 全仓测试重跑：True；结果：1251 passed, 0 failed in 889.25s. Targeted V2/control, V1, fogging reconciliation, B8 capture/gate/completion tests all passed; model prediction acceptance remains not passed.。

机器快照：[agc_b8_authoritative_gate_inputs_20261006_r158.json](../results/agc_b8_authoritative_gate_inputs_20261006_r158.json)。
