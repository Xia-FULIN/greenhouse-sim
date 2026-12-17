# B8 权威验收快照源码时效审计

源码状态：`stale_or_incomplete_capture`；B8 `ready=false`。

注册文件 2943，匹配 2922。当前指针未修改，历史快照未重写。

入口同时检查验收标签及其绑定的 SHA-256。标签通过但文件变化、缺失、哈希非法、越界路径、空清单或已通过批次的证据未绑定，均不能放行。活动 checkpoint 没有正向准入豁免；其推进后需要新的审计快照。

| 文件 | 时效结果 |
|---|---|
| docs/site/model-explained-offline.zip | changed_since_capture |
| docs/site/model-explained-three-parts.zip | changed_since_capture |
| experiments/build_b8_authoritative_gate_capture.py | changed_since_capture |
| experiments/run_v2_agc_multinode_airflow_replay.py | changed_since_capture |
| experiments/run_v2_b7_free_run_agc_pilot.py | changed_since_capture |
| experiments\run_v2_agc_multinode_airflow_replay.py | changed_since_capture |
| greenhouse_digital_twin/audit/v2_run_closure.py | changed_since_capture |
| greenhouse_digital_twin/climate/canopy_ppfd.py | changed_since_capture |
| greenhouse_digital_twin/climate/multinode_thermal.py | changed_since_capture |
| greenhouse_digital_twin/core/simulator.py | changed_since_capture |
| greenhouse_digital_twin/data/schema_map.json | changed_since_capture |
| greenhouse_digital_twin/data/semantic_registry.py | changed_since_capture |
| greenhouse_digital_twin\climate\multinode_thermal.py | changed_since_capture |
| tests/test_b0_runtime_parameter_traceability.py | changed_since_capture |
| tests/test_b8_capture_builder.py | changed_since_capture |
| tests/test_v2_agc_multinode_airflow_replay.py | changed_since_capture |
| tests/test_v2_b7_free_run_agc_pilot.py | changed_since_capture |
| tests/test_v2_config_and_v1_adapter.py | changed_since_capture |
| tests/test_v2_multinode_thermal_flux.py | changed_since_capture |
| tests/test_v2_runtime_and_snapshot.py | changed_since_capture |
| tests\test_v2_multinode_thermal_flux.py | changed_since_capture |

## 当前阻止条件

- `b5_parameter_validation=not_passed`
- `b6_state_estimation_validation=research_candidate`
- `b7_predictive_validation=not_passed`
- `model_status=experimental`
- `promotion_status=hold`
- `authoritative_source_freshness=stale_or_invalid(21)`

当前结果只确认快照文件是否仍匹配注册版本；旧数值证据仍然是历史证据，不靠改写哈希或白名单变为当前版本验证。模型保持 `experimental / hold`。
