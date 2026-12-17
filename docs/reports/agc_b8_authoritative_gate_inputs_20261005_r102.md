# B8 权威门禁输入捕获 r102

捕获时间（UTC）：`2026-10-05T12:10:38.608970+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r239.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：812；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Covered by completed full-suite run: 1186 passed; engineering regression only.；捕获器回归测试：Covered by completed full-suite run: 1186 passed; engineering regression only.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：python -m pytest -q: 1186 passed in 1012.14s on 2026-10-05.。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r102.json](../results/agc_b8_authoritative_gate_inputs_20261005_r102.json)。
