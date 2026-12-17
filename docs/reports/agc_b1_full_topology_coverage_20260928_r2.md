# V2 完整温室目标拓扑覆盖审计

> 已被 [r3 作物模型专属状态审计](agc_b1_full_topology_coverage_20260928_r3.md)取代。本版错误地把低阶 biomass 状态当成所有作物模型的共同必需状态；当前 pilot 使用 Vanthoor Chapter 9 碳水库状态。请勿将本版“crop 状态缺失”结论用于当前状态判断。

本审计对现有 B7 pilot 配置进行只读结构核对；不推进物理状态，不为缺失的 AGC 几何、容量或隐藏温度补值。目标节点来自已批准的 B0–B8 计划。GreenLight 的状态命名和 Greenhouses Modelica Library 的组件边界仅作结构参考。

| 配置 | 热/空气拓扑覆盖 | 节点缺失 | 缺失 crop 状态 | surface-water 扩展 |
|---|---|---|---|---|
| b7_pilot_instant_drainage | structurally_complete | 无 | crop_biomass_kg_m2 | partial_or_disabled |
| b7_pilot_surface_film_candidate | structurally_complete | 无 | crop_biomass_kg_m2 | configured |

两种 pilot 拓扑都包含完整热/空气节点集合，但状态检查发现 `crop_biomass_kg_m2` 未初始化；它保持 unknown，审计不补零或外推。结构覆盖不代表容量、几何或方程已由 AGC 数据辨识；film 水节点属于显式可选扩展。该结果不能用于校准、预测验证或晋级。

参考差异与本地决策：Greenhouses Library 的 `Air_Top` 将幕上空气描述为低热容量节点，并在其实现说明中按热幕关闭情形建模；本地目标按 B0–B8 的固定拓扑要求始终保留 `top_air`，幕位只改变交换/阻隔关系，不切换节点集合。这是有意的架构适配，不是逐字移植。GreenLight 的 `tTop/tCovIn/tThScr/tFlr/tCan` 仅用于状态语义和方程溯源；其单一 `tThScr` 命名不能证明 AGC 的双幕结构，双幕节点以本地官方设备证据为准。Greenhouses Library 的 `Air_Top.mo`、`Cover.mo` 等端口化组件是连接边界参考；未复制其 Modelica 类、参数或求解器。
