# B8 权威门禁输入捕获 r231

捕获时间（UTC）：`2026-10-07T00:42:38.710422+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261007_r354.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：863；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Pre-capture regression: 104 passed, 1 failed because current pointer source hashes correctly detected a post-r230 B0 audit-script change; rerun after r231 capture required.；捕获器回归测试：Included in pre-capture 104 passed; pointer-hash assertion was the single expected stale-pointer failure, to be rerun after capture.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Full suite 1319 passed on pre-current-audit tree; 14 scoped B0 tests and 104 B8 regression tests passed before r231 capture, with one expected stale-pointer hash failure; full suite not rerun after audit-only edits.。

机器快照：[agc_b8_authoritative_gate_inputs_20261007_r231.json](../results/agc_b8_authoritative_gate_inputs_20261007_r231.json)。
