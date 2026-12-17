# B5 六团队正式候选门禁复核（2026-09-19）

## 结果

当前源码重新运行 3 个 V1 候选配置，在完整时间范围和连续 late-30% 时间分割上各覆盖 6 个团队，共产生 180 个阈值失败项。机器结果：[v2b_formal_candidate_gate_20260919_r1.json](../results/v2b_formal_candidate_gate_20260919_r1.json)。

| 候选 | 分割 | 温度 RMSE | RH MAE | CO₂ RMSE | PAR RMSE |
|---|---|---:|---:|---:|---:|
| metered_energy_default | full | 2.953 | 18.120 | 258.433 | 69.152 |
| metered_energy_default | late-30% | 3.059 | 18.520 | 337.692 | 39.282 |
| pipe_temperature_proxy | full | 2.909 | 19.452 | 258.239 | 69.152 |
| pipe_temperature_proxy | late-30% | 3.186 | 20.241 | 337.343 | 39.282 |
| below_eave_inventory_experimental | full | 3.157 | 18.004 | 258.178 | 69.152 |
| below_eave_inventory_experimental | late-30% | 3.393 | 19.065 | 337.454 | 39.282 |

## 解释

- 没有候选通过联合门禁；模型和晋级状态保持 `experimental / hold`。
- `pipe_temperature_proxy` 在完整范围的温度 RMSE 仅略有下降，但 late-30% 温度和两个 RH 指标变差，不能据此选择或推广该候选。
- 该实验使用实测执行器输出作为边界，因而是 observed-output replay，不是自由运行预测、命令响应辨识或 MPC 控制收益验证。
- 没有进行参数拟合、后验选择或根据失败指标调参；结果只作为 B5 的候选筛选和门禁证据。

