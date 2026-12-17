# AGC B0 参数元数据覆盖层收口审计 r1

日期：2026-09-30  
范围：参数元数据的来源登记、显式未知分类与人工待确认项  
模型状态：`experimental`；`promotion_status=hold`

## 结论

最新参数缺口登记 r21 在其覆盖范围内，将所有 286 条索引记录、3,387 个元数据字段分类为 `present`、`explicit_unknown_or_unavailable` 或 `explicit_not_applicable`；未登记字段、未解决分类和覆盖层冲突均为 0。其含义是“元数据状态已经登记/分类”，**不是所有参数已知、来源充分、可辨识、已校准或可作为运行默认值**。

同一证据组的原始完整性快照 r4 仍显示来源注册表本身的许多字段缺失，例如逐参数来源版本 67/286、evidence level 235/286、calibration status 130/286、identifiability status 36/286、prior 状态 34/286、default policy 18/286、initialization policy 9/286、fallback policy 10/286。它在时间上先于 r21 的后续 overlay；两项审计回答的问题不同，不能把 r21 的显式未知/不适用分类描述成这些信息已被科学证据补齐。

B0 仍未关闭：独立人工确认登记有 17 个未解决项、91 个团队—字段描述缺口、1 个元数据差异和 1 个单位冲突。对无法由权威资料解决的事项，应保留 unknown/unavailable 与影响说明，而不能为追求数值齐全而推断。

## 核验数据

### r21 元数据缺口登记

- 286 条注册索引记录，193 个不同非空参数名；
- 3,387 个字段状态：`present=1,745`、`explicit_unknown_or_unavailable=706`、`explicit_not_applicable=936`；
- `unregistered_field_occurrences=0`；286/286 行无未登记字段；
- 未解决字段状态与 overlay 冲突计数均为 0；
- 输出状态为 `open_action_register_no_registry_mutation`，明确没有修改规范注册表、模型参数、运行默认值或验收阈值。

因此，这是一项“覆盖层状态登记收口”结果，不是 B0 关闭证据。706 项明确未知/不可用，尤其不能传递为有数值先验；情景上下界不等同统计先验，上游来源级版本也不会自动继承为逐参数来源版本。

### 原始注册元数据快照 r4

输入快照覆盖 14 个 source registry、286 条记录和 193 个不同名称。字段现状：

| 字段 | present | 明确未知/不适用 | missing |
|---|---:|---:|---:|
| local model field | 52 | 0 | 234 |
| unit | 208 | 0 | 78 |
| area basis | 41 | 43 not applicable | 202 |
| explicit value | 110 | 0 | 176 |
| source | 189 | 0 | 97 |
| row-level source version | 67 | 0 | 219 |
| evidence level | 235 | 0 | 51 |
| calibration status | 98 | 32 unknown | 156 |
| identifiability status | 36 | 0 | 250 |
| prior-range status | 13 | 21 unknown | 252 |
| default allowed | 18 | 0 | 268 |
| initialization policy | 9 | 0 | 277 |
| fallback policy | 10 | 0 | 276 |

该快照按登记行原始字段分类；r21 则把后续逐项证据 overlay 纳入状态闭合。因此 r4 的 missing 计数并未被 r21 反证，而是揭示了规范来源注册表与覆盖层解析状态之间的差距。

### 人工确认队列

`agc_b0_manual_confirmation_register_20260929_v1.json` 仍为 `open_items_compiled_no_authoritative_resolutions_inferred`：17/17 项 unresolved，其中官方字段描述缺口涉及 91 个团队—字段对；含 1 项元数据差异、1 项单位冲突，并涉及观测可用时间以及计量区间/累计语义。该登记未采用任何运行时映射。

## 来源一致性检查

重新计算 r21 引用的 9 份 evidence overlay 与输入快照 r4 的 SHA-256，共 10/10 匹配。机器审计结果及人工确认登记本身的 SHA-256：

| 证据 | SHA-256 |
|---|---|
| `docs/results/agc_b0_parameter_metadata_gap_register_20260930_r21.json` | `5DE43CAF6AFEB06BBEBD30EF6A8AFBCCC84422DA1A8BEB290874446C9D6FCD73` |
| `docs/results/agc_b0_all_registry_metadata_completeness_20260930_r4.json` | `4A206026794926C67A6ABDF2ED7FD44198980E50C45003E854B94E252F91C987` |
| `docs/results/agc_b0_manual_confirmation_register_20260929_v1.json` | `4563E6FB62045A469FBBEFE1CA81FD6B51108A15F8C8E3485A89F71B37BCBA58` |

## 下一步与验收边界

1. 继续维护逐项人工确认队列；只有可引用的官方证据才解决冲突，否则保留 unknown/unavailable。
2. 对进入每个 B1 代表配置的活动参数，分别核对单位、面积基准、来源/版本、证据等级、数值含义、可辨识性、初始化、fallback 和 default policy；不能用全局 286 行状态替代配置级参数闭合。
3. 把 706 个明确未知/不可用字段作为显式建模限制和影响列表；不得将未知先验当作可采样范围。
4. 后续若更新规范注册表或覆盖层，应另存版本并重新计算哈希；本报告不改原始数据、V1 基线、运行参数或验收阈值。

本审计只处理元数据语义与证据登记；不验证方程、参数物理正确性、参数可辨识性或预测性能。
