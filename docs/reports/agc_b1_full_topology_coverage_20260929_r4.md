# V2 完整温室目标拓扑覆盖审计

本审计对现有 B7 pilot 配置进行只读结构核对；不推进物理状态，不为缺失的 AGC 几何、容量或隐藏温度补值。目标节点来自已批准的 B0–B8 计划。GreenLight 的状态命名和 Greenhouses Modelica Library 的组件边界仅作结构参考。

| 配置 | 热/空气拓扑覆盖 | 节点缺失 | 缺失 crop 状态 | surface-water 扩展 |
|---|---|---|---|---|
| b7_pilot_instant_drainage | structurally_complete | 无 | 无 | partial_or_disabled |
| b7_pilot_surface_film_candidate | structurally_complete | 无 | 无 | configured |

两种 pilot 拓扑均包含完整热/空气节点集合；其活动作物模块为 Vanthoor Chapter 9 碳水库模型，所需的六个 Chapter 9 状态、采收累计量和 canopy LAI 均已显式初始化。该模型不使用另一种低阶作物模型的 `crop_biomass_kg_m2` 字段，因此审计按活动模型检查状态包，避免把另一种模型的状态误报为缺失。结构覆盖不代表容量、几何或方程已由 AGC 数据辨识；film 水节点属于显式可选扩展。该结果不能用于校准、预测验证或晋级。
