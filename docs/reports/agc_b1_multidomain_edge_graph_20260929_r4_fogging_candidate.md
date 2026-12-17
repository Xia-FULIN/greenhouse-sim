# B1 六团队多时段 V2 source→target 通量边图

范围为六队 × 清晨/正午/傍晚共 18 个五分钟候选区间，每区间 300 个一秒子步；雾化情景为 5.0 秒/分钟（大于零时为分析者情景，不是现场实测）。此图从 V2 实际消费的 `FluxLedger` 提取，展示已发出记录的类别、源/目标、单位、组件/机制/物理域及非零频次。它不是预先规定的完整物理网络。

共观察到 87 种不同的结构化通量边，覆盖 18 个运行；模型状态维持 `experimental / hold`。

| 类别 | 组件 | 机制 | 源 → 目标 | 单位 | 域 | 有边运行数 | 非零子步 / 出现子步 | 最大绝对通量 |
|---|---|---|---|---|---|---:|---:|---:|
| air_transport | multinode_thermal | screen.interzone_air_exchange | indoor_air → top_air | kg dry air m-2 s-1 | air_exchange.indoor_top | 18/18 | 5382/5400 | 0.27405 |
| air_transport | shared_airflow | ventilation.shared_airflow.exchange | outdoor_air → top_air | kg dry air m-2 s-1 | air_exchange.outdoor_indoor | 18/18 | 5400/5400 | 0.06382 |
| air_transport | multinode_thermal | screen.interzone_air_exchange | top_air → indoor_air | kg dry air m-2 s-1 | air_exchange.indoor_top | 18/18 | 5382/5400 | 0.27405 |
| air_transport | shared_airflow | ventilation.shared_airflow.exchange | top_air → outdoor_air | kg dry air m-2 s-1 | air_exchange.outdoor_indoor | 18/18 | 5400/5400 | 0.06382 |
| co2_mass | candidate_co2_dosing | co2.injection.delivered_mass | co2_supply → indoor_air | kg CO2 m-2 s-1 | co2.indoor_injection | 18/18 | 0/5400 | 0 |
| co2_mass | vanthoor_crop_process | crop.net_co2_exchange.vanthoor_ch9 | co2_supply → indoor_air | kg CO2 m-2 s-1 | co2.crop_assimilation_respiration_exchange | 18/18 | 5400/5400 | 7.5356e-08 |
| co2_mass | multinode_thermal | screen.interzone_air_exchange | indoor_air → top_air | kg CO2 m-2 s-1 | air_exchange.indoor_top | 14/18 | 4186/4186 | 4.2192e-06 |
| co2_mass | shared_airflow | ventilation.shared_airflow.exchange | outdoor_air → top_air | kg CO2 m-2 s-1 | air_exchange.outdoor_indoor | 4/18 | 1200/1200 | 1.8904e-07 |
| co2_mass | multinode_thermal | screen.interzone_air_exchange | top_air → indoor_air | kg CO2 m-2 s-1 | air_exchange.indoor_top | 18/18 | 1196/1214 | 9.051e-08 |
| co2_mass | shared_airflow | ventilation.shared_airflow.exchange | top_air → outdoor_air | kg CO2 m-2 s-1 | air_exchange.outdoor_indoor | 14/18 | 4200/4200 | 6.2058e-06 |
| latent_heat | canopy_transpiration | crop.transpiration | canopy → evaporative_cooling | W m-2 | crop.transpiration_water_and_latent_heat | 18/18 | 5400/5400 | 16.864 |
| latent_heat | candidate_fogging_scenario | fogging.water_vapor_evaporation | indoor_air → evaporative_cooling | W m-2 | fogging.air_water_vapor_delivery | 18/18 | 445/445 | 314.42 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|blackout_screen | blackout_screen → canopy | W m-2 | thermal.edge.longwave.canopy|blackout_screen | 10/18 | 667/667 | 0.35287 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|blackout_screen | blackout_screen → floor | W m-2 | thermal.edge.longwave.floor|blackout_screen | 6/18 | 634/634 | 0.31575 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|glass | blackout_screen → glass | W m-2 | thermal.edge.longwave.blackout_screen|glass | 18/18 | 1295/5373 | 0.46369 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.blackout_screen | blackout_screen → pipe | W m-2 | heating.pipe_longwave.blackout_screen | 16/18 | 724/724 | 0.079291 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|sky | blackout_screen → sky | W m-2 | thermal.edge.longwave.blackout_screen|sky | 18/18 | 1340/5400 | 4.6507 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|thermal_screen | blackout_screen → thermal_screen | W m-2 | thermal.edge.longwave.blackout_screen|thermal_screen | 18/18 | 658/5074 | 0.039983 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|blackout_screen | canopy → blackout_screen | W m-2 | thermal.edge.longwave.canopy|blackout_screen | 18/18 | 655/4733 | 0.094749 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|floor | canopy → floor | W m-2 | thermal.edge.longwave.canopy|floor | 18/18 | 0/18 | 0 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|glass | canopy → glass | W m-2 | thermal.edge.longwave.canopy|glass | 18/18 | 5382/5400 | 0.26477 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.canopy | canopy → pipe | W m-2 | heating.pipe_longwave.canopy | 7/18 | 1735/1735 | 0.10798 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|thermal_screen | canopy → thermal_screen | W m-2 | thermal.edge.longwave.canopy|thermal_screen | 18/18 | 1815/4201 | 0.1351 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|blackout_screen | floor → blackout_screen | W m-2 | thermal.edge.longwave.floor|blackout_screen | 18/18 | 688/4766 | 0.10918 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|floor | floor → canopy | W m-2 | thermal.edge.longwave.canopy|floor | 18/18 | 5382/5382 | 0.47996 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|glass | floor → glass | W m-2 | thermal.edge.longwave.floor|glass | 18/18 | 5382/5400 | 0.59623 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.floor | floor → pipe | W m-2 | heating.pipe_longwave.floor | 12/18 | 2809/2809 | 0.53625 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|sky | floor → sky | W m-2 | thermal.edge.longwave.floor|sky | 18/18 | 5400/5400 | 10.432 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|thermal_screen | floor → thermal_screen | W m-2 | thermal.edge.longwave.floor|thermal_screen | 18/18 | 1816/4202 | 0.15245 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|glass | glass → blackout_screen | W m-2 | thermal.edge.longwave.blackout_screen|glass | 3/18 | 27/27 | 1.0595e-06 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.glass | glass → pipe | W m-2 | heating.pipe_longwave.glass | 4/18 | 400/400 | 0.0091674 |
| longwave_radiative | multinode_thermal | thermal.longwave.glass|sky | glass → sky | W m-2 | thermal.edge.longwave.glass|sky | 18/18 | 5400/5400 | 9.0006 |
| longwave_radiative | multinode_thermal | thermal.longwave.thermal_screen|glass | glass → thermal_screen | W m-2 | thermal.edge.longwave.thermal_screen|glass | 4/18 | 11/11 | 2.5595e-07 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.blackout_screen | pipe → blackout_screen | W m-2 | heating.pipe_longwave.blackout_screen | 2/18 | 598/598 | 0.010421 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.canopy | pipe → canopy | W m-2 | heating.pipe_longwave.canopy | 13/18 | 3647/3647 | 0.070734 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.floor | pipe → floor | W m-2 | heating.pipe_longwave.floor | 10/18 | 2573/2573 | 0.025323 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.glass | pipe → glass | W m-2 | heating.pipe_longwave.glass | 17/18 | 4982/4982 | 0.094122 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.sky | pipe → sky | W m-2 | heating.pipe_longwave.sky | 18/18 | 5400/5400 | 0.91077 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.thermal_screen | pipe → thermal_screen | W m-2 | heating.pipe_longwave.thermal_screen | 6/18 | 1794/1794 | 0.038592 |
| longwave_radiative | multinode_thermal | thermal.longwave.blackout_screen|thermal_screen | thermal_screen → blackout_screen | W m-2 | thermal.edge.longwave.blackout_screen|thermal_screen | 4/18 | 326/326 | 0.0025964 |
| longwave_radiative | multinode_thermal | thermal.longwave.canopy|thermal_screen | thermal_screen → canopy | W m-2 | thermal.edge.longwave.canopy|thermal_screen | 5/18 | 1199/1199 | 0.13482 |
| longwave_radiative | multinode_thermal | thermal.longwave.floor|thermal_screen | thermal_screen → floor | W m-2 | thermal.edge.longwave.floor|thermal_screen | 5/18 | 1198/1198 | 0.10679 |
| longwave_radiative | multinode_thermal | thermal.longwave.thermal_screen|glass | thermal_screen → glass | W m-2 | thermal.edge.longwave.thermal_screen|glass | 18/18 | 3003/5389 | 0.30552 |
| longwave_radiative | candidate_hydronic_pipe | heating.pipe_longwave.thermal_screen | thermal_screen → pipe | W m-2 | heating.pipe_longwave.thermal_screen | 12/18 | 1220/1220 | 0.029027 |
| longwave_radiative | multinode_thermal | thermal.longwave.thermal_screen|sky | thermal_screen → sky | W m-2 | thermal.edge.longwave.thermal_screen|sky | 18/18 | 3032/5400 | 6.5242 |
| sensible_heat | multinode_thermal | thermal.convection.blackout_screen_air | blackout_screen → indoor_air | W m-2 | thermal.edge.convection.blackout_screen_air | 18/18 | 1322/5400 | 3.5997 |
| sensible_heat | multinode_thermal | thermal.convection.blackout_screen_top_air | blackout_screen → top_air | W m-2 | thermal.edge.convection.blackout_screen_top_air | 18/18 | 1322/5400 | 2.8116 |
| sensible_heat | multinode_thermal | thermal.convection.canopy_air | canopy → indoor_air | W m-2 | thermal.edge.convection.canopy_air | 18/18 | 5375/5393 | 18.043 |
| sensible_heat | multinode_thermal | thermal.convection.floor_air | floor → indoor_air | W m-2 | thermal.edge.convection.floor_air | 18/18 | 5377/5395 | 38.922 |
| sensible_heat | multinode_thermal | thermal.convection.floor_soil | floor → soil | W m-2 | thermal.edge.convection.floor_soil | 18/18 | 2698/2716 | 4.3011 |
| sensible_heat | multinode_thermal | thermal.convection.indoor_air_glass | glass → indoor_air | W m-2 | thermal.edge.convection.indoor_air_glass | 18/18 | 4906/4906 | 26.093 |
| sensible_heat | multinode_thermal | thermal.convection.glass_outdoor | glass → outdoor_air | W m-2 | thermal.edge.convection.glass_outdoor | 18/18 | 5400/5400 | 92.8 |
| sensible_heat | multinode_thermal | thermal.convection.top_air_glass | glass → top_air | W m-2 | thermal.edge.convection.top_air_glass | 18/18 | 3011/3011 | 8.4719 |
| sensible_heat | multinode_thermal | thermal.convection.canopy_air | indoor_air → canopy | W m-2 | thermal.edge.convection.canopy_air | 1/18 | 7/7 | 0.07468 |
| sensible_heat | multinode_thermal | thermal.convection.floor_air | indoor_air → floor | W m-2 | thermal.edge.convection.floor_air | 1/18 | 5/5 | 0.095019 |
| sensible_heat | multinode_thermal | thermal.convection.indoor_air_glass | indoor_air → glass | W m-2 | thermal.edge.convection.indoor_air_glass | 18/18 | 186/494 | 0.14305 |
| sensible_heat | candidate_hydronic_pipe | heating.pipe_to_air_convection | indoor_air → pipe | W m-2 | heating.pipe_to_indoor_air | 1/18 | 5/5 | 0.007873 |
| sensible_heat | multinode_thermal | screen.interzone_air_exchange | indoor_air → top_air | W m-2 | air_exchange.indoor_top | 16/18 | 4319/4319 | 347.98 |
| sensible_heat | candidate_hydronic_pipe | heating.pipe_to_air_convection | pipe → indoor_air | W m-2 | heating.pipe_to_indoor_air | 18/18 | 5377/5377 | 17.116 |
| sensible_heat | multinode_thermal | thermal.convection.floor_soil | soil → floor | W m-2 | thermal.edge.convection.floor_soil | 10/18 | 2684/2684 | 0.2347 |
| sensible_heat | multinode_thermal | thermal.convection.soil_deep_boundary | soil → soil_boundary | W m-2 | thermal.edge.convection.soil_deep_boundary | 18/18 | 5400/5400 | 1.0402 |
| sensible_heat | measured_led_activation_effect | lighting.led_heat_to_indoor_air | solar_and_led → indoor_air | W m-2 | lighting.led_heat_to_indoor_air | 18/18 | 300/5400 | 35 |
| sensible_heat | multinode_thermal | thermal.convection.screen_air | thermal_screen → indoor_air | W m-2 | thermal.edge.convection.screen_air | 18/18 | 3014/5400 | 5.7352 |
| sensible_heat | multinode_thermal | thermal.convection.screen_top_air | thermal_screen → top_air | W m-2 | thermal.edge.convection.screen_top_air | 18/18 | 3014/5400 | 3.6201 |
| sensible_heat | multinode_thermal | thermal.convection.top_air_glass | top_air → glass | W m-2 | thermal.edge.convection.top_air_glass | 18/18 | 3/2389 | 0.001441 |
| sensible_heat | multinode_thermal | screen.interzone_air_exchange | top_air → indoor_air | W m-2 | air_exchange.indoor_top | 18/18 | 1063/1081 | 26.803 |
| sensible_heat | shared_airflow | ventilation.shared_airflow.exchange | top_air → outdoor_air | W m-2 | air_exchange.outdoor_indoor | 18/18 | 5400/5400 | 559.47 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.blackout_screen | solar_and_led → blackout_screen | W m-2 | solar.shortwave.absorption.nir.blackout_screen | 18/18 | 1340/1340 | 10.795 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.blackout_screen | solar_and_led → blackout_screen | W m-2 | solar.shortwave.absorption.par.blackout_screen | 18/18 | 1340/1340 | 9.3679 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.canopy | solar_and_led → canopy | W m-2 | solar.shortwave.absorption.nir.canopy | 18/18 | 5400/5400 | 15.333 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.canopy | solar_and_led → canopy | W m-2 | solar.shortwave.absorption.par.canopy | 18/18 | 5400/5400 | 11.449 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.floor | solar_and_led → floor | W m-2 | solar.shortwave.absorption.nir.floor | 18/18 | 5400/5400 | 140.4 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.floor | solar_and_led → floor | W m-2 | solar.shortwave.absorption.par.floor | 18/18 | 5400/5400 | 119.48 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.glass | solar_and_led → glass | W m-2 | solar.shortwave.absorption.nir.glass | 18/18 | 5400/5400 | 63.58 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.glass | solar_and_led → glass | W m-2 | solar.shortwave.absorption.par.glass | 18/18 | 5400/5400 | 26.01 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.reflection.aggregate_bands | solar_and_led → sky | W m-2 | solar.shortwave.reflection | 18/18 | 5400/5400 | 202 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.nir.thermal_screen | solar_and_led → thermal_screen | W m-2 | solar.shortwave.absorption.nir.thermal_screen | 18/18 | 3032/3032 | 8.166 |
| shortwave_energy | measured_global_radiation_partition | radiation.shortwave.absorption.par.thermal_screen | solar_and_led → thermal_screen | W m-2 | solar.shortwave.absorption.par.thermal_screen | 18/18 | 3032/3032 | 5.8461 |
| shortwave_photon | measured_global_radiation_partition | radiation.par.photon_flux_to_canopy | solar_and_led → canopy | umol photon m-2 s-1 | solar.par.photon_delivery_to_canopy | 18/18 | 5400/5400 | 65.403 |
| shortwave_photon | measured_led_activation_effect | lighting.led_par_photon_delivery | solar_and_led → canopy | umol photon m-2 s-1 | lighting.led_par_photon_delivery | 18/18 | 300/5400 | 90 |
| water_mass | candidate_fogging_scenario | fogging.un_evaporated_liquid_drainage | fogging → drainage | kg water m-2 s-1 | fogging.un_evaporated_liquid_outflow | 18/18 | 450/450 | 0.00018333 |
| water_mass | candidate_fogging_scenario | fogging.water_vapor_evaporation | fogging → indoor_air | kg water m-2 s-1 | fogging.air_water_vapor_delivery | 18/18 | 445/445 | 0.00012833 |
| water_mass | multinode_thermal | screen.interzone_air_exchange | indoor_air → top_air | kg water m-2 s-1 | air_exchange.indoor_top | 18/18 | 5382/5382 | 0.00030603 |
| water_mass | candidate_irrigation_supply | irrigation.water_delivery_to_root_zone | irrigation → root_zone | kg water m-2 s-1 | root_zone.irrigation_water_delivery | 18/18 | 0/5400 | 0 |
| water_mass | canopy_transpiration | crop.transpiration | root_zone → indoor_air | kg water m-2 s-1 | crop.transpiration_water_and_latent_heat | 18/18 | 5400/5400 | 6.8832e-06 |
| water_mass | multinode_thermal | screen.interzone_air_exchange | top_air → indoor_air | kg water m-2 s-1 | air_exchange.indoor_top | 18/18 | 0/18 | 0 |
| water_mass | shared_airflow | ventilation.shared_airflow.exchange | top_air → outdoor_air | kg water m-2 s-1 | air_exchange.outdoor_indoor | 18/18 | 5400/5400 | 0.00041446 |

## 类别覆盖概览

| 类别 | 已观察不同边数 | 组件数 | 源/目标类型 |
|---|---:|---:|---|
| air_transport | 4 | 2 | boundary_to_internal, internal_internal, internal_to_boundary |
| co2_mass | 6 | 4 | boundary_to_internal, internal_internal, internal_to_boundary |
| latent_heat | 2 | 2 | internal_to_boundary |
| longwave_radiative | 33 | 2 | internal_internal, internal_to_boundary |
| sensible_heat | 22 | 4 | boundary_to_internal, internal_internal, internal_to_boundary |
| shortwave_energy | 11 | 1 | boundary_boundary_or_unknown, boundary_to_internal |
| shortwave_photon | 2 | 2 | boundary_to_internal |
| water_mass | 7 | 5 | boundary_boundary_or_unknown, boundary_to_internal, internal_internal, internal_to_boundary |

## 审计边界

源码清单逐项哈希本地 `greenhouse_digital_twin` 全部 Python 运行包，以及本次实验/规格/数据 manifest 输入；不再仅哈希求解器和编排文件而遗漏活动物理组件。

图中的 `run_presence` 与非零频次证明的是这些运行实际发出了什么边，不证明没有漏边。要将本图升级为完整性测试，还需另立独立的 expected-edge specification，逐配置声明哪些边必需、条件必需、允许关闭或未知，再把它与实测图做差集；不能把当前模型自己的组件声明当作唯一真值。

数值是各独立运行的通量率范围摘要，不跨团队求和解释为温室总能量。隐藏状态与设备几何仍采用候选先验；结果不是预测性能或参数校准证据。

机器结果：[`agc_b1_multidomain_edge_graph_20260929_r4_fogging_candidate.json`](../results/agc_b1_multidomain_edge_graph_20260929_r4_fogging_candidate.json)
