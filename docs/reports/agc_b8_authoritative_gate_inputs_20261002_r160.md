# B8 权威门禁输入捕获 r160

捕获时间（UTC）：`2026-10-02T06:50:33.980181+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261002_r114.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：734；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Focused B7/B8 gate regression: 37 passed in 1.90s after r159 capture; immutable pointer and source hashes verified；捕获器回归测试：B8 capture builder coverage included in focused 37-test B7/B8 group: passed；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Full repository suite 1043 passed before recent changes; 50 V2 runtime/closed-loop tests passed earlier; focused B7/B8 group 37 passed after current capture; full repository suite not rerun。

机器快照：[agc_b8_authoritative_gate_inputs_20261002_r160.json](../results/agc_b8_authoritative_gate_inputs_20261002_r160.json)。
