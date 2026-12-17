# B8 权威门禁输入捕获 r90

捕获时间（UTC）：`2026-10-01T17:31:19.598101+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261002_r70.json`  
B7 检查点：`8/24`，SHA-256 `0c8cbc97019a17ac4f655e6ae6e114ed833c689982d95ecd7b1721d4bdd4e034`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 仍在执行。此捕获记录的是检查点时刻的中间状态；不是预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：710；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：984 full-suite tests passed; current capture builder has explicit V1 audit input binding；捕获器回归测试：984 passed full suite, plus 17 targeted tests after current pointer refresh；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：True；结果：984 passed in 734.97s on current workspace (2026-10-02)。

机器快照：[agc_b8_authoritative_gate_inputs_20261002_r90.json](../results/agc_b8_authoritative_gate_inputs_20261002_r90.json)。
