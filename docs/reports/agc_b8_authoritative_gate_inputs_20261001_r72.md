# B8 权威门禁输入捕获 r72

捕获时间（UTC）：`2026-10-01T12:47:10.468963+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261001_r53.json`  
B7 检查点：`24/24`，SHA-256 `09dc7d043f1c5c4f84fbd7d869b28b672f9c659930d14936d51e85febaf43036`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：708；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：stable-pointer hash test pending immediate post-capture verification；捕获器回归测试：61 passed across V2 runtime, closed-loop mode, snapshot-resume contracts, and capture-builder tests；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Latest complete pytest suite on prior source: 964 passed; current six-team full-day snapshot/resume audit passed; 61 focused V2 runtime/mode/snapshot and capture-builder tests passed; full suite not rerun.。

机器快照：[agc_b8_authoritative_gate_inputs_20261001_r72.json](../results/agc_b8_authoritative_gate_inputs_20261001_r72.json)。
