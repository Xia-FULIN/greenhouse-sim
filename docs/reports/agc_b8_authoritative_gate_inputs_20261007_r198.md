# B8 权威门禁输入捕获 r198

捕获时间（UTC）：`2026-10-06T18:52:57.418552+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261007_r320.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：853；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Full pytest passed 1289 tests against previous equivalent r197 capture; post-r198 current-pointer checks pending；捕获器回归测试：Full pytest passed 1289 tests against previous equivalent r197 capture; post-r198 current-pointer checks pending；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：python -m pytest -q: 1289 passed, 1 third-party DeprecationWarning, 872.95s. Full suite ran against r197 and completion audit r101; r198 differs by refreshed capture/snapshot evidence only. Post-r198 gate check pending.。

机器快照：[agc_b8_authoritative_gate_inputs_20261007_r198.json](../results/agc_b8_authoritative_gate_inputs_20261007_r198.json)。
