# T7 单时刻 FluxBundle 实际计算检查

使用 Reference 队首个可用观测时刻，建立当前 V2 候选组合，在 5 秒子步上直接调用 `CompositeFluxGenerator.compute`；不调用中央求解器，不推进任何状态。

候选配置：`agc-b7-free-run-one-team-pilot-v1`；组件数：11；模型状态保持 `experimental / hold`。

## 发布观测边界（不补控制请求）

状态：`rejected_or_failed`。
- exception_type: `FluxContractError`
- message: `flux component 'candidate_co2_dosing' failed: CO2 effect model requires exactly one realized dimensionless request`

此失败按原样保留；没有把 `co2_actuation_state` 转成质量流或请求值。

## 显式零动作/边界假设情景

状态：`computed`。
通量记录数：49；所有者组件：candidate_co2_dosing, candidate_hydronic_pipe, candidate_irrigation_supply, canopy_transpiration, measured_global_radiation_partition, measured_led_activation_effect, multinode_thermal, shared_airflow, vanthoor_crop_process。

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

人工输入（仅用于接口 smoke test）：

- `co2_applied_request` = `0.1`
- `irrigation_flow_kg_m2_s` = `2.5e-05`
- `fogging_pulse_fraction` = `0.2`
- `heating_valve_position_pct` = `25.0`
- `led_activation_pct` = `25.0`

以上值不是 AGC 观测或辨识结果；逐记录账本见配套 JSON。

## 限制

- Only the first eligible Reference-team AGC timestamp and one 5-second candidate evaluation are covered.
- No state was advanced; central-solver response and long-horizon conservation were not tested by this artifact.
- Report-only configuration parameters and unobserved boundary values remain explicit scenarios, not measurements or calibrated estimates.
- A successful FluxBundle build verifies typed composition/ownership on this one scenario only; it does not establish equation validity, identifiability, or predictive skill.
