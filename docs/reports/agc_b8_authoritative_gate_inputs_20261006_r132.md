# B8 权威门禁输入捕获 r132

捕获时间（UTC）：`2026-10-05T19:43:19.060615+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r258.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：833；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Current focused B8 gate/capture and condensation coverage, flux-activity, distinct-regime, and multinode thermal-flux regression: 143 passed in 7.03s after r131.；捕获器回归测试：Updated B8 capture builder and distinct-regime registration covered in the 143-pass focused regression; current-pointer SHA-256 test passed.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Last full suite: 1213 passed in 857.32s on earlier source before the distinct-regime audit and B8 registration. Current focused regression after pointer refresh: 143 passed in 7.03s. Full suite not rerun; no predictive validation.。

机器快照：[agc_b8_authoritative_gate_inputs_20261006_r132.json](../results/agc_b8_authoritative_gate_inputs_20261006_r132.json)。
