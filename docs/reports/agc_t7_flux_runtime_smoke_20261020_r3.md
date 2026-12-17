# T7 单时刻 FluxBundle 实际计算检查

使用 Reference 队首个可用观测时刻，建立当前 V2 候选组合，在 5 秒子步上调用 `CompositeFluxGenerator.compute`，并将成功生成的通量一次性交给中央守恒求解器。结果仅存在于内存，不写回数据、不保存更新状态。

候选配置：`agc-b7-free-run-one-team-pilot-v1`；组件数：11；模型状态保持 `experimental / hold`。

## 发布观测边界（不补控制请求）

状态：`rejected_or_failed`。
- exception_type: `FluxContractError`
- message: `flux component 'candidate_co2_dosing' failed: CO2 effect model requires exactly one realized dimensionless request`

此失败按原样保留；没有把 `co2_actuation_state` 转成质量流或请求值。

## 显式零动作/边界假设情景

状态：`computed`。
通量记录数：49；所有者组件：candidate_co2_dosing, candidate_hydronic_pipe, candidate_irrigation_supply, canopy_transpiration, measured_global_radiation_partition, measured_led_activation_effect, multinode_thermal, shared_airflow, vanthoor_crop_process。
中央求解器残差：`{"co2:aggregate_internal_stores": -4.213988912590144e-20, "co2:indoor_air": -3.0969642133985356e-21, "co2:top_air": 4.341043854678289e-21, "crop_carbohydrate_buffer_mg_m2": -9.81992265280951e-14, "crop_carbohydrate_fruit_mg_m2": -2.3464303416931287e-15, "crop_carbohydrate_leaf_mg_m2": 9.041378756791119e-14, "crop_carbohydrate_stem_mg_m2": -2.2218338280310945e-14, "crop_carbon_mg_ch2o_m2_s": 0.0, "crop_harvest_accumulator_kg_m2_s": 0.0, "crop_temperature_mean_24h_c": -1.0316861297557378e-16, "crop_temperature_sum_c_day": 0.0, "dry_air:aggregate_internal_stores": 0.0, "dry_air:indoor_air": 0.0, "dry_air:top_air": 0.0, "heat:aggregate_internal_stores": 4.4650505515164696e-11, "heat:blackout_screen": 1.047661957187529e-12, "heat:canopy": 3.518962898851896e-12, "heat:floor": 1.0102141345669224e-11, "heat:glass": -4.980904577678302e-12, "heat:indoor_air": 0.0, "heat:pipe": 1.1080580897271375e-11, "heat:soil": 0.0, "heat:thermal_screen": 1.2117060826932757e-12, "heat:top_air": -1.4921397450962104e-13, "water:aggregate_internal_stores": -4.743384504624082e-20, "water:indoor_air": -4.8466166450707e-19, "water:root_zone": 4.8466166450707e-19, "water:top_air": -4.743384504624082e-20}`。

| FluxBundle 类别 | 记录数 |
|---|---:|
| `air_transport` | 4 |
| `sensible_heat` | 14 |
| `latent_heat` | 1 |
| `water_mass` | 4 |
| `co2_mass` | 4 |
| `crop_growth` | 0 |
| `crop_process` | 1 |
| `shortwave_photon` | 2 |
| `shortwave_energy` | 0 |
| `longwave_radiative` | 15 |
| `phase_change_couplings` | 1 |
| `resources` | 3 |

边界情景假设：

- The current-row actuator values are treated as available at the first 5-second substep despite missing row-level available_time.
- CO2 request, irrigation flow, fogging pulse and heating-valve position are explicit zero scenarios, not inferred AGC measurements.
- Sky temperature equals outdoor dry-bulb temperature; deep-soil boundary equals the initialized soil-node prior; heating supply is 60 degC scenario.
- The observed 0.0 degC pipe channel is preserved as a realized observation and is not silently treated as a valid thermal state measurement.

逐记录 source/target、单位、值、机制及所有权见配套 JSON。

## 显式非零动作激励情景

状态：`computed`。
通量记录数：58；有输出记录的组件：candidate_co2_dosing, candidate_fogging_scenario, candidate_hydronic_pipe, candidate_irrigation_supply, canopy_transpiration, measured_global_radiation_partition, measured_led_activation_effect, multinode_thermal, shared_airflow, solar_led_absorbed_canopy_ppfd, vanthoor_crop_process。
中央求解器残差：`{"co2:aggregate_internal_stores": -4.462804840846095e-20, "co2:indoor_air": -5.558653716356346e-21, "co2:top_air": 4.341043854678289e-21, "crop_carbohydrate_buffer_mg_m2": 2.9121149935917856e-13, "crop_carbohydrate_fruit_mg_m2": -2.3464303416931287e-15, "crop_carbohydrate_leaf_mg_m2": 9.041378756791119e-14, "crop_carbohydrate_stem_mg_m2": -2.2218338280310945e-14, "crop_carbon_mg_ch2o_m2_s": 3.469446951953614e-17, "crop_harvest_accumulator_kg_m2_s": 0.0, "crop_temperature_mean_24h_c": -1.0316861297557378e-16, "crop_temperature_sum_c_day": 0.0, "dry_air:aggregate_internal_stores": 0.0, "dry_air:indoor_air": 0.0, "dry_air:top_air": 0.0, "heat:aggregate_internal_stores": 1.3806555898554507e-10, "heat:blackout_screen": 1.047661957187529e-12, "heat:canopy": 2.4433788325950445e-12, "heat:floor": -1.6513013179064728e-11, "heat:glass": -4.980904577678302e-12, "heat:indoor_air": -9.023892744153272e-13, "heat:pipe": 3.922195901395753e-12, "heat:soil": 0.0, "heat:thermal_screen": 1.2117060826932757e-12, "heat:top_air": -1.4921397450962104e-13, "water:aggregate_internal_stores": -1.1926223897340549e-18, "water:indoor_air": 1.7279472123987727e-19, "water:root_zone": 7.115076756936123e-20, "water:top_air": -4.743384504624082e-20}`。

人工输入（仅用于接口 smoke test）：

- `co2_applied_request` = `0.1`
- `irrigation_flow_kg_m2_s` = `2.5e-05`
- `fogging_pulse_fraction` = `0.2`
- `heating_valve_position_pct` = `25.0`
- `led_activation_pct` = `25.0`

以上值不是 AGC 观测或辨识结果；逐记录账本见配套 JSON。

## 限制

- Only the first eligible Reference-team AGC timestamp and one 5-second candidate evaluation are covered.
- Computed bundles are applied to the central solver once using immutable in-memory input states; no updated state is persisted and this is not a replay or long-horizon conservation test.
- Report-only configuration parameters and unobserved boundary values remain explicit scenarios, not measurements or calibrated estimates.
- A successful FluxBundle build verifies typed composition/ownership on this one scenario only; it does not establish equation validity, identifiability, or predictive skill.
