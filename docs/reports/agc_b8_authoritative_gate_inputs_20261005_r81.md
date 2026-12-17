# B8 权威门禁输入捕获 r81

捕获时间（UTC）：`2026-10-05T07:46:47.369680+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r216.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：799；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：64 passed in 5.62s after r79 capture; r81 follows documentation-only update；捕获器回归测试：64 passed in 5.62s after r79 capture; r81 follows documentation-only update；管路参数溯源测试：4 passed；B6 迟到观测会话测试：16 passed in prior focused/full-suite verification。
- 全仓测试重跑：True；结果：1163 passed in 853.52s (2026-10-05; python -m pytest -q); after knowledge-card-only edit: 54 passed in 0.82s in tests/test_v2_multinode_thermal_flux.py。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r81.json](../results/agc_b8_authoritative_gate_inputs_20261005_r81.json)。
