# B7 导入时源码指纹覆盖审计

> 该审计只导入 B7 驱动、不执行 episode；显示的是顶层导入时已加载的仓库 Python 文件，不是逐行运行时追踪。

- 检查点 SHA-256：`63b646bd2e1d9d650866394b792e63d6837f3192b6c6d1ce41f9fb4109eff983`
- Run fingerprint：`2c4c7c7608c90be40fe2c7b98b2f6e2c8adfe642406369fb73fd2a6a4de7a135`
- 导入时加载的仓库 Python 文件：106
- 检查点登记的 Python 文件哈希：7
- 已加载但未登记哈希：99
- 已登记哈希不匹配：0
- 已登记但未在导入时加载：0

已加载但未登记的文件不等同于 episode 实际执行到的所有文件；包重导出可能扩大集合，函数级延迟导入也可能使集合不完整。该结果用于确认导入时的来源缺口，不用于断言这些文件都改变了当前轨迹。

## 未登记的导入时加载文件

- `experiments/__init__.py`
- `experiments/run_v2_agc_multinode_airflow_replay.py`
- `experiments/run_v2_b1_multinode_timestep_convergence.py`
- `experiments/run_v2_p1_integrated_timestep_convergence.py`
- `greenhouse_digital_twin/__init__.py`
- `greenhouse_digital_twin/_immutable.py`
- `greenhouse_digital_twin/actuators/__init__.py`
- `greenhouse_digital_twin/actuators/base.py`
- `greenhouse_digital_twin/actuators/co2.py`
- `greenhouse_digital_twin/actuators/heating.py`
- `greenhouse_digital_twin/actuators/irrigation.py`
- `greenhouse_digital_twin/actuators/led.py`
- `greenhouse_digital_twin/actuators/screens.py`
- `greenhouse_digital_twin/actuators/v2_co2.py`
- `greenhouse_digital_twin/actuators/v2_fault_scenarios.py`
- `greenhouse_digital_twin/actuators/v2_fogging.py`
- `greenhouse_digital_twin/actuators/v2_hydronic_heating.py`
- `greenhouse_digital_twin/actuators/v2_irrigation.py`
- `greenhouse_digital_twin/actuators/v2_led.py`
- `greenhouse_digital_twin/actuators/v2_roof_windows.py`
- `greenhouse_digital_twin/actuators/v2_screens.py`
- `greenhouse_digital_twin/actuators/ventilation.py`
- `greenhouse_digital_twin/audit/__init__.py`
- `greenhouse_digital_twin/audit/agc_p0.py`
- `greenhouse_digital_twin/audit/v2_run_closure.py`
- `greenhouse_digital_twin/audit/v2_topology_profile.py`
- `greenhouse_digital_twin/climate/__init__.py`
- `greenhouse_digital_twin/climate/action_effect_models.py`
- `greenhouse_digital_twin/climate/air_composition.py`
- `greenhouse_digital_twin/climate/canopy_ppfd.py`
- `greenhouse_digital_twin/climate/canopy_transpiration.py`
- `greenhouse_digital_twin/climate/co2_effect.py`
- `greenhouse_digital_twin/climate/composite_flux.py`
- `greenhouse_digital_twin/climate/coupling.py`
- `greenhouse_digital_twin/climate/crop_growth.py`
- `greenhouse_digital_twin/climate/fogging_effect.py`
- `greenhouse_digital_twin/climate/hydronic_pipe.py`
- `greenhouse_digital_twin/climate/inventory_balances.py`
- `greenhouse_digital_twin/climate/irrigation_effect.py`
- `greenhouse_digital_twin/climate/led_effect.py`
- `greenhouse_digital_twin/climate/multinode_thermal.py`
- `greenhouse_digital_twin/climate/physics.py`
- `greenhouse_digital_twin/climate/pipe_heat.py`
- `greenhouse_digital_twin/climate/psychrometrics.py`
- `greenhouse_digital_twin/climate/root_zone_drainage.py`
- `greenhouse_digital_twin/climate/shared_ventilation.py`
- `greenhouse_digital_twin/climate/shortwave.py`
- `greenhouse_digital_twin/climate/structure_models.py`
- `greenhouse_digital_twin/climate/typed_update.py`
- `greenhouse_digital_twin/climate/vanthoor_crop.py`
- `greenhouse_digital_twin/control/__init__.py`
- `greenhouse_digital_twin/control/agc_targets.py`
- `greenhouse_digital_twin/control/climate_computer.py`
- `greenhouse_digital_twin/control/constrained_predictive_controller.py`
- `greenhouse_digital_twin/control/constraints.py`
- `greenhouse_digital_twin/control/daylight.py`
- `greenhouse_digital_twin/control/delayed_observation_repropagation.py`
- `greenhouse_digital_twin/control/latent_state_observer.py`
- `greenhouse_digital_twin/control/predictive_control_gate.py`
- `greenhouse_digital_twin/control/rule_based_controller.py`
- `greenhouse_digital_twin/control/slow_bias_observer.py`
- `greenhouse_digital_twin/control/state_initialization.py`
- `greenhouse_digital_twin/control/state_observer.py`
- `greenhouse_digital_twin/control/thermal_storage_observer.py`
- `greenhouse_digital_twin/control/v2_air_ekf.py`
- `greenhouse_digital_twin/core/__init__.py`
- `greenhouse_digital_twin/core/closed_loop.py`
- `greenhouse_digital_twin/core/inventory_mode.py`
- `greenhouse_digital_twin/core/simulator.py`
- `greenhouse_digital_twin/core/snapshot.py`
- `greenhouse_digital_twin/core/unified.py`
- `greenhouse_digital_twin/core/v1_compatibility.py`
- `greenhouse_digital_twin/core/v2_config.py`
- `greenhouse_digital_twin/core/v2_modes.py`
- `greenhouse_digital_twin/core/v2_snapshot.py`
- `greenhouse_digital_twin/core/v2_unified.py`
- `greenhouse_digital_twin/crop/__init__.py`
- `greenhouse_digital_twin/crop/growth_state.py`
- `greenhouse_digital_twin/crop/root_zone_balance.py`
- `greenhouse_digital_twin/data/__init__.py`
- `greenhouse_digital_twin/data/agc_adapter.py`
- `greenhouse_digital_twin/data/agc_evidence.py`
- `greenhouse_digital_twin/data/agc_resource_channels.py`
- `greenhouse_digital_twin/data/contracts.py`
- `greenhouse_digital_twin/data/drainage.py`
- `greenhouse_digital_twin/data/flux_adapters.py`
- `greenhouse_digital_twin/data/geometry_registry.py`
- `greenhouse_digital_twin/data/inventories.py`
- `greenhouse_digital_twin/data/inventory_projection.py`
- `greenhouse_digital_twin/data/inventory_state.py`
- `greenhouse_digital_twin/data/management_events.py`
- `greenhouse_digital_twin/data/observation_adapters.py`
- `greenhouse_digital_twin/data/physical_state.py`
- `greenhouse_digital_twin/data/schema.py`
- `greenhouse_digital_twin/data/semantic_registry.py`
- `greenhouse_digital_twin/data/v2_agc_replay.py`
- `greenhouse_digital_twin/sensors/__init__.py`
- `greenhouse_digital_twin/sensors/v2_sensor_fault_scenarios.py`
- `greenhouse_digital_twin/sensors/v2_sensor_model.py`

## 当前运行保护

当前 `--resume` 运行的 source list 和 fingerprint 保持不变。完成后，应为新运行使用经过审查的 transitive source manifest 或完整源码摘要，并验证活动模块均覆盖。

机器结果：[agc_b7_import_time_source_coverage_20261001_r1.json](../results/agc_b7_import_time_source_coverage_20261001_r1.json)
