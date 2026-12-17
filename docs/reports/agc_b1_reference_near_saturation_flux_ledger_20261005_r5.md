# B1 Reference 近饱和窗口：已消费热湿通量账本复核

本次以原有 Reference 实测天气/执行器回放、相同初始条件和 0.25 s 固定步长重跑。临时包装器只读取中央守恒求解器返回的 `StateAdvanceResult.flux_ledger`；未修改通量、物理参数或状态。数值仍是候选隐藏节点模拟，不是 AGC 顶层空气测量。

| 区间终点 UTC | 顶层 T 起→终 °C | 派生 RH 起→终 % | 水汽净入顶层 kg/m² | 显热 J/m² | 潜热 J/m² | 长波 J/m² | 短波 J/m² | 库存闭合 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 2024-10-15T00:05:00+00:00 | 17.400 → 15.948 | 85.300 → 85.977 | -0.00051922 | -871.467 | 0.000 | 0.000 | 0.000 | True |
| 2024-10-15T00:10:00+00:00 | 15.948 → 16.212 | 85.977 → 88.205 | 0.00025562 | 158.510 | 0.000 | 0.000 | 0.000 | True |
| 2024-10-15T00:15:00+00:00 | 16.212 → 15.801 | 88.205 → 90.891 | 2.29238e-05 | -246.995 | 0.000 | 0.000 | 0.000 | True |
| 2024-10-15T00:20:00+00:00 | 15.801 → 15.396 | 90.891 → 93.324 | 2.87599e-06 | -243.113 | 0.000 | 0.000 | 0.000 | True |
| 2024-10-15T00:25:00+00:00 | 15.396 → 15.018 | 93.324 → 95.615 | -2.78203e-08 | -226.534 | 0.000 | 0.000 | 0.000 | True |
| 2024-10-15T00:30:00+00:00 | 15.018 → 14.676 | 95.615 → 97.740 | -5.8152e-07 | -205.635 | 0.000 | 0.000 | 0.000 | True |
| 2024-10-15T00:35:00+00:00 | 14.676 → 14.364 | 97.740 → 99.706 | -1.388e-06 | -187.030 | 0.000 | 0.000 | 0.000 | True |
| 2024-10-15T00:40:00+00:00 | 14.364 → 14.082 | 99.706 → 101.516 | -1.93294e-06 | -169.588 | 0.000 | 0.000 | 0.000 | True |
| 2024-10-15T00:45:00+00:00 | 14.082 → 13.819 | 101.516 → 103.221 | -2.61527e-06 | -157.908 | 0.000 | 0.000 | 0.000 | True |
| 2024-10-15T00:50:00+00:00 | 13.819 → 13.580 | 103.221 → 104.724 | -6.51097e-06 | -143.188 | 0.000 | 0.000 | 0.000 | True |

## 最后一个成功区间的机制分解

以下为 00:45–00:50 UTC 实际进入中心求解器账本的积分值；符号约定为正值流入顶层空气、负值流出。

| 类别 | 机制 | 源 → 目标 | 积分值 | 积分单位 |
|---|---|---|---:|---|
| sensible_heat | screen.interzone_air_exchange | indoor_air → top_air | 3119.52257 | J m-2 |
| sensible_heat | thermal.convection.blackout_screen_top_air | blackout_screen → top_air | 466.745304 | J m-2 |
| sensible_heat | thermal.convection.screen_top_air | thermal_screen → top_air | 158.324414 | J m-2 |
| sensible_heat | thermal.convection.top_air_glass | top_air → glass | -3771.66176 | J m-2 |
| sensible_heat | ventilation.shared_airflow.exchange | top_air → outdoor_air | -116.118774 | J m-2 |
| water_mass | phase_change.glass_condensation.top_air | top_air → condensate | -8.36963232e-06 | kg water m-2 |
| water_mass | phase_change.thermal_screen_evaporation.top_air | screen_film → top_air | 4.95662164e-07 | kg water m-2 |
| water_mass | screen.interzone_air_exchange | indoor_air → top_air | 7.03197371e-05 | kg water m-2 |
| water_mass | ventilation.shared_airflow.exchange | top_air → outdoor_air | -6.8956735e-05 | kg water m-2 |

## 室内空气与顶部空气的内部热交换

下表保留所有触及内部节点的原始有向边积分，特别是管道热源→室内空气和室内空气↔顶部空气；正值按源→目标方向。它能定位账本中的热量路由，但不能单独证明该机制在真实温室中的因果贡献。

| 机制 | 源 → 目标 | 积分值 | 单位 |
|---|---|---:|---|
| screen.interzone_air_exchange | indoor_air → top_air | 3119.52257 | J m-2 |
| thermal.convection.indoor_air_glass | indoor_air → glass | 10.049946 | J m-2 |
| thermal.convection.screen_air | indoor_air → thermal_screen | 512.192026 | J m-2 |
| thermal.convection.top_air_glass | top_air → glass | 3771.66176 | J m-2 |
| — | 本区间无已消费的管道→室内空气显热边 | 0 | — |

## 玻璃凝结水—潜热配对积分（最后一个成功区间）

正值按登记源→目标方向转移。仅按相同 `phase_change_id` 对中央求解器实际消费的水质量与潜热边积分；接口声明本身不视为相变事件。

| 相变 ID | 水边源→目标 | 凝结水 kg/m² | 潜热边源→目标 | 潜热 J/m² | 水量×潜热汽化系数 J/m² | 配对闭合 |
|---|---|---:|---|---:|---:|---|
| greenlight_style_multinode_thermal_candidate_v1:GreenLight Vanthoor 2011 Eq. 8.38-8.40/Table 8.3-8.4; Greenhouses-Library Radiation_T4 and AirThroughScreen:GreenLight@e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f;Greenhouses-Library@89ae0e8097eb0751abce2013d304fa5f9c09b885:glass_condensation_from_indoor_air | indoor_air → condensate | 1.69609985e-08 | condensate → glass | 0.0415544464 | 0.0415544464 | True |
| greenlight_style_multinode_thermal_candidate_v1:GreenLight Vanthoor 2011 Eq. 8.38-8.40/Table 8.3-8.4; Greenhouses-Library Radiation_T4 and AirThroughScreen:GreenLight@e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f;Greenhouses-Library@89ae0e8097eb0751abce2013d304fa5f9c09b885:glass_condensation_from_top_air | top_air → condensate | 8.36963232e-06 | condensate → glass | 20.5055992 | 20.5055992 | True |

## 解释边界

逐区间表给出顶层空气库存与净通量；机器 JSON 还保留触及全部内部节点的有向边、可用热/空气/水/CO₂节点库存平衡，以及按 phase_change_id 配对的玻璃凝结水/潜热区间积分。相变声明不代表事件；只有实际 ledger 边的积分才代表候选回放发生了通量。若管道热边缺席，只说明该候选回放区间没有消费该边，不能解释成观测到的真实管道热量为零。内部边不能当作额外外边界负荷。

这是沿既有候选方程链的过程账本，不是方程正确性证据。未观测隐藏初态、参数和历史天气/动作回放仍限制因果解释；结果不得用于调参宣称校准，也不是独立留出验证。模型保持 `experimental/hold`。

完成区间：10；回放终止边界：2024-10-15T00:50:00+00:00 UTC, top_air 节点 RH 105.000401% > 105.000% 上限。
机器结果：[agc_b1_reference_near_saturation_flux_ledger_20261005_r5.json](../results/agc_b1_reference_near_saturation_flux_ledger_20261005_r5.json)。
