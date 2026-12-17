# AGC B0 官方字段待确认清单

状态：`open_items_compiled_no_authoritative_resolutions_inferred`；模型仍为 `experimental / hold`。

清单包括 17 个字段级事项，其中 17 个字段存在缺失描述（涉及 91 个字段—团队缺描述项），1 个字段存在跨团队元数据差异；单位冲突字段数为 1。这些是需要官方/数据发布者确认的问题，不是本地待猜测的标签。

| 字段 | 官方名称 | 描述缺失团队 | 单位/类型差异 | 当前类别 | 待确认主题 |
|---|---|---|---|---|---|
| `compartment/mass.plant` | Mass | agrifusion | unit={"agrifusion": "kilogram", "trigger": "gram"} | `measurement` | official_description, unit_conflict, observation_availability |
| `compartment/substrate/relative_permittivity` | Relative Permittivity | agrifusion, ideas, mugrow, tomatonuts, trigger | — | `measurement` | official_description, observation_availability |
| `compartment/substrate/relative_permittivity.1` | Relative Permittivity | agrifusion, ideas, mugrow, tomatonuts, trigger | — | `measurement` | official_description, observation_availability |
| `compartment/substrate/relative_permittivity.2` | Relative Permittivity | agrifusion, ideas, mugrow, tomatonuts, trigger | — | `measurement` | official_description, observation_availability |
| `compartment/substrate/substrate_temperature` | Substrate Temperature | agrifusion, ideas, mugrow, tomatonuts, trigger | — | `measurement` | official_description, observation_availability |
| `compartment/substrate/substrate_temperature.1` | Substrate Temperature | agrifusion, ideas, mugrow, tomatonuts, trigger | — | `measurement` | official_description, observation_availability |
| `compartment/substrate/substrate_temperature.2` | Substrate Temperature | agrifusion, ideas, mugrow, tomatonuts, trigger | — | `measurement` | official_description, observation_availability |
| `dwarf_tomato/pot_area` | Pot Area | agrifusion, ideas, mugrow, reference, tomatonuts, trigger | — | `unknown` | official_description, observation_availability |
| `economics/co2_costs.per_m2` | CO2 Costs | agrifusion, ideas, mugrow, reference, tomatonuts, trigger | — | `unknown` | official_description, observation_availability |
| `economics/co2_costs.per_pot` | CO2 Costs | agrifusion, ideas, mugrow, reference, tomatonuts, trigger | — | `unknown` | official_description, observation_availability |
| `economics/fixed_costs.per_m2` | Fixed Costs | agrifusion, ideas, mugrow, reference, tomatonuts, trigger | — | `unknown` | official_description, observation_availability |
| `economics/fixed_costs.per_pot` | Fixed Costs | agrifusion, ideas, mugrow, reference, tomatonuts, trigger | — | `unknown` | official_description, observation_availability |
| `economics/heating_costs.per_m2` | Heating Costs | agrifusion, ideas, mugrow, reference, tomatonuts, trigger | — | `unknown` | official_description, observation_availability |
| `economics/heating_costs.per_pot` | Heating Costs | agrifusion, ideas, mugrow, reference, tomatonuts, trigger | — | `unknown` | official_description, observation_availability |
| `economics/lighting_costs.per_m2` | Lighting Costs | agrifusion, ideas, mugrow, reference, tomatonuts, trigger | — | `unknown` | official_description, observation_availability |
| `economics/lighting_costs.per_pot` | Lighting Costs | agrifusion, ideas, mugrow, reference, tomatonuts, trigger | — | `unknown` | official_description, observation_availability |
| `energy/co2_dosage` | CO2 Dosage | agrifusion, ideas, mugrow, reference, tomatonuts, trigger | — | `unknown` | official_description, meter_interval_or_cumulative, observation_availability |

## 处理规则

- 未获得逐字段权威证据前，不补写官方描述、不统一冲突单位、不授予写权限，也不映射进运行时。
- 对 setpoint/VIP 工作簿成员，类别只表示发布工作簿归类；逐通道权限、VIP 控制作用和可用时间仍待确认。
- 对 broad `measurement` 中可能是设备回读的字段，须确认实际状态还是命令/请求；不能仅凭名称分类为 `physical_output`。
- 对旧宽类别计量字段，区间、累计、重置、分母及边界约定必须分别确认。
- 两版技术文档如有冲突，按版本分别记录，不自动裁决；清单未将冲突伪装成已经解决。

机器可读清单：`docs/results/agc_b0_manual_confirmation_register_20260929_v1.json`。
