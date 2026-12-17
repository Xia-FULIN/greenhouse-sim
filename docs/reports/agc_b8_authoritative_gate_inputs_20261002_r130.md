# B8 权威门禁输入捕获 r130

捕获时间（UTC）：`2026-10-01T20:54:22.012594+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261002_r81.json`  
B7 检查点：`23/24`，SHA-256 `7bbc46d722c570b637a40f9901dc600507ba6f810ea0a6f279f6cddd8c0cda85`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 仍在执行。此捕获记录的是检查点时刻的中间状态；不是预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：720；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：23 previous capture tests plus 3 forecast data-quality tests passed before r130 refresh; post-refresh suite pending；捕获器回归测试：23 previous capture tests plus 3 forecast data-quality tests passed before r130 refresh; post-refresh suite pending；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：not_run_at_capture。

机器快照：[agc_b8_authoritative_gate_inputs_20261002_r130.json](../results/agc_b8_authoritative_gate_inputs_20261002_r130.json)。
