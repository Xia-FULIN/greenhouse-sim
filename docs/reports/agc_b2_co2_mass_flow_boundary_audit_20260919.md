# AGC B2 CO₂质量流边界审计（2026-09-19）

## 结论

审计通过，但结论是“候选边界清晰、AGC实际质量流仍未观测”，不是 CO₂施放模型已经校准。

六个 AGC 团队均提供 CO₂浓度、CO₂执行状态和累计施放分钟字段；当前发布字段未提供可直接作为瞬时 `kg CO₂ m⁻² s⁻¹` 的质量流通道。因此累计开启时间不能直接转换为实际质量流，浓度响应也不能单独辨识施放、通风、作物吸收和传感器延迟。

## 已确认的候选边界

`co2_injection_request` 是控制意图，`co2_applied_request` 是经过执行器动态后的无量纲实际请求。候选作用模型只接受后者，并输出唯一的 `co2_supply → indoor_air` CO₂质量通量；同一子步另记 `co2_dose` 资源账本。中央库存只消费 `FluxBundle.co2_mass`，没有把请求值直接当作质量流。

通风交换和作物吸收保持为不同物理来源：通风 CO₂交换由空气输运模型产生，作物吸收由作物过程产生，不能并入 CO₂注入量或重复计入。

## 数据边界

- `co2_actuation_state`：执行状态/控制边界，不是质量流。
- `co2_dosage_minutes_cumulative`：累计时间，不是瞬时质量流。
- `energy/co2_dosage`：存在字段，但其单位与区间/累计语义仍需官方确认；本审计不把它静默解释为质量流。
- `co2_concentration`：室内观测，无法单独反推出注入量。

候选参数的 delivery scale、efficiency 和 saturation 均保持 `not_AGC_calibrated`，只允许显式候选配置，不能进入 V1 默认路径。

## 后续开放项

1. 获取 CO₂阀门/流量计校准或逐区间实际 kg CO₂数据。
2. 确认 `energy/co2_dosage` 的单位、区间边界和午夜重置语义。
3. 在质量流边界明确后，再做命令—CO₂响应的连续时段和隔间留出验证。

证据结果：`docs/results/agc_b2_co2_mass_flow_boundary_audit_20260919.json`。

模型状态仍为 `experimental`，`promotion_status` 仍为 `hold`。
