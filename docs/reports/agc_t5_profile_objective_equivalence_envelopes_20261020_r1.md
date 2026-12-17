# T5/T6既有参数剖面的近等价目标包络（只读后分析）

本报告只汇总既有 profile JSON，没有重拟合、读取新的数据行或重跑模型。0.1%/1%/5% 是围绕有限网格最小确定性训练目标的描述性容差，不是置信区间或统计似然阈值。

## 训练目标近等价集

| 配置 | 网格数 | 容差带 | 入选网格数 | 结构容量范围 J m⁻² K⁻¹ | 空气导度范围 W m⁻² K⁻¹ | 其余参数范围 | T/RH/CO₂训练RMSE范围 |
|---|---:|---:|---:|---:|---:|---|---|
| P1 lumped_structure | 375 | 0.1% | 67 | [2000000.0, 16000000.0] | [5.0, 100.0] | `{'structure_outdoor_conductance_w_m2_k': [1.0, 15.0], 'structure_input_fraction': [0.5, 1.0], 'time_scale_capacity_over_air_conductance_hours': [5.555555555555555, 888.8888888888889]}` | temperature_c 0.8984–0.9006; relative_humidity_pct 6.403–6.414; co2_ppm 179.7–179.7 |
| P1 lumped_structure | 375 | 1.0% | 375 | [2000000.0, 16000000.0] | [5.0, 100.0] | `{'structure_outdoor_conductance_w_m2_k': [1.0, 15.0], 'structure_input_fraction': [0.0, 1.0], 'time_scale_capacity_over_air_conductance_hours': [5.555555555555555, 888.8888888888889]}` | temperature_c 0.8984–0.9025; relative_humidity_pct 6.403–6.438; co2_ppm 179.7–179.7 |
| P1 lumped_structure | 375 | 5.0% | 375 | [2000000.0, 16000000.0] | [5.0, 100.0] | `{'structure_outdoor_conductance_w_m2_k': [1.0, 15.0], 'structure_input_fraction': [0.0, 1.0], 'time_scale_capacity_over_air_conductance_hours': [5.555555555555555, 888.8888888888889]}` | temperature_c 0.8984–0.9025; relative_humidity_pct 6.403–6.438; co2_ppm 179.7–179.7 |
| V1 thermal_storage扩展 | 100 | 0.1% | 25 | [2000000.0, 16000000.0] | [5.0, 100.0] | `{'thermal_input_to_air_fraction': [0.25, 0.25], 'thermal_time_scale_hours': [5.555555555555555, 888.8888888888889]}` | temperature_c 0.8922–0.8936; relative_humidity_pct 6.375–6.382; co2_ppm 179.7–179.7 |
| V1 thermal_storage扩展 | 100 | 1.0% | 100 | [2000000.0, 16000000.0] | [5.0, 100.0] | `{'thermal_input_to_air_fraction': [0.25, 1.0], 'thermal_time_scale_hours': [5.555555555555555, 888.8888888888889]}` | temperature_c 0.8922–0.9025; relative_humidity_pct 6.375–6.438; co2_ppm 179.7–179.7 |
| V1 thermal_storage扩展 | 100 | 5.0% | 100 | [2000000.0, 16000000.0] | [5.0, 100.0] | `{'thermal_input_to_air_fraction': [0.25, 1.0], 'thermal_time_scale_hours': [5.555555555555555, 888.8888888888889]}` | temperature_c 0.8922–0.9025; relative_humidity_pct 6.375–6.438; co2_ppm 179.7–179.7 |

## 共享通风有效面积倍率

| 模型 | 网格数 | 0.1%近等价倍率 | 1%近等价倍率 | 5%近等价倍率 | 训练选中倍率 |
|---|---:|---|---|---|---:|
| M1 | 6 | [0.05, 0.05] | [0.05, 0.05] | [0.05, 0.1] | 0.05 |
| M3 | 6 | [0.05, 0.05] | [0.05, 0.05] | [0.05, 0.1] | 0.05 |

## 判读

聚合结构两组网格在1%训练目标容差内包含很大比例、甚至全部的参数网格；边界最优和宽参数范围表明有限 AGC 窗口没有唯一确定这些物理参数。此结果本身只关乎训练评分等价，不足以判断近等价参数在未见响应上的动作方向是否一致。

源结果只在选定配置上保存了一次内部评估指标，没有对整个近等价参数集合计算留出响应包络。若只靠现存JSON，无法补出该包络；重跑才可得到，但当前不重跑。故结论保持：聚合热结构为可选情景，不进入默认；共享通风只作为机理一致的候选情景，有效几何倍率未辨识。两者均 `experimental / hold`。

工作似然使用的 VAR(1) 误差结构未验证，不得报告统计置信区间。所有数据已被开发使用，内部隔间评价不是外部独立验证。
