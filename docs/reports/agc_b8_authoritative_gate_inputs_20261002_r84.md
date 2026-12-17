# B8 权威门禁输入捕获 r84

捕获时间（UTC）：`2026-10-01T16:41:53.915241+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261002_r66.json`  
B7 检查点：`4/24`，SHA-256 `3f724a45df14f6faa2d8098a2a26c84f683d97484ea41801d2447701a7a5a923`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 仍在执行。此捕获记录的是检查点时刻的中间状态；不是预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：710；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：B0-B8 completion-evidence and B8 gate tests: 9 passed；捕获器回归测试：B8 capture-builder tests after explicit checkpoint-path fix: 10 passed；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not run in this capture turn。
- 全仓测试重跑：False；结果：Full repository pytest: 977 passed in 721.62s on a pre-progress-summary revision; full suite not rerun after current changes. Current targeted: B7 summary/source fingerprint 17 passed; B1 runtime/etc 171 passed; B0-B8/B8 gate 9 passed; capture-builder 10 passed.。

机器快照：[agc_b8_authoritative_gate_inputs_20261002_r84.json](../results/agc_b8_authoritative_gate_inputs_20261002_r84.json)。
