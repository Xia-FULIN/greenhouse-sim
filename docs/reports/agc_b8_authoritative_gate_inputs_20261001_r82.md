# B8 权威门禁输入捕获 r82

捕获时间（UTC）：`2026-10-01T15:27:26.529614+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261001_r63.json`  
B7 检查点：`24/24`，SHA-256 `09dc7d043f1c5c4f84fbd7d869b28b672f9c659930d14936d51e85febaf43036`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：710；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Post-capture focused regression run: 22 passed across B8 pointer, B8 capture-builder, hydronic provenance, fogging reconciliation, and V1 replay-audit test modules.；捕获器回归测试：B8 capture builder module passed within the 22-test focused regression run; V1 r14 replay audit remains bound to the current source evidence.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：The full suite was run before refreshing stale evidence references: 972 passed and 5 failed on stale hashes/evidence references. After refresh, the affected focused modules passed (22 tests); the full suite was not rerun. B3 phase-change endpoint focused tests separately passed (136).。

机器快照：[agc_b8_authoritative_gate_inputs_20261001_r82.json](../results/agc_b8_authoritative_gate_inputs_20261001_r82.json)。
