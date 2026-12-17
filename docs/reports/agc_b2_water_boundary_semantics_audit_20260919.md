# AGC B2 灌溉、排液与雾化边界审计（2026-09-19）

## 结论

审计通过，表示当前代码和数据适配器能够保持灌溉、排液、根区库存和雾化情景的边界分离；并不表示这些设备的现场实际流量已经被辨识。

六个团队均检查了灌溉持续时间、灌溉间隔 VIP/设定值和排液量字段。当前数据没有发现雾化、喷雾或加湿器实际输出通道，因此雾化只能由显式研究情景脉冲进入候选模型，不能从湿度残差或设定值反推。

## 已确认的边界

- 灌溉：`irrigation_duration_s` 是候选命令，`irrigation_flow_kg_m2_s` 是候选实际水流；候选通量进入 `irrigation → root_zone`，并独立记录供水资源。
- AGC 的 `water_flow_duration` 仍作为发布的观测/区间设备字段保存，不能未经确认直接转成 V2 命令、单次灌水量或逐时质量流。
- 排液：累计排液差分只生成回顾性区间平均通量；计数器下降时不记入排液，并要求重新建立基线。未知 `available_time` 时不允许在线使用。
- 根区：当前根区初始库存和水力参数仍可能是分析者先验，不是 AGC 直接观测。
- 雾化：候选模型保留水量分配、蒸发比例、潜热和液态排出账本，但实际输出缺失，状态仍为情景候选。

## 需要保留的语义冲突

当前 `semantic_registry.py` 将排液量标为 `metered_cumulative`，而 `schema_map.json` 仍标为 `measurement`；这不能自动裁决。`water_flow_duration` 也需要补充精确的字段类型、区间边界和可用时间语义。审计结果保留这些冲突，不修改原始数据、不静默统一。

详细机器结果：[JSON](../results/agc_b2_water_boundary_semantics_audit_20260919.json)。

模型状态仍为 `experimental`，`promotion_status` 仍为 `hold`。
