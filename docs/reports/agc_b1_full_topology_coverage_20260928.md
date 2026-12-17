# V2 完整温室目标拓扑覆盖审计

本审计对现有 B7 pilot 配置进行只读结构核对；不推进物理状态，不为缺失的 AGC 几何、容量或隐藏温度补值。目标节点来自已批准的 B0–B8 计划。GreenLight 的状态命名和 Greenhouses Modelica Library 的组件边界仅作结构参考。

| 配置 | 拓扑覆盖 | 缺失热/空气节点 | crop 状态字段缺失 | surface-water 扩展 |
|---|---|---|---:|---|
| b7_pilot_instant_drainage | structurally_complete | 无 | 1 | partial_or_disabled |
| b7_pilot_surface_film_candidate | structurally_complete | 无 | 1 | configured |

结构完整不代表容量、几何或方程已由 AGC 数据辨识。审计中出现的节点容量继续按候选参数处理；film 水节点属于显式可选扩展。该结果不能用于校准、预测验证或晋级。
