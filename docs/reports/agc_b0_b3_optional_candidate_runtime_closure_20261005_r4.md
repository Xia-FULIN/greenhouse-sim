# B0/B3 可选候选运行配置闭合审计

本审计策略为 `require_candidate_closure`；只构造配置并读取运行闭合报告，不推进状态，不执行自由运行。显式情景先验可被接受为候选输入，但不能解释为 AGC 校准。

| 配置 | 审计状态 | invalid | 未闭合总数 | unknown | 不适用 | scenario assumption | documented prior |
|---|---|---:|---:|---:|---:|---:|---:|
| base_led | review_required | 0 | 251 | 13 | 3 | 167 | 68 |
| irrigation_scenario | review_required | 0 | 251 | 13 | 3 | 167 | 68 |
| fogging_scenario | review_required | 0 | 251 | 13 | 3 | 167 | 68 |
| surface_film_candidate | review_required | 0 | 256 | 13 | 3 | 172 | 68 |
| pipe_condensation_candidate | review_required | 0 | 251 | 11 | 3 | 169 | 68 |

## 未知项（不得用默认值补成现场证据）

### base_led

- `geometry_parameter: canopy_area_m2` — m2
- `geometry_parameter: cover_area_m2` — m2
- `geometry_parameter: pipe_heat_transfer_area_m2` — m2
- `geometry_parameter: screen_effective_area_m2` — m2
- `geometry_parameter: vent_effective_area_m2` — m2
- `model_parameter: flux_composition.components[2].candidate_hydronic_pipe:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — pipe_condensation_transfer_kg_m2_pipe_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_condensation_transfer_kg_m2_s_per_wratio` — parameters.canopy_condensation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_film_evaporation_transfer_kg_m2_s_per_wratio` — parameters.canopy_film_evaporation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_condensation_transfer_kg_m2_s_per_wratio` — parameters.floor_condensation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_film_evaporation_transfer_kg_m2_s_per_wratio` — parameters.floor_film_evaporation_transfer_kg_m2_s_per_wratio
- `model_parameter: model_parameters.hydronic_parameters:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — pipe_condensation_transfer_kg_m2_pipe_s_per_wratio
- `state_field: crop_biomass_kg_m2` — pinned_greenlight_reference_initial_state_prior
- `state_field: root_zone_water_mass_kg_m2` — root_zone_inventory_initialization

### irrigation_scenario

- `geometry_parameter: canopy_area_m2` — m2
- `geometry_parameter: cover_area_m2` — m2
- `geometry_parameter: pipe_heat_transfer_area_m2` — m2
- `geometry_parameter: screen_effective_area_m2` — m2
- `geometry_parameter: vent_effective_area_m2` — m2
- `model_parameter: flux_composition.components[2].candidate_hydronic_pipe:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — pipe_condensation_transfer_kg_m2_pipe_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_condensation_transfer_kg_m2_s_per_wratio` — parameters.canopy_condensation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_film_evaporation_transfer_kg_m2_s_per_wratio` — parameters.canopy_film_evaporation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_condensation_transfer_kg_m2_s_per_wratio` — parameters.floor_condensation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_film_evaporation_transfer_kg_m2_s_per_wratio` — parameters.floor_film_evaporation_transfer_kg_m2_s_per_wratio
- `model_parameter: model_parameters.hydronic_parameters:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — pipe_condensation_transfer_kg_m2_pipe_s_per_wratio
- `state_field: crop_biomass_kg_m2` — pinned_greenlight_reference_initial_state_prior
- `state_field: root_zone_water_mass_kg_m2` — root_zone_inventory_initialization

### fogging_scenario

- `geometry_parameter: canopy_area_m2` — m2
- `geometry_parameter: cover_area_m2` — m2
- `geometry_parameter: pipe_heat_transfer_area_m2` — m2
- `geometry_parameter: screen_effective_area_m2` — m2
- `geometry_parameter: vent_effective_area_m2` — m2
- `model_parameter: flux_composition.components[2].candidate_hydronic_pipe:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — pipe_condensation_transfer_kg_m2_pipe_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_condensation_transfer_kg_m2_s_per_wratio` — parameters.canopy_condensation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_film_evaporation_transfer_kg_m2_s_per_wratio` — parameters.canopy_film_evaporation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_condensation_transfer_kg_m2_s_per_wratio` — parameters.floor_condensation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_film_evaporation_transfer_kg_m2_s_per_wratio` — parameters.floor_film_evaporation_transfer_kg_m2_s_per_wratio
- `model_parameter: model_parameters.hydronic_parameters:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — pipe_condensation_transfer_kg_m2_pipe_s_per_wratio
- `state_field: crop_biomass_kg_m2` — pinned_greenlight_reference_initial_state_prior
- `state_field: root_zone_water_mass_kg_m2` — root_zone_inventory_initialization

### surface_film_candidate

- `geometry_parameter: canopy_area_m2` — m2
- `geometry_parameter: cover_area_m2` — m2
- `geometry_parameter: pipe_heat_transfer_area_m2` — m2
- `geometry_parameter: screen_effective_area_m2` — m2
- `geometry_parameter: vent_effective_area_m2` — m2
- `model_parameter: flux_composition.components[2].candidate_hydronic_pipe:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — pipe_condensation_transfer_kg_m2_pipe_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_condensation_transfer_kg_m2_s_per_wratio` — parameters.canopy_condensation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_film_evaporation_transfer_kg_m2_s_per_wratio` — parameters.canopy_film_evaporation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_condensation_transfer_kg_m2_s_per_wratio` — parameters.floor_condensation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_film_evaporation_transfer_kg_m2_s_per_wratio` — parameters.floor_film_evaporation_transfer_kg_m2_s_per_wratio
- `model_parameter: model_parameters.hydronic_parameters:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — pipe_condensation_transfer_kg_m2_pipe_s_per_wratio
- `state_field: crop_biomass_kg_m2` — pinned_greenlight_reference_initial_state_prior
- `state_field: root_zone_water_mass_kg_m2` — root_zone_inventory_initialization

### pipe_condensation_candidate

- `geometry_parameter: canopy_area_m2` — m2
- `geometry_parameter: cover_area_m2` — m2
- `geometry_parameter: pipe_heat_transfer_area_m2` — m2
- `geometry_parameter: screen_effective_area_m2` — m2
- `geometry_parameter: vent_effective_area_m2` — m2
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_condensation_transfer_kg_m2_s_per_wratio` — parameters.canopy_condensation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_film_evaporation_transfer_kg_m2_s_per_wratio` — parameters.canopy_film_evaporation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_condensation_transfer_kg_m2_s_per_wratio` — parameters.floor_condensation_transfer_kg_m2_s_per_wratio
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_film_evaporation_transfer_kg_m2_s_per_wratio` — parameters.floor_film_evaporation_transfer_kg_m2_s_per_wratio
- `state_field: crop_biomass_kg_m2` — pinned_greenlight_reference_initial_state_prior
- `state_field: root_zone_water_mass_kg_m2` — root_zone_inventory_initialization

## 不适用项（不属于当前配置的物理通量/活动参数）

- `base_led`：`actuator_dynamics: agc_b7_free_run_pilot_rate_limited_actuators_v1`, `model_parameter: flux_composition.components[1].candidate_fogging_scenario:agc.v2.fogging.indoor_air_thermal_capacity_j_m2_k`, `sensor_model: agc_b7_free_run_pilot_sensor_scenario_v1`
- `irrigation_scenario`：`actuator_dynamics: agc_b7_free_run_pilot_rate_limited_actuators_v1`, `model_parameter: flux_composition.components[1].candidate_fogging_scenario:agc.v2.fogging.indoor_air_thermal_capacity_j_m2_k`, `sensor_model: agc_b7_free_run_pilot_sensor_scenario_v1`
- `fogging_scenario`：`actuator_dynamics: agc_b7_free_run_pilot_rate_limited_actuators_v1`, `model_parameter: flux_composition.components[1].candidate_fogging_scenario:agc.v2.fogging.indoor_air_thermal_capacity_j_m2_k`, `sensor_model: agc_b7_free_run_pilot_sensor_scenario_v1`
- `surface_film_candidate`：`actuator_dynamics: agc_b7_free_run_pilot_rate_limited_actuators_v1`, `model_parameter: flux_composition.components[1].candidate_fogging_scenario:agc.v2.fogging.indoor_air_thermal_capacity_j_m2_k`, `sensor_model: agc_b7_free_run_pilot_sensor_scenario_v1`
- `pipe_condensation_candidate`：`actuator_dynamics: agc_b7_free_run_pilot_rate_limited_actuators_v1`, `model_parameter: flux_composition.components[1].candidate_fogging_scenario:agc.v2.fogging.indoor_air_thermal_capacity_j_m2_k`, `sensor_model: agc_b7_free_run_pilot_sensor_scenario_v1`

审计只关闭配置元数据和状态所有权的可见性；未知几何、隐藏温度、管壁温度、凝结水量和情景参数仍保持其证据等级，不被补成现场测量。

机器结果：[agc_b0_b3_optional_candidate_runtime_closure_20261005_r4.json](../results/agc_b0_b3_optional_candidate_runtime_closure_20261005_r4.json)
