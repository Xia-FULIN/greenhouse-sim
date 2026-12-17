# B3 冠层与地面凝结候选通量

日期：2026-09-18  
状态：`candidate` / `experimental` / `promotion_status=hold`  
默认：冠层、地面凝结均关闭；V1 不变。

## 本地缺口与证据边界

本地 B3 差距审计已指出，现有多节点网络覆盖玻璃及两层幕的凝结候选，但没有冠层和地面的凝结通量。GreenLight 与 Greenhouses Modelica Library 在本项目的固定参考归档中用于状态/组件边界与热质流组织参考；它们不能证明 AGC 冠层/地面有效凝结系数或本地隐藏温度。

本次扩展使用本地已有的饱和湿度差形式提出两个独立 analyst 候选系数。它不是声称复现某个上游的冠层或地面凝结原式；系数同时吸收有效传质、表面积/地面积基准等未辨识因素。

## 候选通量与守恒边界

显式设置系数时，对每个表面计算：

```text
F_cond,s = k_s × max(0, w_indoor − w_sat(T_s, p))
```

`s` 分别为 `canopy`、`floor`；`k_s` 单位为 `kg water m-2 floor s-1 / (kg water kg-1 dry air)`。每一项会：

- 以 `WaterMassFlux` 从 `indoor_air` 转至 `condensate` 边界；
- 以匹配的 `LatentHeatFlux = F_cond,s × 2.45e6 J kg-1` 将潜热转入相应冠层/地面热节点；
- 以 `PhaseChangeCoupling` 绑定相同过程 ID、来源和证据等级；
- 以 `surface_condensate_outflow` 记录同一子步的排水质量。

这版采用直接排入凝结水边界，没有新增冠层/地面液膜状态，也没有模拟再蒸发、润湿滞后或液膜热容量。玻璃和幕布液膜候选保持原状。

## 参数与默认策略

新增 `canopy_condensation_transfer_kg_m2_s_per_wratio` 与 `floor_condensation_transfer_kg_m2_s_per_wratio` 两个独立参数。默认 `None`，表示未知且过程关闭；无 AGC 或固定上游系数时不得用玻璃/幕布系数代填。显式测试值只用于合成方向与账本检查。

参数元数据位于代码级 `CANOPY_FLOOR_CONDENSATION_PARAMETER_REGISTRY`，并已加入统一索引 r4；配置闭合审计 r12 显示显式组件参数绑定从 135 增至 137。新条目记录单位、面积基准、未知范围、非 AGC 校准状态、不可辨识状态和缺参策略。历史索引 r3 与审计 r11 未覆盖。

## 验证

- 定向热湿通量测试：冠层/地面独立系数、饱和湿度阈值、空气水分移除、表面潜热增加、相变配对、排水台账和中央水量残差闭合均有断言。
- 默认空参数被登记为未知/禁用；显式候选值被标记为 `not_AGC_calibrated`、`not_identified_from_AGC_data`。
- 定向参数索引、配置闭合及多节点测试：`47 passed`。
- 全量测试：`456 passed`。
- 固定参考知识库校验：`VERIFY OK`。

## 采用建议

保留为关闭默认的 `candidate`。只有获得冠层/地面温度或独立凝结/排液证据后，才考虑辨识系数或液膜结构；仅用室内 RH/温度改善回放不足以区分通风、蒸腾、玻璃凝结与该候选过程。此工程接入不构成 AGC 校准、隐藏状态辨识或预测验证。
