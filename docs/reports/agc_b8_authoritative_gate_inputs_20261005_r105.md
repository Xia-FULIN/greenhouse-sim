# B8 权威门禁输入捕获 r105

捕获时间（UTC）：`2026-10-05T13:38:14.639567+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r241.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：814；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：141 passed in 9.53s scoped regression suite; includes B8 current-state/capture/runtime and candidate tests (not separately tallied)；捕获器回归测试：included in the 141-pass scoped regression suite; no separate count；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：python -m pytest -q: 1189 passed in 1024.61s. Afterward only standalone experiment harness output revision/source-hash manifest and report changed; py_compile and candidate tests passed.。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r105.json](../results/agc_b8_authoritative_gate_inputs_20261005_r105.json)。
