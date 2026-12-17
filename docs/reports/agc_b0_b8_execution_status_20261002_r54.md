# AGC 玻璃温室 B0–B8 执行状态增补 r54

日期：2026-10-02。承接 r53；重读完整目标规格，补做 B6/B7 观测与迟到数据路径回归。

## B6/B7 软件路径回归

本轮下列传感器模型、EKF/UKF、延迟情景、迟到观测重传播、估计会话与传感器故障测试 **44 passed**：

- `tests/test_v2_sensor_model.py`
- `tests/test_v2_air_ukf.py`
- `tests/test_v2_air_ekf.py`
- `tests/test_delayed_observation_repropagation.py`
- `tests/test_b7_sensor_fault_scenarios.py`
- `tests/test_b6_delay_scenarios.py`
- `tests/test_b6_delayed_observation_repropagation_candidate.py`
- `tests/test_b6_delayed_estimation_session.py`

测试通过仅证明被覆盖的软件接口/场景可复现，不证明隐藏状态可观测、滤波改善自由运行预测，或参数估计可辨识。

## B1 R2 运行状态

- R2 会话 54844 和三个计算 worker 仍活动；CPU 持续增长、内存稳定。
- checkpoint 仍为 9/12；尚无 Reference、Ideas、Trigger 的 1.0 s 文件。完整性审计最近一次对 9 项均通过，见 r52。
- 不修改签名输入、不重启当前任务。完成后继续做全矩阵审计、异常计数器作用域修复及当前源版本的边审计刷新。

## 状态边界

B0–B8 总体目标仍未完成。模型维持 `experimental`，晋级维持 `hold`；本轮测试不作为预测验收或模型晋级依据。
