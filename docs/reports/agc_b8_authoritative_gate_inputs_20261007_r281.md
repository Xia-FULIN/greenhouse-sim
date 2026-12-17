# B8 权威门禁输入捕获 r281

捕获时间（UTC）：`2026-10-07T11:45:33.937069+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261007_r382.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：897；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Included in current full suite: 1385 passed, 0 failed；捕获器回归测试：Included in current full suite: 1385 passed, 0 failed; prior focused capture-builder run: 101 passed；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：uv run --with pytest python -m pytest -q: 1385 passed, 0 failed in 812.31s (0:13:32), current source including B0 4TU publisher-file-scope audit and B8 registration。

机器快照：[agc_b8_authoritative_gate_inputs_20261007_r281.json](../results/agc_b8_authoritative_gate_inputs_20261007_r281.json)。
