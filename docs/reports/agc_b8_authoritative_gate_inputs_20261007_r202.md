# B8 权威门禁输入捕获 r202

捕获时间（UTC）：`2026-10-06T19:43:24.009513+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261007_r324.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：854；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：94 passed across test_b8_capture_builder and B0 metadata coverage; 20 targeted RH/glass/current-license evidence tests passed, with some overlap between suites.；捕获器回归测试：tests/test_b8_capture_builder.py: 94 passed within the combined B8 builder/B0 metadata suite.；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：python -m pytest -q: 1289 passed, 1 third-party warning on the equivalent source tree before license metadata and current-source evidence refresh. The full suite was not rerun after this documentation/provenance update; latest focused checks are recorded separately.。

机器快照：[agc_b8_authoritative_gate_inputs_20261007_r202.json](../results/agc_b8_authoritative_gate_inputs_20261007_r202.json)。
