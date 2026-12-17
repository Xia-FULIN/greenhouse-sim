# Reference 顶层空气 RH 边界的玻璃对流通量归因

重算区间：`2024-10-15T00:45:00+00:00` 至 `2024-10-15T00:50:00+00:00`，300.0 s；内部步长 0.25 s。

本审计从中央求解器实际消费的五分钟 FluxLedger 重新按机制求和，验证聚合值与原账本总量一致。

| 热机制 | 对 top_air 的积分热量 (J/m²) |
|---|---:|
| `screen.interzone_air_exchange` | 3119.52257 |
| `thermal.convection.blackout_screen_top_air` | 466.745304 |
| `thermal.convection.screen_top_air` | 158.324414 |
| `thermal.convection.top_air_glass` | -3771.66176 |
| `ventilation.shared_airflow.exchange` | -116.118774 |
| **总显热** | **-143.188255** |

| 水汽机制 | 对 top_air 的积分水量 (kg/m²) |
|---|---:|
| `phase_change.glass_condensation.top_air` | -8.36963232e-06 |
| `phase_change.thermal_screen_evaporation.top_air` | 4.95662164e-07 |
| `screen.interzone_air_exchange` | 7.03197371e-05 |
| `ventilation.shared_airflow.exchange` | -6.8956735e-05 |
| **总水汽通量** | **-6.51096806e-06** |

## 解释

该窗 top-air RH 从 103.220634% 升至 104.724274%，净水汽通量为负（空气净失水）。同时，top-air→glass 对流边在该五分钟内带走 3771.662 J/m²，是账本中最大的单项显热冷却机制；室内空气混合及两层幕面对 top_air 的加热抵消了大部分冷却。

这给出的是模型内部边界机制：该段 RH 上升可由降温抵消净除湿解释；它不证明玻璃温度或对流量在真实 AGC 温室中正确。

当前本地多节点模型对 top-air/glass 使用固定 conductance × 幕闭合率；GreenLight pinned 方程与 Greenhouses Modelica Library 均给出随温差绝对值的 0.33 次幂变化的自然对流形式。二者是候选方程差异，不能仅凭这段边界失败就替换或校准系数。

建议下一步：保留现行方程作为基线，建立独立的温差依赖玻璃对流候选，并显式登记玻璃面积/地面积比、倾角和系数先验；先做方程单元测试和边界敏感性，再判断是否值得跑全日回放。没有玻璃温度或凝结量观测时，不晋级。

机器结果：[agc_b1_reference_top_air_glass_convection_attribution_20261007_r1.json](../results/agc_b1_reference_top_air_glass_convection_attribution_20261007_r1.json)。
