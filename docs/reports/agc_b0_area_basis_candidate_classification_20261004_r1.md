# B0 发布字段面积基准候选分类（非运行时采纳）

本审计按 83 个官方发布字段逐项读取字段单位和路径，只回答“单位是否明示面积分母”，不推断玻璃温室地面面积、传感器面积、时间可用性或写入权限。已有语义注册表与 `schema_map.json` 均未修改。

| 候选面积基准 | 字段数 | 含义/边界 |
|---|---:|---|
| `area_normalized_reference_unspecified` | 8 | 单位明确有面积分母，但地面/传感器参考面积未知。 |
| `not_applicable` | 62 | 单位不含面积分母；对 g/m³ 保留体积基准。 |
| `per_area_as_named_in_source_path` | 4 | 官方路径标记 per_m2，分母定义仍需查证。 |
| `per_plant` | 1 | 官方单位明确为 m²/plant，不等同温室地面面积。 |
| `per_pot_as_named_in_source_path` | 4 | 官方路径标记 per_pot，盆到地面面积换算未知。 |
| `unknown` | 4 | 单位/路径不能确定分母；保持未知。 |

## 审计结果与限制

- 单位明确为 °C、ppm、%、时间、角度、体积浓度、导电率等的字段可标注候选 `not_applicable`，不能再与未知面积分母混为一类。
- 含 m²、cm² 分母的通量/密度单位只证明有面积归一化，不证明该面积就是 AGC compartment floor area。
- 官方路径的 `.per_m2` / `.per_pot` 只作中等置信候选，不用于面积换算或控制/物理模型。
- 单位冲突、缺失单位、总量单位（如 kWh、MJ、kg）和未注明归一化的 µmol 值均保留 `unknown`。
- 所有 83 行仍是审计元数据，不新增规范字段映射；可用时间、控制器读时、区间边界和官方写入权限仍开放。

检查：

- `all_registry_fields_retained_once`: `True`
- `source_release_manifest_matches`: `True`
- `all_candidates_are_non_adopting`: `True`
- `existing_registry_area_basis_not_overwritten`: `True`
- `conflicting_or_unresolved_units_remain_unknown`: `True`

状态：模型 `experimental`，晋级 `hold`。
