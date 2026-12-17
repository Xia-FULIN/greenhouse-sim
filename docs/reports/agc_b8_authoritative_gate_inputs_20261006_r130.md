# B8 权威门禁输入捕获 r130

捕获时间（UTC）：`2026-10-05T19:17:01.554712+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261006_r256.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：831；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Post-r129 focused B8 state-gate/capture, screened-coverage, flux-activity, and multinode thermal-flux tests: 140 passed in 6.42s.；捕获器回归测试：Post-r129 focused regression covering the updated B8 builder and audit registration: 140 passed in 6.42s. Full suite not rerun after the latest addition.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Last full suite 1213 passed in 857.32s on the prior source snapshot; it predates the latest flux-activity audit and B8 registration. Current focused regression after pointer refresh: 140 passed in 6.42s. Full suite not rerun; no predictive validation.。

机器快照：[agc_b8_authoritative_gate_inputs_20261006_r130.json](../results/agc_b8_authoritative_gate_inputs_20261006_r130.json)。
