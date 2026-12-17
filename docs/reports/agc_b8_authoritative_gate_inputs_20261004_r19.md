# B8 权威门禁输入捕获 r19

捕获时间（UTC）：`2026-10-04T14:31:08.097103+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261004_r161.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：765；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：46 passed in 4.25s on r18 pointer: B8 capture/gate, B0 initial-state manifest, and sky-boundary time-alignment tests; r19 pointer verification follows；捕获器回归测试：46 passed in 4.25s on r18 pointer: B8 capture builder, B0 initial-state manifest, and sky-boundary alignment；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：1089 passed, 0 failed in 930.79s before this turn's edits; post-edit focused suite 46 passed in 4.25s。

机器快照：[agc_b8_authoritative_gate_inputs_20261004_r19.json](../results/agc_b8_authoritative_gate_inputs_20261004_r19.json)。
