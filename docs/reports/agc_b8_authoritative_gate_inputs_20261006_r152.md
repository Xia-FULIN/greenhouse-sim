# B8 权威门禁输入捕获 r152

捕获时间（UTC）：`2026-10-06T08:22:39.103746+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r289.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：839；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：169 passed in focused B0-B8/runtime/reconciliation suite (before final wording-only capture update)；捕获器回归测试：74 passed in focused capture-builder suite (included in 169)；管路参数溯源测试：4 passed；B6 迟到观测会话测试：included in focused suite; passed。
- 全仓测试重跑：False；结果：not rerun; prior full suite 1237 passed, 8 stale-evidence failures。

机器快照：[agc_b8_authoritative_gate_inputs_20261006_r152.json](../results/agc_b8_authoritative_gate_inputs_20261006_r152.json)。
