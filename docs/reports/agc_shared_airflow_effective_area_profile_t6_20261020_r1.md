# 共享通风有效窗面积情景剖面（T6）

不是统计剖面似然，也不辨识窗面积/Cd/防虫网/空气体积的物理分解。候选状态 `experimental / hold`。

共同质量门窗口：60 个；训练隔间 agrifusion, ideas, mugrow，内部评估隔间 reference, tomatonuts, trigger。外层 5 分钟、内部步长 30 秒；15/30/60/120 分钟窗口误差均保留。

## 训练队参数剖面

### M1

| 面积倍率 | 联合归一损失（120m） | 温度 RMSE | RH RMSE | CO₂ RMSE | 完成窗 |
|---:|---:|---:|---:|---:|---:|
| 0.05 | 0.72547 | 0.9819 | 17.39 | 226.5 | 30 |
| 0.1 | 0.75148 | 0.9818 | 20.22 | 189.8 | 30 |
| 0.25 | 0.80287 | 0.9816 | 23.75 | 161.6 | 30 |
| 0.5 | 0.85713 | 0.9813 | 25.81 | 167.8 | 30 |
| 1 | 0.91137 | 0.981 | 27.31 | 186.1 | 30 |
| 2 | 1.0026 | 0.9537 | 29.46 | 227.2 | 30 |

训练选定情景倍率：0.05（不代表已校准）。评估隔间一次性指标：
T=1.953 °C, RH=17.27 percentage points, CO₂=129.3 ppm; completed windows=30.

### M3

| 面积倍率 | 联合归一损失（120m） | 温度 RMSE | RH RMSE | CO₂ RMSE | 完成窗 |
|---:|---:|---:|---:|---:|---:|
| 0.05 | 0.72555 | 0.9823 | 17.4 | 226.5 | 30 |
| 0.1 | 0.75156 | 0.9822 | 20.22 | 189.8 | 30 |
| 0.25 | 0.80296 | 0.982 | 23.75 | 161.6 | 30 |
| 0.5 | 0.85722 | 0.9817 | 25.81 | 167.8 | 30 |
| 1 | 0.91148 | 0.9814 | 27.32 | 186.1 | 30 |
| 2 | 1.0027 | 0.9544 | 29.46 | 227.2 | 30 |

训练选定情景倍率：0.05（不代表已校准）。评估隔间一次性指标：
T=1.953 °C, RH=17.27 percentage points, CO₂=129.3 ppm; completed windows=30.

## 解释限制

- A selected scale is a conditional effective-flow scenario, not a fitted greenhouse geometry or identified physical ventilation rate.
- M3 adds the fixed P1 lumped structure parameters selected in T5; the airflow scale is profiled conditionally, not jointly with the P1 thermal parameters.
- If the profile remains flat or the training-selected scenario transfers poorly across compartments, keep shared airflow as candidate/scenario and do not promote.
- 共享流情景不能仅凭内部误差决定模型晋级；必须结合共用质量门、失败覆盖、温湿度/CO₂联合表现和未辨识参数的不确定性。

机器结果：`agc_shared_airflow_effective_area_profile_t6_20261020_r1.json`。
