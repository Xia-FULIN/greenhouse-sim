# B8 权威门禁输入捕获 r10

捕获时间（UTC）：`2026-10-20T13:26:58.656291+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261008_r390.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：906；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：not_run_at_capture；捕获器回归测试：not_run_at_capture；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：Full suite at final model/test code: 1470 passed, 20 xfailed, 1 failed only because stable B8 pointer captured pre-refresh builder hash; refreshing capture then rerunning that gate test.。
- 独立证据注册：54 项接纳、34 项拒收并保留为待核查。

机器快照：[agc_b8_authoritative_gate_inputs_20261020_r10.json](../results/agc_b8_authoritative_gate_inputs_20261020_r10.json)。
