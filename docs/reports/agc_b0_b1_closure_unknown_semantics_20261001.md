# B0/B1 运行闭合审计：未知项适用性复核

## 结论

闭合审计当前把两种不同的问题压进同一个 `unknown` 统计：

1. AGC 资料本身未给出的全局参数；
2. 当前配置实际启用的方程是否缺少必需输入。

复核的三个配置中，活动组件声明只需要 `air_volume_m3` 和 `floor_area_m2`。`cover_area_m2`、`canopy_area_m2`、`pipe_heat_transfer_area_m2`、`screen_effective_area_m2` 和 `vent_effective_area_m2` 确实仍是 AGC 全局未知，但在这三个配置的组件合同中没有被声明为必需几何。它们应继续留在全局未知清单，不宜因此被解释为每个运行配置都存在活动缺参。

这主要是审计报告的适用性分类和计数问题，并非已证实的“候选门禁错误放行”：代码另行检查组件声明的必需几何，且对启用参数的来源也有单独门禁。

## 可复现证据

| 配置 | 闭合状态 | Unknown 数 | 必需几何 | 相关条件参数 |
|---|---|---:|---|---|
| `base_led` | `review_required` | 16 | `air_volume_m3`, `floor_area_m2` | 雾化关闭；管道凝结关闭且传质系数为 `None` |
| `fogging_scenario` | `review_required` | 16 | 同上 | 雾化开启，但选用 `initial_air_temperature` 限幅，缺失空气热容量不被该分支读取 |
| `pipe_condensation_candidate` | `review_required` | 14 | 同上 | 显式提供凝结系数；原先重复出现的两条空系数 finding 消失 |

动态重建了以上三个配置并运行只读闭合审计，没有推进状态。`fogging_effect.py` 中只有 `latent_cooling_equilibrium` 路径明确要求 `indoor_air_thermal_capacity_j_m2_k`；复合能量限幅则要求其等于中央求解器空气容量。当前配置的 `initial_air_temperature` 路径只按湿度比剩余饱和容量限幅，不读取该参数。

管道凝结参数在关闭状态下同时出现在组件与模型参数注册表中，均为 `None`，所以一份参数被计为两条 unknown。显式启用凝结候选并给出系数后，两条都会从 unknown 统计中消失；不能据此认为模型已得到 AGC 校准。

## 对当前报告的影响

- `_evidence_status(None, ...)` 一律返回 `unknown`，不判断所属功能是否启用。
- `audit_v2_run_closure` 会输出带来源的全局几何字段，但不会将其与当前 `required_geometry_fields` 匹配后再归类。
- 嵌套参数绑定审计不区分 disabled、未被选中方程分支使用、以及 enabled-but-missing。
- `review_required` 会包含所有 unknown、scenario assumption、conflict 和 invalid findings。因此该状态仍然适合表达“需要人工审查”，但当前 `unknown` 总数不能直接当成“活动配置缺失输入数”。

## 建议修订（尚未改运行时代码）

将“证据状态”和“本配置适用性”分成两个维度，而不是把全局未知改成 `N/A`：

- 全局证据仍记录 `unknown`；配置层另记 `active_required`、`inactive_not_required`、`disabled` 或 `unresolved_active`。
- 活动几何字段从组件合同推导。被声明为必需但缺失/无证据的字段继续阻止候选闭合。
- 参数适用性依据明确的模型模式和所选方程分支判定。禁用参数可标记 `disabled`；分支未消费的参数标为 `inactive_not_required`；活动分支缺参仍为 `unresolved_active` 并保持拒绝。
- 以稳定 `parameter_id` 汇总重复绑定，同时在细节中保留所有所属组件路径。
- 即使移除不适用项，其他真实未知和情景先验仍可让状态保持 `review_required`；`experimental` 与 `promotion_status=hold` 不变。

本次只交付证据审计，不改导入中的运行时代码：B7 最终结果文件不存在，检查点最后写入时间为 11:00:54，其中 Agrifusion 和 Ideas 各完成 4 个起点，Mugrow 仅记录 1 个起点且标记 `in_progress`。11:07 的相邻进程查询结果不一致：`Get-Process` 间歇未返回该 PID，但 `Win32_Process` 仍列出原创建时间的 PID 4380。故无法确认它已退出还是停滞；当前证据只支持“结果未完成、检查点未见新进度”。在核对启动命令、进程状态和检查点兼容性前，不编辑运行时代码或重启任务。

机器可读细节：[agc_b0_b1_closure_unknown_semantics_20261001.json](../results/agc_b0_b1_closure_unknown_semantics_20261001.json)

模型状态仍为 `experimental`，晋级状态仍为 `hold`。
