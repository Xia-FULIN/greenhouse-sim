# B1 热节点容量来源闭环审计（2026-09-28）

本报告审计当前 B7 pilot 的 base LED 与 surface-film candidate 配置；仅构造运行边界，不推进状态。它核对参数来源连接和派生数值一致性，不判断这些先验是否适用于 AGC。

空气节点容量按活动多节点热模型实际使用的公式复算：`C_air = m_dry_air × cp_air`。只有拓扑容量与派生值在记录容差内一致，才标记 `derived_match`；错配标为 `invalid`。管路节点容量必须对应 hydronic pipe 组件绑定。

| 配置 | 节点 | 审计状态 | 来源绑定状态 | 拓扑容量 | 派生容量 |
|---|---|---|---|---:|---:|
| base_led | blackout_screen | scenario_assumption | scenario_assumption | 3000.0 | — |
| base_led | canopy | scenario_assumption | scenario_assumption | 10000.0 | — |
| base_led | floor | scenario_assumption | scenario_assumption | 80000.0 | — |
| base_led | glass | scenario_assumption | scenario_assumption | 20000.0 | — |
| base_led | indoor_air | scenario_assumption | derived_match | 2921.69576997329 | 2921.69576997329 |
| base_led | pipe | scenario_assumption | scenario_assumption | 100000.0 | — |
| base_led | soil | scenario_assumption | scenario_assumption | 200000.0 | — |
| base_led | thermal_screen | scenario_assumption | scenario_assumption | 5000.0 | — |
| base_led | top_air | scenario_assumption | derived_match | 584.3391539946581 | 584.3391539946581 |
| surface_film_candidate | blackout_screen | scenario_assumption | scenario_assumption | 3000.0 | — |
| surface_film_candidate | canopy | scenario_assumption | scenario_assumption | 10000.0 | — |
| surface_film_candidate | floor | scenario_assumption | scenario_assumption | 80000.0 | — |
| surface_film_candidate | glass | scenario_assumption | scenario_assumption | 20000.0 | — |
| surface_film_candidate | indoor_air | scenario_assumption | derived_match | 2921.69576997329 | 2921.69576997329 |
| surface_film_candidate | pipe | scenario_assumption | scenario_assumption | 100000.0 | — |
| surface_film_candidate | soil | scenario_assumption | scenario_assumption | 200000.0 | — |
| surface_film_candidate | thermal_screen | scenario_assumption | scenario_assumption | 5000.0 | — |
| surface_film_candidate | top_air | scenario_assumption | derived_match | 584.3391539946581 | 584.3391539946581 |

空气容量的证据等级同时受干空气库存和 cp 参数证据约束；B7 pilot 中室内空气库存依赖显式几何/组成换算，幕上空气库存是候选先验，因此容量仍是 `scenario_assumption`，不是 AGC 实测或校准结果。玻璃、冠层、地面、土壤、双幕与管路容量虽已绑定到组件参数，仍属于情景先验。

GreenLight 与 Greenhouses Modelica Library 仅用于状态/组件结构和方程出处参考；本审计不把其默认参数当作 AGC 参数。

机器结果：[JSON](../results/agc_b1_thermal_capacity_provenance_20260928_r1.json)

模型状态：`experimental`；晋级状态：`hold`。
