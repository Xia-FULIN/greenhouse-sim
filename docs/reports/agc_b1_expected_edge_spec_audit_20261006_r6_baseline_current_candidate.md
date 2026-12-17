# B1 候选预期边清单与实测账本对照

本报告把独立编写的候选结构契约与六团队、三个时段的 V2 实际 FluxLedger 边图逐项对照。该规格借鉴 GreenLight 与 Greenhouses Modelica Library 的拓扑/方程组织，但不代表 AGC 已确认的真实几何或系数。

共 65 条展开契约；18 个运行、90 种实际边。状态汇总：非零观察 61，仅零值 1，未观察且激活未证 3。模型仍为 `experimental / hold`。

| 契约 | 类别 | 机制 / 域 | 端点 | 状态 | 运行覆盖 | 非零子步 |
|---|---|---|---|---|---:|---:|
| shared_roof_ventilation | air_transport | ventilation.shared_airflow.exchange / air_exchange.outdoor_indoor | outdoor_air ↔ top_air | observed_nonzero | 18/18 | 5400 |
| shared_roof_ventilation | air_transport | ventilation.shared_airflow.exchange / air_exchange.outdoor_indoor | top_air ↔ outdoor_air | observed_nonzero | 18/18 | 5400 |
| shared_roof_ventilation | sensible_heat | ventilation.shared_airflow.exchange / air_exchange.outdoor_indoor | outdoor_air ↔ top_air | observed_nonzero | 18/18 | 5400 |
| shared_roof_ventilation | water_mass | ventilation.shared_airflow.exchange / air_exchange.outdoor_indoor | outdoor_air ↔ top_air | observed_nonzero | 18/18 | 5400 |
| shared_roof_ventilation | co2_mass | ventilation.shared_airflow.exchange / air_exchange.outdoor_indoor | outdoor_air ↔ top_air | observed_nonzero | 18/18 | 5400 |
| screen_interzone_exchange | air_transport | screen.interzone_air_exchange / air_exchange.indoor_top | indoor_air ↔ top_air | observed_nonzero | 18/18 | 5382 |
| screen_interzone_exchange | air_transport | screen.interzone_air_exchange / air_exchange.indoor_top | top_air ↔ indoor_air | observed_nonzero | 18/18 | 5382 |
| screen_interzone_exchange | sensible_heat | screen.interzone_air_exchange / air_exchange.indoor_top | indoor_air ↔ top_air | observed_nonzero | 18/18 | 5382 |
| screen_interzone_exchange | water_mass | screen.interzone_air_exchange / air_exchange.indoor_top | indoor_air ↔ top_air | observed_nonzero | 18/18 | 5382 |
| screen_interzone_exchange | co2_mass | screen.interzone_air_exchange / air_exchange.indoor_top | indoor_air ↔ top_air | observed_nonzero | 18/18 | 5382 |
| multinode_free_convection | sensible_heat | thermal.convection.top_air_glass / thermal.edge.convection.top_air_glass | top_air ↔ glass | observed_nonzero | 18/18 | 3014 |
| multinode_free_convection | sensible_heat | thermal.convection.indoor_air_glass / thermal.edge.convection.indoor_air_glass | indoor_air ↔ glass | observed_nonzero | 18/18 | 5092 |
| multinode_free_convection | sensible_heat | thermal.convection.canopy_air / thermal.edge.convection.canopy_air | canopy ↔ indoor_air | observed_nonzero | 18/18 | 5382 |
| multinode_free_convection | sensible_heat | thermal.convection.floor_air / thermal.edge.convection.floor_air | floor ↔ indoor_air | observed_nonzero | 18/18 | 5382 |
| multinode_free_convection | sensible_heat | thermal.convection.floor_soil / thermal.edge.convection.floor_soil | floor ↔ soil | observed_nonzero | 18/18 | 5382 |
| multinode_free_convection | sensible_heat | thermal.convection.soil_deep_boundary / thermal.edge.convection.soil_deep_boundary | soil ↔ soil_boundary | observed_nonzero | 18/18 | 5400 |
| multinode_free_convection | sensible_heat | thermal.convection.screen_air / thermal.edge.convection.screen_air | thermal_screen ↔ indoor_air | observed_nonzero | 18/18 | 3014 |
| multinode_free_convection | sensible_heat | thermal.convection.screen_top_air / thermal.edge.convection.screen_top_air | thermal_screen ↔ top_air | observed_nonzero | 18/18 | 3014 |
| multinode_free_convection | sensible_heat | thermal.convection.blackout_screen_air / thermal.edge.convection.blackout_screen_air | blackout_screen ↔ indoor_air | observed_nonzero | 18/18 | 1322 |
| multinode_free_convection | sensible_heat | thermal.convection.blackout_screen_top_air / thermal.edge.convection.blackout_screen_top_air | blackout_screen ↔ top_air | observed_nonzero | 18/18 | 1322 |
| multinode_free_convection | sensible_heat | thermal.convection.glass_outdoor / thermal.edge.convection.glass_outdoor | glass ↔ outdoor_air | observed_nonzero | 18/18 | 5400 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.canopy|glass / thermal.edge.longwave.canopy|glass | canopy ↔ glass | observed_nonzero | 18/18 | 5382 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.canopy|thermal_screen / thermal.edge.longwave.canopy|thermal_screen | canopy ↔ thermal_screen | observed_nonzero | 18/18 | 3014 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.canopy|floor / thermal.edge.longwave.canopy|floor | canopy ↔ floor | observed_nonzero | 18/18 | 5382 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.floor|glass / thermal.edge.longwave.floor|glass | floor ↔ glass | observed_nonzero | 18/18 | 5382 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.floor|thermal_screen / thermal.edge.longwave.floor|thermal_screen | floor ↔ thermal_screen | observed_nonzero | 18/18 | 3014 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.thermal_screen|glass / thermal.edge.longwave.thermal_screen|glass | thermal_screen ↔ glass | observed_nonzero | 18/18 | 3014 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.glass|sky / thermal.edge.longwave.glass|sky | glass ↔ sky | observed_nonzero | 18/18 | 5400 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.floor|sky / thermal.edge.longwave.floor|sky | floor ↔ sky | observed_nonzero | 18/18 | 5400 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.thermal_screen|sky / thermal.edge.longwave.thermal_screen|sky | thermal_screen ↔ sky | observed_nonzero | 18/18 | 3032 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.canopy|blackout_screen / thermal.edge.longwave.canopy|blackout_screen | canopy ↔ blackout_screen | observed_nonzero | 18/18 | 1322 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.floor|blackout_screen / thermal.edge.longwave.floor|blackout_screen | floor ↔ blackout_screen | observed_nonzero | 18/18 | 1322 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.blackout_screen|glass / thermal.edge.longwave.blackout_screen|glass | blackout_screen ↔ glass | observed_nonzero | 18/18 | 1322 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.blackout_screen|thermal_screen / thermal.edge.longwave.blackout_screen|thermal_screen | blackout_screen ↔ thermal_screen | observed_nonzero | 18/18 | 984 |
| multinode_longwave_network | longwave_radiative | thermal.longwave.blackout_screen|sky / thermal.edge.longwave.blackout_screen|sky | blackout_screen ↔ sky | observed_nonzero | 18/18 | 1340 |
| hydronic_pipe_heat_network | sensible_heat | heating.hydronic_supply_to_pipe / heating.supply_to_pipe | heating ↔ pipe | observed_nonzero | 8/18 | 2400 |
| hydronic_pipe_heat_network | sensible_heat | heating.pipe_to_air_convection / heating.pipe_to_indoor_air | pipe ↔ indoor_air | observed_nonzero | 18/18 | 5382 |
| hydronic_pipe_heat_network | longwave_radiative | heating.pipe_longwave.canopy / heating.pipe_longwave.canopy | pipe ↔ canopy | observed_nonzero | 18/18 | 5382 |
| hydronic_pipe_heat_network | longwave_radiative | heating.pipe_longwave.floor / heating.pipe_longwave.floor | pipe ↔ floor | observed_nonzero | 18/18 | 5382 |
| hydronic_pipe_heat_network | longwave_radiative | heating.pipe_longwave.glass / heating.pipe_longwave.glass | pipe ↔ glass | observed_nonzero | 18/18 | 5382 |
| hydronic_pipe_heat_network | longwave_radiative | heating.pipe_longwave.thermal_screen / heating.pipe_longwave.thermal_screen | pipe ↔ thermal_screen | observed_nonzero | 18/18 | 3014 |
| hydronic_pipe_heat_network | longwave_radiative | heating.pipe_longwave.blackout_screen / heating.pipe_longwave.blackout_screen | pipe ↔ blackout_screen | observed_nonzero | 18/18 | 1322 |
| hydronic_pipe_heat_network | longwave_radiative | heating.pipe_longwave.sky / heating.pipe_longwave.sky | pipe ↔ sky | observed_nonzero | 18/18 | 5400 |
| shortwave_energy_partition | shortwave_energy | radiation.shortwave.absorption.par.glass / solar.shortwave.absorption.par.glass | solar_and_led ↔ glass | observed_nonzero | 18/18 | 5400 |
| shortwave_energy_partition | shortwave_energy | radiation.shortwave.absorption.par.thermal_screen / solar.shortwave.absorption.par.thermal_screen | solar_and_led ↔ thermal_screen | observed_nonzero | 18/18 | 3032 |
| shortwave_energy_partition | shortwave_energy | radiation.shortwave.absorption.par.blackout_screen / solar.shortwave.absorption.par.blackout_screen | solar_and_led ↔ blackout_screen | observed_nonzero | 18/18 | 1340 |
| shortwave_energy_partition | shortwave_energy | radiation.shortwave.absorption.par.canopy / solar.shortwave.absorption.par.canopy | solar_and_led ↔ canopy | observed_nonzero | 18/18 | 5400 |
| shortwave_energy_partition | shortwave_energy | radiation.shortwave.absorption.par.floor / solar.shortwave.absorption.par.floor | solar_and_led ↔ floor | observed_nonzero | 18/18 | 5400 |
| shortwave_energy_partition | shortwave_energy | radiation.shortwave.absorption.nir.glass / solar.shortwave.absorption.nir.glass | solar_and_led ↔ glass | observed_nonzero | 18/18 | 5400 |
| shortwave_energy_partition | shortwave_energy | radiation.shortwave.absorption.nir.thermal_screen / solar.shortwave.absorption.nir.thermal_screen | solar_and_led ↔ thermal_screen | observed_nonzero | 18/18 | 3032 |
| shortwave_energy_partition | shortwave_energy | radiation.shortwave.absorption.nir.blackout_screen / solar.shortwave.absorption.nir.blackout_screen | solar_and_led ↔ blackout_screen | observed_nonzero | 18/18 | 1340 |
| shortwave_energy_partition | shortwave_energy | radiation.shortwave.absorption.nir.canopy / solar.shortwave.absorption.nir.canopy | solar_and_led ↔ canopy | observed_nonzero | 18/18 | 5400 |
| shortwave_energy_partition | shortwave_energy | radiation.shortwave.absorption.nir.floor / solar.shortwave.absorption.nir.floor | solar_and_led ↔ floor | observed_nonzero | 18/18 | 5400 |
| shortwave_reflection | shortwave_energy | radiation.shortwave.reflection.aggregate_bands / solar.shortwave.reflection | solar_and_led ↔ sky | observed_nonzero | 18/18 | 5400 |
| par_photon_assignment | shortwave_photon | radiation.par.photon_flux_to_canopy / solar.par.photon_delivery_to_canopy | solar_and_led ↔ canopy | observed_nonzero | 18/18 | 5400 |
| led_effects | shortwave_photon | lighting.led_par_photon_delivery / lighting.led_par_photon_delivery | solar_and_led ↔ canopy | observed_nonzero | 18/18 | 300 |
| led_effects | sensible_heat | lighting.led_heat_to_indoor_air / lighting.led_heat_to_indoor_air | solar_and_led ↔ indoor_air | observed_nonzero | 18/18 | 300 |
| canopy_transpiration | water_mass | crop.transpiration / crop.transpiration_water_and_latent_heat | root_zone ↔ indoor_air | observed_nonzero | 18/18 | 5400 |
| canopy_transpiration | latent_heat | crop.transpiration / crop.transpiration_water_and_latent_heat | canopy ↔ evaporative_cooling | observed_nonzero | 18/18 | 5400 |
| crop_net_co2_exchange | co2_mass | crop.net_co2_exchange.vanthoor_ch9 / co2.crop_assimilation_respiration_exchange | indoor_air ↔ co2_supply | observed_nonzero | 18/18 | 5400 |
| co2_injection | co2_mass | co2.injection.delivered_mass / co2.indoor_injection | co2_supply ↔ indoor_air | observed_nonzero | 18/18 | 2700 |
| irrigation_to_root_zone | water_mass | irrigation.water_delivery_to_root_zone / root_zone.irrigation_water_delivery | irrigation ↔ root_zone | observed_zero_only | 18/18 | 0 |
| fogging_water_and_evaporation | water_mass | fogging.water_vapor_evaporation / fogging.air_water_vapor_delivery | fogging ↔ indoor_air | not_observed_activation_unproven | 0/18 | 0 |
| fogging_water_and_evaporation | water_mass | fogging.un_evaporated_liquid_drainage / fogging.un_evaporated_liquid_outflow | fogging ↔ drainage | not_observed_activation_unproven | 0/18 | 0 |
| fogging_water_and_evaporation | latent_heat | fogging.water_vapor_evaporation / fogging.air_water_vapor_delivery | indoor_air ↔ evaporative_cooling | not_observed_activation_unproven | 0/18 | 0 |

## 已观察但未登记的边

以下边未登记在本候选配置规格中；这只是规格覆盖审查项，不自动判为模型错误：

| 类别 | 组件 | 机制 / 域 | 端点 | 运行覆盖 | 非零子步 |
|---|---|---|---|---:|---:|
| shortwave_energy | solar_led_absorbed_canopy_ppfd | lighting.led_par_absorption.canopy / led_par_absorption | solar_and_led ↔ canopy | 1/18 | 300 |
| shortwave_energy | solar_led_absorbed_canopy_ppfd | lighting.led_par_absorption.floor / led_par_absorption | solar_and_led ↔ floor | 1/18 | 300 |
| shortwave_energy | solar_led_absorbed_canopy_ppfd | lighting.led_par_reflection.aggregate / led_par_absorption | solar_and_led ↔ sky | 1/18 | 300 |

## 持续为零的结构边：待解释

未发现该类标记。

## 解读限制

- 缺失边标为 `not_observed_activation_unproven`，不据此判定漏建：现有图没有逐运行保存全部致动器、驱动梯度及使能条件证据。
- 热、水汽、CO₂及辐射交换的端点按无向节点对匹配；符号/方向仍须看有符号通量。空气质量输运保留方向，并要求两条 gross flow 边分别登记。
- 相变水量—潜热配对由既有账本闭合审计承担；本报告是跨运行聚合边覆盖，不重复声称验证相变能量比例。
- 本次场景中的雾化、灌溉及 CO₂施放即使出现零值，也不能证明执行动作响应；隐藏节点仅用于结构候选与敏感性研究。
- 未登记边是对候选规格的审查提示，不是对运行模型的自动判错。

机器结果：`docs/results/agc_b1_expected_edge_spec_audit_20261006_r6_baseline_current_candidate.json`
输入规格：`docs/design/agc_b1_expected_edge_spec_v1.json`
输入账本边图：`docs/results/agc_b1_multidomain_edge_graph_20261006_r7_baseline_current_candidate.json`
