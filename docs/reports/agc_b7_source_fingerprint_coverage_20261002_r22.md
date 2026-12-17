# B7 运行源码指纹覆盖审计

- 运行指纹：`2c4c7c7608c90be40fe2c7b98b2f6e2c8adfe642406369fb73fd2a6a4de7a135`
- 检查点 SHA-256：`09dc7d043f1c5c4f84fbd7d869b28b672f9c659930d14936d51e85febaf43036`
- 已声明 Python 源文件：7 个
- AST 保守本地导入闭包：107 个
- 闭包中未列入检查点哈希：100 个（需逐个确认，包含静态过量项）
- 已登记文件与当前工作区哈希不一致/缺失：3 个

## 已确认遗漏

已哈希的 `greenhouse_digital_twin/core/v2_runtime.py` 导入 `audit/v2_run_closure.py` 并调用它生成闭合审计指纹；该审计模块未在当前检查点的源哈希清单中。B7 pilot 还直接导入多个没有登记哈希的通量、执行器、控制器和传感器实现，包括 `composite_flux.py`、`hydronic_pipe.py`、`multinode_thermal.py`、`climate_computer.py` 和 `v2_sensor_model.py`。这构成明确的复现实验来源覆盖缺口；不能仅凭这项审计声称本轮数值已经因此改变。

## 静态闭包未登记文件

AST 导入追踪会保守纳入包初始化文件、重导出和可选模块，因此下列完整集合是待核验候选，不等同于实际运行时加载模块清单：

- `experiments/__init__.py`
- `experiments/audit_b7_source_fingerprint_coverage.py`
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

## 对当前运行的限制

当前 B7 检查点使用固定 `run_fingerprint` 和 `--resume`。现在修改其 `SOURCE_PATHS` 会改变指纹、破坏严格续跑匹配，因此本次只补来源审计，不改运行合同或现行进程。完成当前运行后，下一次 B7 运行应纳入审计后的源依赖清单（或完整源码快照摘要），并用测试保证活动导入实现均可追溯。动态导入仍需单独审查。

机器结果：[agc_b7_source_fingerprint_coverage_20261002_r22.json](../results/agc_b7_source_fingerprint_coverage_20261002_r22.json)
