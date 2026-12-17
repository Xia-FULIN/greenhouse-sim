# P1 聚合结构态参数剖面先导（T5）

状态：`internal_bounded_P1_structure_profile_pilot`；`experimental / hold`。本次实际运行 `StructureModelParameters(mode='lumped_structure')`，不是旧 V1 thermal_storage 扩展。

## 证据边界

训练目标并列使用确定性多输出归一误差与条件高斯 VAR(1) 工作似然。残差误差分布/平稳性尚未验证，不套似然比阈值、不报置信区间。现有窗口提供的是条件传播证据，不是独立外部验证。

固定训练隔间：agrifusion, ideas, mugrow；一次性内部评估隔间：reference, tomatonuts, trigger。窗口：2024-09-15T00:00:00+00:00, 2024-09-15T12:00:00+00:00, 2024-10-15T00:00:00+00:00, 2024-10-15T12:00:00+00:00，每段 120 分钟。

工作似然训练最优情景：C=2,000,000 J m⁻² K⁻¹，Kair=100，Kout=15 W m⁻² K⁻¹，热输入进入结构比例=0。边界命中：`{'structure_capacity': True, 'air_structure_conductance': True, 'structure_outdoor_conductance': True, 'structure_input_fraction': True}`。此为有限分析网格上的情景排序，不是参数估计。需要注意，最优 P1 网格点的训练工作 log-likelihood 比 V1 基线低 0.0038；确定性归一 RMSE 最优点与工作似然最优点也不是同一参数组合，因此不能把“网格内最优”误读为 P1 胜过基线。

| 输出 | 基线留出 RMSE | P1 情景 RMSE | 相对变化 |
|---|---:|---:|---:|
| 温度 °C | 1.8453 | 1.8474 | +0.112% |
| RH % | 4.7921 | 4.7896 | -0.051% |
| CO₂ ppm | 134.22 | 134.22 | +0.001% |

现阶段不晋级该状态。若最优点贴边、参数剖面平坦，或留出输出改善小/不一致，应维持简单模型或将结构态仅作情景。完整参数网格、失败和窗口状态见 JSON。

机器结果：`agc_p1_lumped_structure_profile_t5_20261020_r1.json`。
