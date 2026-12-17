# AGC B3 水网络候选组合审计（2026-09-19）

## 结论

六个团队各运行一个显式候选场景：30 s 灌溉脉冲、5 s/min 雾化脉冲，并保留候选蒸腾、幕间水汽交换和共享通风。审计确认以下水路径可以在同一 `FluxBundle`/中央求解器中同时存在且不混用：

`irrigation → root_zone`、`root_zone → indoor_air`、`fogging → indoor_air`、`fogging → drainage`、幕间空气交换以及 `indoor_air → outdoor_air` 通风水汽输运。

六个团队均通过，水量守恒残差低于 `1e-7 kg m⁻²` 的候选运行阈值。该结果是运行组合和账本结构验证，不是 AGC 灌溉/雾化实际输出验证。

## 证据边界

- 灌溉和雾化输入是显式研究情景，不是 AGC 实测动作。
- 根区初始库存仍是先验；排液字段的类型、区间边界和可用时间语义仍未完全闭合。
- 雾化液态部分进入排液边界，蒸发部分进入室内空气，并分别保留水量路径。
- 运行通过不代表根区水力参数、蒸发比例或通风参数已经校准。

机器结果：[JSON](../results/agc_b3_water_network_candidate_audit_20260919.json)。模型仍为 `experimental`，`promotion_status` 仍为 `hold`。
