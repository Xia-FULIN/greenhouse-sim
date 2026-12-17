# B8 权威门禁输入捕获 r89

捕获时间（UTC）：`2026-10-05T08:43:58.660974+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r225.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：799；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Full pytest: 1164 passed in 963.88s; affected B6/B8/V1/fogging subset: 122 passed；捕获器回归测试：Capture builder and current-source evidence binding tests passed in the full suite；管路参数溯源测试：4 passed；B6 迟到观测会话测试：Full suite includes persisted latest-correction metadata, checkpoint restore and tampered future-time rejection; AGC hidden-state and delay validation remain open。
- 全仓测试重跑：True；结果：python -m pytest -q: 1164 passed in 963.88s; complete suite rerun after source audit refresh。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r89.json](../results/agc_b8_authoritative_gate_inputs_20261005_r89.json)。
