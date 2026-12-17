# T7 六团队子系统数据支持盘点

覆盖率仅表示 CSV 非空记录比例；不是因果激励、校准、独立样本或隐藏状态观测证明。全部六团队输入哈希与冻结 manifest 一致。候选仍为 `experimental / hold`。

| 子系统观测通道 | 六团队合并非空比例 | 有效记录数 | 唯一值数 | 数值范围 | 直接可支持的边界 |
|---|---:|---:|---:|---:|---|
| `compartment/air_temperature` | 99.94% | 129888/129966 | 202 | -10…38.2 | main-zone state measurement |
| `compartment/relative_humidity` | 99.94% | 129888/129966 | 574 | 11.5…100 | main-zone state measurement |
| `compartment/co2_concentration` | 99.94% | 129888/129966 | 880 | 377…1423 | main-zone state measurement |
| `compartment/par` | 99.94% | 129888/129966 | 979 | 0…1487 | main-zone radiation measurement |
| `compartment/window_position_lee_side` | 99.94% | 129888/129966 | 996 | 0…100 | realized actuator output |
| `compartment/window_position_wind_side` | 99.94% | 129888/129966 | 984 | 0…100 | realized actuator output |
| `compartment/ventilation_temperature_setpoint` | 74.05% | 96238/129966 | 1571 | 13.8…28 | team-authored control setpoint |
| `compartment/ventilation_temperature_lee_side_vip` | 99.94% | 129888/129966 | 118 | 13.8…28 | published VIP/readback channel; channel-specific semantics |
| `compartment/ventilation_temperature_wind_side_vip` | 99.94% | 129888/129966 | 118 | 13.8…28 | published VIP/readback channel; channel-specific semantics |
| `compartment/minimum_window_position_lee_side_setpoint` | 52.81% | 68637/129966 | 829 | 0…100 | team-authored actuator constraint setpoint |
| `compartment/minimum_window_position_lee_side_vip` | 99.94% | 129888/129966 | 810 | 0…100 | published VIP/readback channel; channel-specific semantics |
| `compartment/screen_energy/screen_position` | 99.94% | 129888/129966 | 680 | 0.1…99.8 | realized actuator output |
| `compartment/screen_energy/screen_position_setpoint` | 83.24% | 108185/129966 | 214 | 0…100 | team-authored control setpoint |
| `compartment/screen_energy/screen_position_vip` | 99.94% | 129888/129966 | 213 | 0…100 | published VIP/readback channel; channel-specific semantics |
| `compartment/screen_blackout/screen_position` | 99.94% | 129888/129966 | 495 | 0.1…100 | realized actuator output |
| `compartment/screen_blackout/screen_position_setpoint` | 74.27% | 96522/129966 | 198 | 0…100 | team-authored control setpoint |
| `compartment/screen_blackout/screen_position_vip` | 99.94% | 129888/129966 | 193 | 0…100 | published VIP/readback channel; channel-specific semantics |
| `compartment/heating_lower_circuit/pipe_temperature` | 99.94% | 129888/129966 | 506 | 0…69.8 | physical temperature measurement; not delivered heat |
| `compartment/heating_temperature_setpoint` | 74.37% | 96661/129966 | 812 | 10.2…26 | team-authored control setpoint |
| `compartment/heating_temperature_vip` | 99.94% | 129888/129966 | 119 | 10.2…26 | published VIP/readback channel; channel-specific semantics |
| `compartment/minimum_pipe_temperature_setpoint` | 36.12% | 46941/129966 | 496 | 0…40 | team-authored actuator constraint setpoint |
| `compartment/minimum_pipe_temperature_vip` | 99.94% | 129888/129966 | 182 | 0…40 | published VIP/readback channel; channel-specific semantics |
| `energy/energy_use.heating` | 100.00% | 129960/129966 | 1129 | 1e-10…0.0324 | meter/resource channel; interval basis requires semantic audit |
| `compartment/lamps_activation_percentage` | 99.94% | 129888/129966 | 97 | 0…100 | realized actuator output |
| `compartment/lamps_activation_percentage_setpoint` | 65.92% | 85668/129966 | 101 | 0…100 | team-authored control setpoint |
| `energy/electricity_use.lighting` | 100.00% | 129960/129966 | 97 | 1e-10…0.0052083 | meter/resource channel; interval basis requires semantic audit |
| `compartment/co2_actuation_state` | 99.94% | 129888/129966 | 2 | 1…2 | published actuation-state channel |
| `compartment/co2_concentration_setpoint` | 88.49% | 115004/129966 | 4589 | 0…3464.3 | team-authored control setpoint |
| `compartment/co2_concentration_vip` | 99.94% | 129888/129966 | 986 | 0…3464 | published VIP/readback channel; channel-specific semantics |
| `compartment/co2_dosage_minutes_cumulative` | 99.94% | 129888/129966 | 897 | 0…1184 | cumulative counter; reset-time conflict documented |
| `energy/co2_dosage` | 100.00% | 129960/129966 | 15 | 1e-10…0.008125 | per-row interval dosage according to local semantic audit |
| `compartment/water_supply/water_flow_duration` | 99.94% | 129888/129966 | 26 | 0…30 | published duration; event/interval semantics unresolved |
| `compartment/water_supply/water_supply_interval_setpoint` | 52.04% | 67630/129966 | 272 | 0…4320 | team-authored irrigation intent; meaning needs official channel-level confirmation |
| `compartment/water_supply/water_supply_interval_vip` | 99.94% | 129888/129966 | 239 | 0…4320 | published VIP/readback channel; channel-specific semantics |
| `compartment/water_drain/water_volume` | 99.94% | 129888/129966 | 338 | 0…7.07 | published drainage quantity; interval/denominator semantics need care |
| `compartment/water_drain/ec` | 99.94% | 129888/129966 | 342 | 0.03…5.23 | drainage quality measurement |
| `compartment/water_drain/ph` | 99.94% | 129888/129966 | 473 | 0.05…16.5 | drainage quality measurement |
| `compartment/mass.plant` | 23.83% | 30975/129966 | 4935 | 3.863…2706 | sparse plant biomass signal; exact observation grain must be preserved |
| `dwarf_tomato/plant_density` | 0.01% | 18/129966 | 4 | 20…56 | crop metadata / measurement depending source row |
| `compartment/humidity_deficit_setpoint` | 69.81% | 90725/129966 | 88 | 1.1…7.04 | team-authored control setpoint |
| `compartment/humidity_deficit_vip` | 99.94% | 129888/129966 | 71 | 1.1…7.04 | published VIP/readback channel; channel-specific semantics |
| `compartment/air_temperature.microclimate` | 7.84% | 10190/129966 | 135 | 15.1…32.6 | auxiliary microclimate channel; not canopy temperature by definition |
| `compartment/relative_humidity.microclimate` | 7.84% | 10190/129966 | 42 | 55…97 | auxiliary microclimate channel; not canopy RH by definition |
| `compartment/vivent_biosignals` | 16.36% | 21259/129966 | 98 | 0…1 | plant biosignal channel; no direct transpiration ground truth |
| `compartment/substrate/relative_permittivity` | 80.41% | 104509/129966 | 419 | 0.96…20.41 | substrate sensor; calibration and pot-to-area mapping required |
| `compartment/substrate/bulk_ec` | 80.33% | 104404/129966 | 596 | 0…0.725 | substrate sensor; calibration and pot-to-area mapping required |
| `compartment/substrate/substrate_temperature` | 80.42% | 104513/129966 | 698 | 14.62…33.19 | substrate temperature measurement |
| `compartment/substrate/relative_permittivity.1` | 80.41% | 104505/129966 | 357 | 0.95…17.1 | second substrate channel |
| `compartment/substrate/relative_permittivity.2` | 80.41% | 104509/129966 | 333 | 0.88…20.71 | third substrate channel |

## 必须保留的语义边界

- Coverage means non-null published records in the six team CSVs; it does not establish calibration, command authority, independence, interval timing, or physical observability of an unmeasured state.
- The data are sampled time series with substantial co-variation; channel presence does not imply isolated excitation or causal parameter identifiability.
- No published realized fogging output, canopy temperature, glass temperature, top-air state, leaf area index, or stomatal resistance is established by this channel list.
- The two microclimate fields are not relabeled as canopy states; sparse plant and substrate fields are not silently interpolated into ground truth.
- Heating/lighting/CO2 resource channels and irrigation/drainage need their existing interval, cumulative, reset, and denominator audits before mass/energy closure claims.
- No row-level sensor available time or controller-read time is published in this inventory; latency remains a scenario, not an estimated physical delay.

逐团队覆盖、字段定义和哈希见机器结果。该表用于限定 T7 子系统复杂度，不将数据共变误写成单动作因果证据。

机器结果：`agc_t7_component_data_support_audit_20261020_r2.json`。
