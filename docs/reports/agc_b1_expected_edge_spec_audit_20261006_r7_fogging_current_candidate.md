# B1 候选预期边清单与实测账本对照

本报告把独立编写的候选结构契约与六团队、三个时段的 V2 实际 FluxLedger 边图逐项对照。该规格借鉴 GreenLight 与 Greenhouses Modelica Library 的拓扑/方程组织，但不代表 AGC 已确认的真实几何或系数。

共 3 条展开契约；18 个运行、90 种实际边。状态汇总：非零观察 3，仅零值 0，未观察且激活未证 0。模型仍为 `experimental / hold`。

| 契约 | 类别 | 机制 / 域 | 端点 | 状态 | 运行覆盖 | 非零子步 |
|---|---|---|---|---|---:|---:|
| fogging_water_and_evaporation | water_mass | fogging.water_vapor_evaporation / fogging.air_water_vapor_delivery | fogging ↔ indoor_air | observed_nonzero | 18/18 | 445 |
| fogging_water_and_evaporation | water_mass | fogging.un_evaporated_liquid_drainage / fogging.un_evaporated_liquid_outflow | fogging ↔ drainage | observed_nonzero | 18/18 | 450 |
| fogging_water_and_evaporation | latent_heat | fogging.water_vapor_evaporation / fogging.air_water_vapor_delivery | indoor_air ↔ evaporative_cooling | observed_nonzero | 18/18 | 445 |

## 本范围之外的实际边

本文件只审计雾化子图；以下其它通量边不在本规格范围内，不代表漏建或异常：

| 类别 | 组件 | 机制 / 域 | 端点 | 运行覆盖 | 非零子步 |
|---|---|---|---|---:|---:|
| air_transport | multinode_thermal | screen.interzone_air_exchange / air_exchange.indoor_top | indoor_air ↔ top_air | 18/18 | 5382 |
| air_transport | shared_airflow | ventilation.shared_airflow.exchange / air_exchange.outdoor_indoor | outdoor_air ↔ top_air | 18/18 | 5400 |
| air_transport | multinode_thermal | screen.interzone_air_exchange / air_exchange.indoor_top | top_air ↔ indoor_air | 18/18 | 5382 |
| air_transport | shared_airflow | ventilation.shared_airflow.exchange / air_exchange.outdoor_indoor | top_air ↔ outdoor_air | 18/18 | 5400 |
| co2_mass | candidate_co2_dosing | co2.injection.delivered_mass / co2.indoor_injection | co2_supply ↔ indoor_air | 18/18 | 2700 |
| co2_mass | vanthoor_crop_process | crop.net_co2_exchange.vanthoor_ch9 / co2.crop_assimilation_respiration_exchange | co2_supply ↔ indoor_air | 18/18 | 5400 |
| co2_mass | multinode_thermal | screen.interzone_air_exchange / air_exchange.indoor_top | indoor_air ↔ top_air | 18/18 | 5035 |
| co2_mass | multinode_thermal | screen.interzone_air_exchange / air_exchange.indoor_top | top_air ↔ indoor_air | 18/18 | 347 |
| co2_mass | shared_airflow | ventilation.shared_airflow.exchange / air_exchange.outdoor_indoor | outdoor_air ↔ top_air | 4/18 | 772 |
| co2_mass | shared_airflow | ventilation.shared_airflow.exchange / air_exchange.outdoor_indoor | top_air ↔ outdoor_air | 17/18 | 4628 |
| latent_heat | canopy_transpiration | crop.transpiration / crop.transpiration_water_and_latent_heat | canopy ↔ evaporative_cooling | 18/18 | 5400 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|blackout_screen / thermal.edge.longwave.canopy|blackout_screen | blackout_screen ↔ canopy | 10/18 | 667 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|blackout_screen / thermal.edge.longwave.canopy|blackout_screen | canopy ↔ blackout_screen | 18/18 | 655 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|blackout_screen / thermal.edge.longwave.floor|blackout_screen | blackout_screen ↔ floor | 6/18 | 634 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|blackout_screen / thermal.edge.longwave.floor|blackout_screen | floor ↔ blackout_screen | 18/18 | 688 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|glass / thermal.edge.longwave.blackout_screen|glass | blackout_screen ↔ glass | 18/18 | 1295 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|glass / thermal.edge.longwave.blackout_screen|glass | glass ↔ blackout_screen | 3/18 | 27 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.blackout_screen / heating.pipe_longwave.blackout_screen | blackout_screen ↔ pipe | 10/18 | 530 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.blackout_screen / heating.pipe_longwave.blackout_screen | pipe ↔ blackout_screen | 9/18 | 792 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|sky / thermal.edge.longwave.blackout_screen|sky | blackout_screen ↔ sky | 18/18 | 1340 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|thermal_screen / thermal.edge.longwave.blackout_screen|thermal_screen | blackout_screen ↔ thermal_screen | 18/18 | 658 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|thermal_screen / thermal.edge.longwave.blackout_screen|thermal_screen | thermal_screen ↔ blackout_screen | 4/18 | 326 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|floor / thermal.edge.longwave.canopy|floor | canopy ↔ floor | 18/18 | 0 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|floor / thermal.edge.longwave.canopy|floor | floor ↔ canopy | 18/18 | 5382 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|glass / thermal.edge.longwave.canopy|glass | canopy ↔ glass | 18/18 | 5382 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.canopy / heating.pipe_longwave.canopy | canopy ↔ pipe | 6/18 | 1707 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.canopy / heating.pipe_longwave.canopy | pipe ↔ canopy | 13/18 | 3675 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|thermal_screen / thermal.edge.longwave.canopy|thermal_screen | canopy ↔ thermal_screen | 18/18 | 1815 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|thermal_screen / thermal.edge.longwave.canopy|thermal_screen | thermal_screen ↔ canopy | 5/18 | 1199 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|glass / thermal.edge.longwave.floor|glass | floor ↔ glass | 18/18 | 5382 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.floor / heating.pipe_longwave.floor | floor ↔ pipe | 7/18 | 2000 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.floor / heating.pipe_longwave.floor | pipe ↔ floor | 12/18 | 3382 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|sky / thermal.edge.longwave.floor|sky | floor ↔ sky | 18/18 | 5400 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|thermal_screen / thermal.edge.longwave.floor|thermal_screen | floor ↔ thermal_screen | 18/18 | 1816 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|thermal_screen / thermal.edge.longwave.floor|thermal_screen | thermal_screen ↔ floor | 5/18 | 1198 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.glass / heating.pipe_longwave.glass | glass ↔ pipe | 4/18 | 400 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.glass / heating.pipe_longwave.glass | pipe ↔ glass | 17/18 | 4982 |
| longwave_radiative | multinode_thermal | thermal.longwave.glass|sky / thermal.edge.longwave.glass|sky | glass ↔ sky | 18/18 | 5400 |
| longwave_radiative | multinode_thermal | thermal.longwave.thermal_screen|glass / thermal.edge.longwave.thermal_screen|glass | glass ↔ thermal_screen | 4/18 | 11 |
| longwave_radiative | multinode_thermal | thermal.longwave.thermal_screen|glass / thermal.edge.longwave.thermal_screen|glass | thermal_screen ↔ glass | 18/18 | 3003 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.sky / heating.pipe_longwave.sky | pipe ↔ sky | 18/18 | 5400 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.thermal_screen / heating.pipe_longwave.thermal_screen | pipe ↔ thermal_screen | 8/18 | 1800 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.thermal_screen / heating.pipe_longwave.thermal_screen | thermal_screen ↔ pipe | 10/18 | 1214 |
| longwave_radiative | multinode_thermal | thermal.longwave.thermal_screen|sky / thermal.edge.longwave.thermal_screen|sky | thermal_screen ↔ sky | 18/18 | 3032 |
| sensible_heat | multinode_thermal | thermal.convection.blackout_screen_air / thermal.edge.convection.blackout_screen_air | blackout_screen ↔ indoor_air | 18/18 | 1322 |
| sensible_heat | multinode_thermal | thermal.convection.blackout_screen_top_air / thermal.edge.convection.blackout_screen_top_air | blackout_screen ↔ top_air | 18/18 | 1322 |
| sensible_heat | multinode_thermal | thermal.convection.canopy_air / thermal.edge.convection.canopy_air | canopy ↔ indoor_air | 18/18 | 5378 |
| sensible_heat | multinode_thermal | thermal.convection.canopy_air / thermal.edge.convection.canopy_air | indoor_air ↔ canopy | 1/18 | 4 |
| sensible_heat | multinode_thermal | thermal.convection.floor_air / thermal.edge.convection.floor_air | floor ↔ indoor_air | 18/18 | 5380 |
| sensible_heat | multinode_thermal | thermal.convection.floor_air / thermal.edge.convection.floor_air | indoor_air ↔ floor | 1/18 | 2 |
| sensible_heat | multinode_thermal | thermal.convection.floor_soil / thermal.edge.convection.floor_soil | floor ↔ soil | 18/18 | 2688 |
| sensible_heat | multinode_thermal | thermal.convection.floor_soil / thermal.edge.convection.floor_soil | soil ↔ floor | 10/18 | 2694 |
| sensible_heat | multinode_thermal | thermal.convection.indoor_air_glass / thermal.edge.convection.indoor_air_glass | glass ↔ indoor_air | 18/18 | 4916 |
| sensible_heat | multinode_thermal | thermal.convection.indoor_air_glass / thermal.edge.convection.indoor_air_glass | indoor_air ↔ glass | 18/18 | 176 |
| sensible_heat | multinode_thermal | thermal.convection.glass_outdoor / thermal.edge.convection.glass_outdoor | glass ↔ outdoor_air | 18/18 | 5400 |
| sensible_heat | multinode_thermal | thermal.convection.top_air_glass / thermal.edge.convection.top_air_glass | glass ↔ top_air | 18/18 | 3011 |
| sensible_heat | multinode_thermal | thermal.convection.top_air_glass / thermal.edge.convection.top_air_glass | top_air ↔ glass | 18/18 | 3 |
| sensible_heat | candidate_hydronic_pipe | heating.hydronic_supply_to_pipe / heating.supply_to_pipe | heating ↔ pipe | 8/18 | 2400 |
| sensible_heat | multinode_thermal | screen.interzone_air_exchange / air_exchange.indoor_top | indoor_air ↔ top_air | 16/18 | 4176 |
| sensible_heat | multinode_thermal | screen.interzone_air_exchange / air_exchange.indoor_top | top_air ↔ indoor_air | 18/18 | 1206 |
| sensible_heat | candidate_hydronic_pipe | heating.pipe_to_air_convection / heating.pipe_to_indoor_air | pipe ↔ indoor_air | 18/18 | 5382 |
| sensible_heat | multinode_thermal | thermal.convection.soil_deep_boundary / thermal.edge.convection.soil_deep_boundary | soil ↔ soil_boundary | 18/18 | 5400 |
| sensible_heat | measured_led_activation_effect | lighting.led_heat_to_indoor_air / lighting.led_heat_to_indoor_air | solar_and_led ↔ indoor_air | 18/18 | 300 |
| sensible_heat | multinode_thermal | thermal.convection.screen_air / thermal.edge.convection.screen_air | thermal_screen ↔ indoor_air | 18/18 | 3014 |
| sensible_heat | multinode_thermal | thermal.convection.screen_top_air / thermal.edge.convection.screen_top_air | thermal_screen ↔ top_air | 18/18 | 3014 |
| sensible_heat | shared_airflow | ventilation.shared_airflow.exchange / air_exchange.outdoor_indoor | top_air ↔ outdoor_air | 18/18 | 5400 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.blackout_screen / solar.shortwave.absorption.nir.blackout_screen | solar_and_led ↔ blackout_screen | 18/18 | 1340 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.blackout_screen / solar.shortwave.absorption.par.blackout_screen | solar_and_led ↔ blackout_screen | 18/18 | 1340 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.canopy / solar.shortwave.absorption.nir.canopy | solar_and_led ↔ canopy | 18/18 | 5400 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.canopy / solar.shortwave.absorption.par.canopy | solar_and_led ↔ canopy | 18/18 | 5400 |
| shortwave_energy | solar_led_absorbed_canopy_ppfd | lighting.led_par_absorption.canopy / led_par_absorption | solar_and_led ↔ canopy | 1/18 | 300 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.floor / solar.shortwave.absorption.nir.floor | solar_and_led ↔ floor | 18/18 | 5400 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.floor / solar.shortwave.absorption.par.floor | solar_and_led ↔ floor | 18/18 | 5400 |
| shortwave_energy | solar_led_absorbed_canopy_ppfd | lighting.led_par_absorption.floor / led_par_absorption | solar_and_led ↔ floor | 1/18 | 300 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.glass / solar.shortwave.absorption.nir.glass | solar_and_led ↔ glass | 18/18 | 5400 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.glass / solar.shortwave.absorption.par.glass | solar_and_led ↔ glass | 18/18 | 5400 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.reflection.aggregate_bands / solar.shortwave.reflection | solar_and_led ↔ sky | 18/18 | 5400 |
| shortwave_energy | solar_led_absorbed_canopy_ppfd | lighting.led_par_reflection.aggregate / led_par_absorption | solar_and_led ↔ sky | 1/18 | 300 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.thermal_screen / solar.shortwave.absorption.nir.thermal_screen | solar_and_led ↔ thermal_screen | 18/18 | 3032 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.thermal_screen / solar.shortwave.absorption.par.thermal_screen | solar_and_led ↔ thermal_screen | 18/18 | 3032 |
| shortwave_photon | measured_global_radiation_partition | radiation.par.photon_flux_to_canopy / solar.par.photon_delivery_to_canopy | solar_and_led ↔ canopy | 18/18 | 5400 |
| shortwave_photon | measured_led_activation_effect | lighting.led_par_photon_delivery / lighting.led_par_photon_delivery | solar_and_led ↔ canopy | 18/18 | 300 |
| water_mass | multinode_thermal | screen.interzone_air_exchange / air_exchange.indoor_top | indoor_air ↔ top_air | 18/18 | 5382 |
| water_mass | multinode_thermal | screen.interzone_air_exchange / air_exchange.indoor_top | top_air ↔ indoor_air | 18/18 | 0 |
| water_mass | candidate_irrigation_supply | irrigation.water_delivery_to_root_zone / root_zone.irrigation_water_delivery | irrigation ↔ root_zone | 18/18 | 0 |
| water_mass | canopy_transpiration | crop.transpiration / crop.transpiration_water_and_latent_heat | root_zone ↔ indoor_air | 18/18 | 5400 |
| water_mass | shared_airflow | ventilation.shared_airflow.exchange / air_exchange.outdoor_indoor | top_air ↔ outdoor_air | 18/18 | 5400 |

## 持续为零的结构边：待解释

未发现该类标记。

## 解读限制

- 缺失边标为 `not_observed_activation_unproven`，不据此判定漏建：现有图没有逐运行保存全部致动器、驱动梯度及使能条件证据。
- 热、水汽、CO₂及辐射交换的端点按无向节点对匹配；符号/方向仍须看有符号通量。空气质量输运保留方向，并要求两条 gross flow 边分别登记。
- 相变水量—潜热配对由既有账本闭合审计承担；本报告是跨运行聚合边覆盖，不重复声称验证相变能量比例。
- 本次场景中的雾化、灌溉及 CO₂施放即使出现零值，也不能证明执行动作响应；隐藏节点仅用于结构候选与敏感性研究。
- 未登记边是对候选规格的审查提示，不是对运行模型的自动判错。

机器结果：`docs/results/agc_b1_expected_edge_spec_audit_20261006_r7_fogging_current_candidate.json`
输入规格：`docs/design/agc_b1_expected_edge_spec_fogging_scenario_v1.json`
输入账本边图：`docs/results/agc_b1_multidomain_edge_graph_20261006_r5_fogging_current_candidate.json`
