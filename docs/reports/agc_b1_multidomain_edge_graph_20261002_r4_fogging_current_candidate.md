# B1 六团队多时段 V2 source→target 通量边图

范围为六队 × 清晨/正午/傍晚共 18 个五分钟候选区间，每区间 300 个一秒子步；雾化情景为 5.0 秒/分钟（大于零时为分析者情景，不是现场实测）。此图从 V2 实际消费的 `FluxLedger` 提取，展示已发出记录的类别、源/目标、单位、组件/机制/物理域及非零频次。它不是预先规定的完整物理网络。

共观察到 90 种不同的结构化通量边，覆盖 18 个运行；模型状态维持 `experimental / hold`。

| 类别 | 组件 | 机制 | 源 → 目标 | 单位 | 域 | 有边运行数 | 非零子步 / 出现子步 | 最大绝对通量 |
|---|---|---|---|---|---|---:|---:|---:|
| air_transport | multinode_thermal | screen.interzone_air_exchange | indoor_air → top_air | kg dry air m-2 s-1 | air_exchange.indoor_top | 18/18 | 5382/5400 | 0.27411 |
| air_transport | shared_airflow | ventilation.shared_airflow.exchange | outdoor_air → top_air | kg dry air m-2 s-1 | air_exchange.outdoor_indoor | 18/18 | 5400/5400 | 0.08072 |
| air_transport | multinode_thermal | screen.interzone_air_exchange | top_air → indoor_air | kg dry air m-2 s-1 | air_exchange.indoor_top | 18/18 | 5382/5400 | 0.27411 |
| air_transport | shared_airflow | ventilation.shared_airflow.exchange | top_air → outdoor_air | kg dry air m-2 s-1 | air_exchange.outdoor_indoor | 18/18 | 5400/5400 | 0.08072 |
| co2_mass | candidate_co2_dosing | co2.injection.delivered_mass | co2_supply → indoor_air | kg CO2 m-2 s-1 | co2.indoor_injection | 18/18 | 2700/5400 | 3.5257e-07 |
| co2_mass | vanthoor_crop_process | crop.net_co2_exchange.vanthoor_ch9 | co2_supply → indoor_air | kg CO2 m-2 s-1 | co2.crop_assimilation_respiration_exchange | 18/18 | 5400/5400 | 7.5356e-08 |
| co2_mass | multinode_thermal | screen.interzone_air_exchange | indoor_air → top_air | kg CO2 m-2 s-1 | air_exchange.indoor_top | 18/18 | 5035/5035 | 4.2439e-06 |
| co2_mass | shared_airflow | ventilation.shared_airflow.exchange | outdoor_air → top_air | kg CO2 m-2 s-1 | air_exchange.outdoor_indoor | 4/18 | 772/772 | 1.8845e-07 |
| co2_mass | multinode_thermal | screen.interzone_air_exchange | top_air → indoor_air | kg CO2 m-2 s-1 | air_exchange.indoor_top | 18/18 | 347/365 | 3.3456e-08 |
| co2_mass | shared_airflow | ventilation.shared_airflow.exchange | top_air → outdoor_air | kg CO2 m-2 s-1 | air_exchange.outdoor_indoor | 17/18 | 4628/4628 | 6.2114e-06 |
| latent_heat | canopy_transpiration | crop.transpiration | canopy → evaporative_cooling | W m-2 | crop.transpiration_water_and_latent_heat | 18/18 | 5400/5400 | 17.089 |
| latent_heat | candidate_fogging_scenario | fogging.water_vapor_evaporation | indoor_air → evaporative_cooling | W m-2 | fogging.air_water_vapor_delivery | 18/18 | 445/445 | 314.42 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|blackout_screen | blackout_screen → canopy | W m-2 | thermal.edge.longwave.canopy|blackout_screen | 10/18 | 667/667 | 0.35283 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|blackout_screen | blackout_screen → floor | W m-2 | thermal.edge.longwave.floor|blackout_screen | 6/18 | 634/634 | 0.31641 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|glass | blackout_screen → glass | W m-2 | thermal.edge.longwave.blackout_screen|glass | 18/18 | 1295/5373 | 0.46432 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.blackout_screen | blackout_screen → pipe | W m-2 | heating.pipe_longwave.blackout_screen | 10/18 | 530/530 | 0.045087 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|sky | blackout_screen → sky | W m-2 | thermal.edge.longwave.blackout_screen|sky | 18/18 | 1340/5400 | 4.651 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|thermal_screen | blackout_screen → thermal_screen | W m-2 | thermal.edge.longwave.blackout_screen|thermal_screen | 18/18 | 658/5074 | 0.039983 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|blackout_screen | canopy → blackout_screen | W m-2 | thermal.edge.longwave.canopy|blackout_screen | 18/18 | 655/4733 | 0.083353 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|floor | canopy → floor | W m-2 | thermal.edge.longwave.canopy|floor | 18/18 | 0/18 | 0 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|glass | canopy → glass | W m-2 | thermal.edge.longwave.canopy|glass | 18/18 | 5382/5400 | 0.25875 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.canopy | canopy → pipe | W m-2 | heating.pipe_longwave.canopy | 6/18 | 1707/1707 | 0.085049 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|thermal_screen | canopy → thermal_screen | W m-2 | thermal.edge.longwave.canopy|thermal_screen | 18/18 | 1815/4201 | 0.1351 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|blackout_screen | floor → blackout_screen | W m-2 | thermal.edge.longwave.floor|blackout_screen | 18/18 | 688/4766 | 0.097339 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|floor | floor → canopy | W m-2 | thermal.edge.longwave.canopy|floor | 18/18 | 5382/5382 | 0.48954 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|glass | floor → glass | W m-2 | thermal.edge.longwave.floor|glass | 18/18 | 5382/5400 | 0.60015 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.floor | floor → pipe | W m-2 | heating.pipe_longwave.floor | 7/18 | 2000/2000 | 0.53259 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|sky | floor → sky | W m-2 | thermal.edge.longwave.floor|sky | 18/18 | 5400/5400 | 10.431 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|thermal_screen | floor → thermal_screen | W m-2 | thermal.edge.longwave.floor|thermal_screen | 18/18 | 1816/4202 | 0.15245 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|glass | glass → blackout_screen | W m-2 | thermal.edge.longwave.blackout_screen|glass | 3/18 | 27/27 | 1.0594e-06 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.glass | glass → pipe | W m-2 | heating.pipe_longwave.glass | 4/18 | 400/400 | 0.0087089 |
| longwave_radiative | multinode_thermal | thermal.longwave.glass|sky | glass → sky | W m-2 | thermal.edge.longwave.glass|sky | 18/18 | 5400/5400 | 9.0006 |
| longwave_radiative | multinode_thermal | thermal.longwave.thermal_screen|glass | glass → thermal_screen | W m-2 | thermal.edge.longwave.thermal_screen|glass | 4/18 | 11/11 | 2.5595e-07 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.blackout_screen | pipe → blackout_screen | W m-2 | heating.pipe_longwave.blackout_screen | 9/18 | 792/792 | 0.0094075 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.canopy | pipe → canopy | W m-2 | heating.pipe_longwave.canopy | 13/18 | 3675/3675 | 0.96532 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.floor | pipe → floor | W m-2 | heating.pipe_longwave.floor | 12/18 | 3382/3382 | 1.4047 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.glass | pipe → glass | W m-2 | heating.pipe_longwave.glass | 17/18 | 4982/4982 | 0.27142 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.sky | pipe → sky | W m-2 | heating.pipe_longwave.sky | 18/18 | 5400/5400 | 0.91077 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.thermal_screen | pipe → thermal_screen | W m-2 | heating.pipe_longwave.thermal_screen | 8/18 | 1800/1800 | 0.14482 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|thermal_screen | thermal_screen → blackout_screen | W m-2 | thermal.edge.longwave.blackout_screen|thermal_screen | 4/18 | 326/326 | 0.002939 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|thermal_screen | thermal_screen → canopy | W m-2 | thermal.edge.longwave.canopy|thermal_screen | 5/18 | 1199/1199 | 0.12421 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|thermal_screen | thermal_screen → floor | W m-2 | thermal.edge.longwave.floor|thermal_screen | 5/18 | 1198/1198 | 0.092664 |
| longwave_radiative | multinode_thermal | thermal.longwave.thermal_screen|glass | thermal_screen → glass | W m-2 | thermal.edge.longwave.thermal_screen|glass | 18/18 | 3003/5389 | 0.30515 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.thermal_screen | thermal_screen → pipe | W m-2 | heating.pipe_longwave.thermal_screen | 10/18 | 1214/1214 | 0.01164 |
| longwave_radiative | multinode_thermal | thermal.longwave.thermal_screen|sky | thermal_screen → sky | W m-2 | thermal.edge.longwave.thermal_screen|sky | 18/18 | 3032/5400 | 6.5242 |
| sensible_heat | multinode_thermal | thermal.convection.blackout_screen_air | blackout_screen → indoor_air | W m-2 | thermal.edge.convection.blackout_screen_air | 18/18 | 1322/5400 | 3.5832 |
| sensible_heat | multinode_thermal | thermal.convection.blackout_screen_top_air | blackout_screen → top_air | W m-2 | thermal.edge.convection.blackout_screen_top_air | 18/18 | 1322/5400 | 2.8027 |
| sensible_heat | multinode_thermal | thermal.convection.canopy_air | canopy → indoor_air | W m-2 | thermal.edge.convection.canopy_air | 18/18 | 5378/5396 | 18.934 |
| sensible_heat | multinode_thermal | thermal.convection.floor_air | floor → indoor_air | W m-2 | thermal.edge.convection.floor_air | 18/18 | 5380/5398 | 40.756 |
| sensible_heat | multinode_thermal | thermal.convection.floor_soil | floor → soil | W m-2 | thermal.edge.convection.floor_soil | 18/18 | 2688/2706 | 4.2497 |
| sensible_heat | multinode_thermal | thermal.convection.indoor_air_glass | glass → indoor_air | W m-2 | thermal.edge.convection.indoor_air_glass | 18/18 | 4916/4916 | 27.45 |
| sensible_heat | multinode_thermal | thermal.convection.glass_outdoor | glass → outdoor_air | W m-2 | thermal.edge.convection.glass_outdoor | 18/18 | 5400/5400 | 92.8 |
| sensible_heat | multinode_thermal | thermal.convection.top_air_glass | glass → top_air | W m-2 | thermal.edge.convection.top_air_glass | 18/18 | 3011/3011 | 9.1604 |
| sensible_heat | candidate_hydronic_pipe | heating.hydronic_supply_to_pipe | heating → pipe | W m-2 | heating.supply_to_pipe | 8/18 | 2400/2400 | 866.36 |
| sensible_heat | multinode_thermal | thermal.convection.canopy_air | indoor_air → canopy | W m-2 | thermal.edge.convection.canopy_air | 1/18 | 4/4 | 0.043859 |
| sensible_heat | multinode_thermal | thermal.convection.floor_air | indoor_air → floor | W m-2 | thermal.edge.convection.floor_air | 1/18 | 2/2 | 0.02476 |
| sensible_heat | multinode_thermal | thermal.convection.indoor_air_glass | indoor_air → glass | W m-2 | thermal.edge.convection.indoor_air_glass | 18/18 | 176/484 | 0.13447 |
| sensible_heat | multinode_thermal | screen.interzone_air_exchange | indoor_air → top_air | W m-2 | air_exchange.indoor_top | 16/18 | 4176/4176 | 348.36 |
| sensible_heat | candidate_hydronic_pipe | heating.pipe_to_air_convection | pipe → indoor_air | W m-2 | heating.pipe_to_indoor_air | 18/18 | 5382/5382 | 18.277 |
| sensible_heat | multinode_thermal | thermal.convection.floor_soil | soil → floor | W m-2 | thermal.edge.convection.floor_soil | 10/18 | 2694/2694 | 0.23168 |
| sensible_heat | multinode_thermal | thermal.convection.soil_deep_boundary | soil → soil_boundary | W m-2 | thermal.edge.convection.soil_deep_boundary | 18/18 | 5400/5400 | 1.0402 |
| sensible_heat | measured_led_activation_effect | lighting.led_heat_to_indoor_air | solar_and_led → indoor_air | W m-2 | lighting.led_heat_to_indoor_air | 18/18 | 300/5400 | 35 |
| sensible_heat | multinode_thermal | thermal.convection.screen_air | thermal_screen → indoor_air | W m-2 | thermal.edge.convection.screen_air | 18/18 | 3014/5400 | 5.716 |
| sensible_heat | multinode_thermal | thermal.convection.screen_top_air | thermal_screen → top_air | W m-2 | thermal.edge.convection.screen_top_air | 18/18 | 3014/5400 | 3.878 |
| sensible_heat | multinode_thermal | thermal.convection.top_air_glass | top_air → glass | W m-2 | thermal.edge.convection.top_air_glass | 18/18 | 3/2389 | 0.001441 |
| sensible_heat | multinode_thermal | screen.interzone_air_exchange | top_air → indoor_air | W m-2 | air_exchange.indoor_top | 18/18 | 1206/1224 | 26.224 |
| sensible_heat | shared_airflow | ventilation.shared_airflow.exchange | top_air → outdoor_air | W m-2 | air_exchange.outdoor_indoor | 18/18 | 5400/5400 | 559.57 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.blackout_screen | solar_and_led → blackout_screen | W m-2 | solar.shortwave.absorption.nir.blackout_screen | 18/18 | 1340/1340 | 10.795 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.blackout_screen | solar_and_led → blackout_screen | W m-2 | solar.shortwave.absorption.par.blackout_screen | 18/18 | 1340/1340 | 9.3679 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.canopy | solar_and_led → canopy | W m-2 | solar.shortwave.absorption.nir.canopy | 18/18 | 5400/5400 | 15.333 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.canopy | solar_and_led → canopy | W m-2 | solar.shortwave.absorption.par.canopy | 18/18 | 5400/5400 | 11.449 |
| shortwave_energy | solar_led_absorbed_canopy_ppfd | lighting.led_par_absorption.canopy | solar_and_led → canopy | W m-2 | led_par_absorption | 1/18 | 300/300 | 1.048 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.floor | solar_and_led → floor | W m-2 | solar.shortwave.absorption.nir.floor | 18/18 | 5400/5400 | 140.4 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.floor | solar_and_led → floor | W m-2 | solar.shortwave.absorption.par.floor | 18/18 | 5400/5400 | 119.48 |
| shortwave_energy | solar_led_absorbed_canopy_ppfd | lighting.led_par_absorption.floor | solar_and_led → floor | W m-2 | led_par_absorption | 1/18 | 300/300 | 10.938 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.glass | solar_and_led → glass | W m-2 | solar.shortwave.absorption.nir.glass | 18/18 | 5400/5400 | 63.58 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.glass | solar_and_led → glass | W m-2 | solar.shortwave.absorption.par.glass | 18/18 | 5400/5400 | 26.01 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.reflection.aggregate_bands | solar_and_led → sky | W m-2 | solar.shortwave.reflection | 18/18 | 5400/5400 | 202 |
| shortwave_energy | solar_led_absorbed_canopy_ppfd | lighting.led_par_reflection.aggregate | solar_and_led → sky | W m-2 | led_par_absorption | 1/18 | 300/300 | 4.6875 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.thermal_screen | solar_and_led → thermal_screen | W m-2 | solar.shortwave.absorption.nir.thermal_screen | 18/18 | 3032/3032 | 8.166 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.thermal_screen | solar_and_led → thermal_screen | W m-2 | solar.shortwave.absorption.par.thermal_screen | 18/18 | 3032/3032 | 5.8461 |
| shortwave_photon | measured_global_radiation_partition | radiation.par.photon_flux_to_canopy | solar_and_led → canopy | umol photon m-2 s-1 | solar.par.photon_delivery_to_canopy | 18/18 | 5400/5400 | 65.403 |
| shortwave_photon | measured_led_activation_effect | lighting.led_par_photon_delivery | solar_and_led → canopy | umol photon m-2 s-1 | lighting.led_par_photon_delivery | 18/18 | 300/5400 | 90 |
| water_mass | candidate_fogging_scenario | fogging.un_evaporated_liquid_drainage | fogging → drainage | kg water m-2 s-1 | fogging.un_evaporated_liquid_outflow | 18/18 | 450/450 | 0.00018333 |
| water_mass | candidate_fogging_scenario | fogging.water_vapor_evaporation | fogging → indoor_air | kg water m-2 s-1 | fogging.air_water_vapor_delivery | 18/18 | 445/445 | 0.00012833 |
| water_mass | multinode_thermal | screen.interzone_air_exchange | indoor_air → top_air | kg water m-2 s-1 | air_exchange.indoor_top | 18/18 | 5382/5382 | 0.00030621 |
| water_mass | candidate_irrigation_supply | irrigation.water_delivery_to_root_zone | irrigation → root_zone | kg water m-2 s-1 | root_zone.irrigation_water_delivery | 18/18 | 0/5400 | 0 |
| water_mass | canopy_transpiration | crop.transpiration | root_zone → indoor_air | kg water m-2 s-1 | crop.transpiration_water_and_latent_heat | 18/18 | 5400/5400 | 6.9751e-06 |
| water_mass | multinode_thermal | screen.interzone_air_exchange | top_air → indoor_air | kg water m-2 s-1 | air_exchange.indoor_top | 18/18 | 0/18 | 0 |
| water_mass | shared_airflow | ventilation.shared_airflow.exchange | top_air → outdoor_air | kg water m-2 s-1 | air_exchange.outdoor_indoor | 18/18 | 5400/5400 | 0.00041484 |

## 类别覆盖概览

| 类别 | 已观察不同边数 | 组件数 | 源/目标类型 |
|---|---:|---:|---|
| air_transport | 4 | 2 | boundary_to_internal, internal_internal, internal_to_boundary |
| co2_mass | 6 | 4 | boundary_to_internal, internal_internal, internal_to_boundary |
| latent_heat | 2 | 2 | internal_to_boundary |
| longwave_radiative | 33 | 2 | internal_internal, internal_to_boundary |
| sensible_heat | 22 | 4 | boundary_to_internal, internal_internal, internal_to_boundary |
| shortwave_energy | 14 | 2 | boundary_boundary_or_unknown, boundary_to_internal |
| shortwave_photon | 2 | 2 | boundary_to_internal |
| water_mass | 7 | 5 | boundary_boundary_or_unknown, boundary_to_internal, internal_internal, internal_to_boundary |

## 审计边界

源码清单逐项哈希本地 `greenhouse_digital_twin` 全部 Python 运行包，以及本次实验/规格/数据 manifest 输入；不再仅哈希求解器和编排文件而遗漏活动物理组件。
本次绑定的 independent expected-edge 规格为 `docs/design/agc_b1_expected_edge_spec_v1.json`，SHA-256 `4b33b4980d2cb3b6f65442c58e267943dc47f5be9b3d3576ac311f31dfff500a`。

图中的 `run_presence` 与非零频次证明的是这些运行实际发出了什么边，不证明没有漏边。要将本图升级为完整性测试，还需另立独立的 expected-edge specification，逐配置声明哪些边必需、条件必需、允许关闭或未知，再把它与实测图做差集；不能把当前模型自己的组件声明当作唯一真值。

数值是各独立运行的通量率范围摘要，不跨团队求和解释为温室总能量。隐藏状态与设备几何仍采用候选先验；结果不是预测性能或参数校准证据。

机器结果：[`agc_b1_multidomain_edge_graph_20261002_r4_fogging_current_candidate.json`](../results/agc_b1_multidomain_edge_graph_20261002_r4_fogging_current_candidate.json)
