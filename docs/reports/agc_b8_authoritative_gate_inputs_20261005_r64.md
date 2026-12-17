# B8 权威门禁输入捕获 r64

捕获时间（UTC）：`2026-10-05T04:38:50.716386+00:00`  
工作区快照：`docs/results/agc_b0_current_snapshot_20261005_r203.json`  
B7 检查点：`24/24`，SHA-256 `1a58c1a83906cacea3a6858ad1d3ceee9e8623e89136d9084a609222aec7136d`  
门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

B7 运行已结束，但运行结束本身不构成预测验证、控制收益或生产安全证据。

本次验证：
- B0 源文件数：797；发布数据 24 项，manifest 匹配：True。
- 定向 B8 测试：targeted split/calibration/B8 tests: 78 passed; B8 state gate remains fail-closed；捕获器回归测试：python -m pytest tests/test_splits.py tests/test_b5_split_integrity_audit.py tests/test_thermal_calibration.py tests/test_humidity_calibration.py tests/test_co2_calibration.py tests/test_calibration_validation.py tests/test_calibration_artifact_audit.py tests/test_b8_capture_builder.py -q: 78 passed；管路参数溯源测试：4 passed；B6 迟到观测会话测试：not_run_at_capture。
- 全仓测试重跑：False；结果：Full pytest last passed 1153 tests before B5 split-integrity edits; after edits, targeted split/calibration/B8 suites passed 78 tests and the V1 replay audit remains bitwise exact; full suite not rerun.。

机器快照：[agc_b8_authoritative_gate_inputs_20261005_r64.json](../results/agc_b8_authoritative_gate_inputs_20261005_r64.json)。
