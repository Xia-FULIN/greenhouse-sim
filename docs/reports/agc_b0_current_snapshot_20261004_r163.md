# B0 当前工作区快照 r163

本快照记录 B4 控制链到共享通风物理状态更新的定向回归，以及闭环测试新增的状态变化断言。

- Python 源码、实验、测试和工具：767 项，逐文件 SHA-256 已登记。
- 发布数据 manifest：24 项，全部匹配；本轮未修改原始发布数据。
- 定向回归：`tests/test_v2_closed_loop_runtime.py`、`tests/test_v2_shared_ventilation_flux.py`、`tests/test_v2_roof_window_actuator.py`，45 passed in 0.59 s。
- 新断言检查迎风/背风窗命令经约束与执行器进入共享空气流，显热、水汽和 CO₂通量再经中央守恒求解器改变相应状态。
- 场景参数与控制规则为合成候选值；该软件合同结果不是 AGC 执行器响应辨识、参数校准或预测性能验证。B4 的 AGC 实测命令—回读及独立响应留出仍开放。
- 本轮未运行全仓 pytest。模型保持 `experimental`，晋级保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261004_r163.json](../results/agc_b0_current_snapshot_20261004_r163.json)。
