# T7 候选参数—运行配置交叉核对

本审计逐个核对 V2 候选 `configuration_payload` 中的 `parameter_bindings`：字段路径是否存在、声明运行值是否与序列化模块值一致、缺失值是否有显式禁用语义，以及元数据策略字段是否齐全。它不执行物理仿真。

来源配置审计文件 SHA-256：`9738715712d473690d0abdbf7d1f3d6998fdd3c27a3b82af1d3a6fb2234d565d`。模型状态保持 `experimental / hold`。

| 配置 | 组件 | 声明数/唯一参数 | 路径缺失 | 数值不一致 | 含糊空值 | 冲突 ID | 运行 payload SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---|
| base_led | 11 | 195/184 | 0 | 0 | 0 | 0 | `309f3dd105449ca7265587795e17fc71493941c0ef867b9cc24e3ca6d8da83f3` |
| irrigation_scenario | 11 | 195/184 | 0 | 0 | 0 | 0 | `309f3dd105449ca7265587795e17fc71493941c0ef867b9cc24e3ca6d8da83f3` |
| fogging_scenario | 11 | 195/184 | 0 | 0 | 0 | 0 | `35e92f2e45e7d1b057ebaf019ea7e389fffa3822ab4f686cc5a239a583c993b5` |
| surface_film_candidate | 11 | 200/189 | 0 | 0 | 0 | 0 | `8ead57b72be01df22dfb0c6770c4d9333704b26db2e2df3164bde16a48a00869` |
| pipe_condensation_candidate | 11 | 195/184 | 0 | 0 | 0 | 0 | `e8fc2e0257c60337bde7f7f75f8d4661c076376d6892925091d64f1915b8f1bf` |

完全相同的重复登记视为嵌套配置与顶层审计索引的重复展示，不作为参数冲突；不同定义才计入冲突。


## 元数据字段缺失

- `base_led`：所检查元数据字段齐全。
- `irrigation_scenario`：所检查元数据字段齐全。
- `fogging_scenario`：所检查元数据字段齐全。
- `surface_film_candidate`：所检查元数据字段齐全。
- `pipe_condensation_candidate`：所检查元数据字段齐全。

## 判读

- The audit compares component configuration_payload values and their parameter_bindings; it does not execute fluxes or prove equations are physically valid.
- An explicit None is accepted only for a parameter declared inactive_by_configuration or not_configured_unknown_disabled; it does not mean zero.
- A resolved binding proves the declared local field path and serialized value agree, not that the value is AGC-calibrated or identifiable.
- Prior bounds absent with a non-empty prior_range_status are disclosed as unavailable/point-scenario; they are not inferred from engineering limits.
- Closure status review_required remains expected where geometry, hidden state, or scenario assumptions are not supported by current AGC observations.

逐参数结果见配套 JSON。该配置闭合仍不等于预测验证或复杂度晋级。
