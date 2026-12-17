# B8 权威门禁输入捕获 r83

捕获时间（UTC）：`2026-10-01T15:42:31.697156+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261001_r64.json`  
B7 检查点：`24/24`，SHA-256 `09dc7d043f1c5c4f84fbd7d869b28b672f9c659930d14936d51e85febaf43036`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：710；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：B8 capture-builder and authoritative-gate tests passed within the complete pytest suite (977 passed).；捕获器回归测试：B8 capture-builder regressions passed within the complete pytest suite (977 passed).；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：Full repository pytest suite: 977 passed in 721.62s after refreshing stale evidence references; the previously observed 5 stale-reference failures did not recur. This is engineering regression evidence, not predictive validation.。

机器快照：[agc_b8_authoritative_gate_inputs_20261001_r83.json](../results/agc_b8_authoritative_gate_inputs_20261001_r83.json)。
