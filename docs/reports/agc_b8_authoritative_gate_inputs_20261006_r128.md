# B8 权威门禁输入捕获 r128

捕获时间（UTC）：`2026-10-05T18:46:35.305010+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r254.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：829；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Full repository suite includes the B8 authoritative state gate, B8 capture builder, and screened-window coverage tests; 1213 passed in 857.32s.；捕获器回归测试：Full repository suite includes B8 capture builder and screened-window coverage tests; 1213 passed in 857.32s.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：Full repository suite run on 2026-10-06 after screened-window coverage audit and B8 registration: 1213 passed in 857.32s. Software regression evidence only; no predictive validation.。

机器快照：[agc_b8_authoritative_gate_inputs_20261006_r128.json](../results/agc_b8_authoritative_gate_inputs_20261006_r128.json)。
