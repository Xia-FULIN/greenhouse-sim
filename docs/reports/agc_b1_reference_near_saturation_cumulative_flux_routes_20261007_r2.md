# B1 Reference 近饱和窗口：顶部空气累计通量路径审计

本报告只对已保存的中央求解器消费通量账本做确定性求和；没有重跑模型、改方程或调参。所有正负号均表示流入/流出候选隐藏的 `top_air` 节点。

## 跨 10 个区间的节点净变化

- 顶部空气温度变化：-3.820 °C。
- 派生顶部空气 RH 变化：+19.424 个百分点。
- 累计净热量：-2292.949 J/m²；累计净水汽：-0.000250856837 kg/m²。
- 同一 psychrometrics 关系下的首尾 RH Shapley 分解：温度 +23.217 点，水库存 -3.793 点，合计 +19.424 点；闭合=True。
- 所有类别的机制边与节点净通量最大闭合差：4.26e-13（相应类别积分单位）；闭合检查=True。

## 按机制累计到顶部空气的通量

正值为进入顶部空气，负值为离开。内部空气交换是内部节点之间的热湿路由，不是温室外边界负荷。

| 通量类别 | 机制 | 净进入 top_air | 正向边累计 | 负向边累计 | 单位 | 净值非零区间数 |
|---|---|---:|---:|---:|---|---:|
| air_transport | screen.interzone_air_exchange | +0 | +18.8002254 | -18.8002254 | kg dry air m-2 | 0 |
| air_transport | ventilation.shared_airflow.exchange | +0 | +0.405643414 | -0.405643414 | kg dry air m-2 | 0 |
| co2_mass | screen.interzone_air_exchange | +0.000308163403 | +0.000308163403 | +0 | kg CO2 m-2 | 10 |
| co2_mass | ventilation.shared_airflow.exchange | -0.00032815222 | +0 | -0.00032815222 | kg CO2 m-2 | 10 |
| sensible_heat | screen.interzone_air_exchange | +21162.7982 | +21162.7982 | +0 | J m-2 | 10 |
| sensible_heat | thermal.convection.blackout_screen_top_air | +3792.57435 | +3792.57435 | +0 | J m-2 | 10 |
| sensible_heat | thermal.convection.screen_top_air | +1520.2412 | +1520.2412 | +0 | J m-2 | 10 |
| sensible_heat | thermal.convection.top_air_glass | -24413.0955 | +248.90452 | -24662 | J m-2 | 10 |
| sensible_heat | ventilation.shared_airflow.exchange | -4355.46715 | +0 | -4355.46715 | J m-2 | 10 |
| water_mass | phase_change.glass_condensation.top_air | -4.13839796e-05 | +0 | -4.13839796e-05 | kg water m-2 | 8 |
| water_mass | phase_change.thermal_screen_evaporation.top_air | +5.24944905e-07 | +5.24944905e-07 | +0 | kg water m-2 | 2 |
| water_mass | screen.interzone_air_exchange | +0.0017914442 | +0.0017914442 | +0 | kg water m-2 | 10 |
| water_mass | ventilation.shared_airflow.exchange | -0.00200144201 | +0 | -0.00200144201 | kg water m-2 | 10 |

## 解释

在这条候选轨迹中，50 分钟累计水汽净通量为负，端点含水量项对 RH 变化的 Shapley 贡献也为负；RH 上升由温度项的正贡献超过含水量项的负贡献所致。显热账本显示，室内空气与幕面/屏幕向顶部空气的内部补热，与顶部空气向玻璃及室外的散热相抵。第一段开窗/热压通风对应的候选散热脉冲较大，之后即使发布窗位为零，账本仍有较小通风损失（含候选泄漏项）。

这些数字能把已消费的候选通量路径量化，但不能判定它们在真实温室中各自造成了多少温度/RH变化：隐藏顶部空气、玻璃/幕面状态和有效通风几何均未独立观测。尤其账本闭合只说明数值更新与自身通量一致，不证明方程物理正确。

## 分区间状态变化

| 区间终点 UTC | 顶部空气 ΔT °C | 派生 RH Δ百分点 | 净显热 J/m² | 净水汽 kg/m² | 边账本闭合 |
|---|---:|---:|---:|---:|---|
| 2024-10-15T00:05:00+00:00 | -1.4518 | +0.6768 | -871.467 | -0.00051922 | True |
| 2024-10-15T00:10:00+00:00 | +0.2641 | +2.2279 | +158.510 | +0.00025562 | True |
| 2024-10-15T00:15:00+00:00 | -0.4115 | +2.6860 | -246.995 | +2.29238e-05 | True |
| 2024-10-15T00:20:00+00:00 | -0.4050 | +2.4330 | -243.113 | +2.87599e-06 | True |
| 2024-10-15T00:25:00+00:00 | -0.3774 | +2.2910 | -226.534 | -2.78203e-08 | True |
| 2024-10-15T00:30:00+00:00 | -0.3426 | +2.1256 | -205.635 | -5.8152e-07 | True |
| 2024-10-15T00:35:00+00:00 | -0.3116 | +1.9657 | -187.030 | -1.388e-06 | True |
| 2024-10-15T00:40:00+00:00 | -0.2825 | +1.8098 | -169.588 | -1.93294e-06 | True |
| 2024-10-15T00:45:00+00:00 | -0.2631 | +1.7049 | -157.908 | -2.61527e-06 | True |
| 2024-10-15T00:50:00+00:00 | -0.2385 | +1.5036 | -143.188 | -6.51097e-06 | True |

本报告仅为过程账本的二次描述性汇总，不关闭 B1 的隐藏状态/参数可辨识性、独立观测或留出验证问题。模型仍为 `experimental`，`promotion_status=hold`。

机器结果：[agc_b1_reference_near_saturation_cumulative_flux_routes_20261007_r2.json](../results/agc_b1_reference_near_saturation_cumulative_flux_routes_20261007_r2.json)。
源账本：[agc_b1_reference_near_saturation_flux_ledger_20261006_r6.json](../results/agc_b1_reference_near_saturation_flux_ledger_20261006_r6.json)。
