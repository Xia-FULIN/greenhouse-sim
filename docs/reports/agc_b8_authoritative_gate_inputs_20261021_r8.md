# B8 权威门禁输入捕获 r8

捕获时间（UTC）：`2026-10-20T19:03:39.600406+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261008_r390.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：906；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：7 passed in focused current-pointer, historical-archive, and new registration checks；捕获器回归测试：102 passed, 2 deselected, 20 xfailed in targeted builder/archive checks；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：1495 passed, 20 xfailed in 861.76s; exit code 0。
- 独立证据注册：56 项接纳、34 项拒收并保留为待核查。

机器快照：[agc_b8_authoritative_gate_inputs_20261021_r8.json](../results/agc_b8_authoritative_gate_inputs_20261021_r8.json)。
