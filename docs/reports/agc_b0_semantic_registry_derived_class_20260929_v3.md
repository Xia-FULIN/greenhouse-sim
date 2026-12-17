# AGC B0 发布字段语义注册表 v3：derived 类别补充

本版本仅处理官方元数据明确标注 `type=calculation` 的宽类别缺口；不推断具体公式、核算周期、面积/植株归一化、计量区间，也不映射到运行时。模型仍为 `experimental / hold`。

83 个发布字段中，9 个字段现在归为 `derived`；`unknown` 由 v2 的 14 个降至 5 个。原 v1/v2 保留，`schema_map.json` 未修改。

| 类别 | 字段数 |
|---|---:|
| `derived` | 9 |
| `disturbance` | 5 |
| `measurement` | 39 |
| `metered_cumulative` | 1 |
| `physical_output` | 4 |
| `setpoint` | 10 |
| `unknown` | 5 |
| `vip` | 10 |

derived 包括 `dwarf_tomato/pot_area` 和成本 calculation 字段。官方类别支持“这是计算/派生字段”，经济公式只能辅助概念理解；字段与公式的逐项对应、时间范围及分母仍待确认。

机器注册表：`docs/results/agc_b0_published_semantic_registry_20260929_v3.json`。
