# B8 权威门禁输入捕获 r112

捕获时间（UTC）：`2026-10-01T19:00:39.948392+00:00`  
工作区快照：`docs/results/agc_b0_dataset_integrity_20261002_r4.json`  
B7 检查点：`15/24`，SHA-256 `ed4d74db812572257182efa0a883547c1c8094a1bdd3786bb61cc0911fb1733d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 仍在执行。此捕获记录的是检查点时刻的中间状态；不是预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：712；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：50 passed across source-claim reconciliation, B8 gate/builder, shadow replay, climate-computer, and six-team resume audits；捕获器回归测试：included in 50-test combined run；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：not_run_at_capture。

机器快照：[agc_b8_authoritative_gate_inputs_20261002_r112.json](../results/agc_b8_authoritative_gate_inputs_20261002_r112.json)。
