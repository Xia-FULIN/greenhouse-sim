# B1 Reference 近饱和窗口：上层空气机制级通量预算

本报告只对已保存并由中央求解器消费的通量账本按机制重新汇总；不重跑模型，不改方程、参数或状态。

来源区间：`2024-10-15T00:00:00+00:00` 至 `2024-10-15T00:50:00+00:00`，共 10 个 5 分钟区间。

| 类别 | 机制 | 边 | 积分值 | 单位 |
|---|---|---|---:|---|
| air_transport | `screen.interzone_air_exchange` | indoor_air → top_air | 18.8002254 | kg dry air m-2 |
| air_transport | `screen.interzone_air_exchange` | top_air → indoor_air | -18.8002254 | kg dry air m-2 |
| air_transport | `ventilation.shared_airflow.exchange` | outdoor_air → top_air | 0.405643414 | kg dry air m-2 |
| air_transport | `ventilation.shared_airflow.exchange` | top_air → outdoor_air | -0.405643414 | kg dry air m-2 |
| co2_mass | `screen.interzone_air_exchange` | indoor_air → top_air | 0.000308163403 | kg CO2 m-2 |
| co2_mass | `ventilation.shared_airflow.exchange` | top_air → outdoor_air | -0.00032815222 | kg CO2 m-2 |
| sensible_heat | `screen.interzone_air_exchange` | indoor_air → top_air | 21162.7982 | J m-2 |
| sensible_heat | `thermal.convection.blackout_screen_top_air` | blackout_screen → top_air | 3792.57435 | J m-2 |
| sensible_heat | `thermal.convection.screen_top_air` | thermal_screen → top_air | 1520.2412 | J m-2 |
| sensible_heat | `thermal.convection.top_air_glass` | glass → top_air | 248.90452 | J m-2 |
| sensible_heat | `thermal.convection.top_air_glass` | top_air → glass | -24662 | J m-2 |
| sensible_heat | `ventilation.shared_airflow.exchange` | top_air → outdoor_air | -4355.46715 | J m-2 |
| water_mass | `phase_change.glass_condensation.top_air` | top_air → condensate | -4.13839796e-05 | kg water m-2 |
| water_mass | `phase_change.thermal_screen_evaporation.top_air` | screen_film → top_air | 5.24944905e-07 | kg water m-2 |
| water_mass | `screen.interzone_air_exchange` | indoor_air → top_air | 0.0017914442 | kg water m-2 |
| water_mass | `ventilation.shared_airflow.exchange` | top_air → outdoor_air | -0.00200144201 | kg water m-2 |

## 结果解释

上层空气的净热积分为 -2292.95 J/m²，净水汽变化为 -0.000250856837 kg/m²；两者分别与温度容量变化和水库存变化闭合。该窗口中幅值最大的显热边是 `thermal.convection.top_air_glass`（top_air → glass），积分 -24662 J/m²。

这是候选轨迹的边预算排序，不是因果归因：隐藏玻璃/幕上空气温度、窗几何和传热参数没有 AGC 直接观测。因而不能据此把玻璃边或通风边认定为真实温室残差的根因，也不据此选系数。

既有账本显示上层空气 RH 上升而水汽库存总体下降；需结合温度变化解释，不能把 RH 残差直接等同于水汽源项。下一步应在观测或边界证据允许时分别约束玻璃热边与通风边。

模型状态仍为 `experimental`，晋级状态仍为 `hold`。

机器结果：[agc_b1_reference_near_saturation_edge_budget_20261005_r1.json](../results/agc_b1_reference_near_saturation_edge_budget_20261005_r1.json)。
