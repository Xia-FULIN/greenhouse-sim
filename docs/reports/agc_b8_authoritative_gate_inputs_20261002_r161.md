# B8 权威门禁输入捕获 r161

捕获时间（UTC）：`2026-10-02T07:33:49.440243+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261002_r115.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：734；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：Pending post-capture pointer-integrity regression; pre-capture combined B7/B8 run: 7 passed, 1 expected stale-hash failure after source edits.；捕获器回归测试：B7 screen/audit tests: 4 passed; builder/gate tests will be rerun after capture.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Full repository suite not rerun; last recorded 1043 passed predates current B7 baseline changes.。

机器快照：[agc_b8_authoritative_gate_inputs_20261002_r161.json](../results/agc_b8_authoritative_gate_inputs_20261002_r161.json)。
