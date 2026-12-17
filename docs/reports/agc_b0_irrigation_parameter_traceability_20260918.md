# B0 补充：灌溉候选参数与情景输入追溯

日期：2026-09-18  
状态：本次接入的灌溉候选配置追溯通过；B0 全局仍为部分完成。

## 审计结果

将 B7 新接入的灌溉候选执行器配置逐项绑定到既有参数注册表，不修改 V1 参数值和默认行为：

| 稳定参数 ID | 本地字段 | 单位 / 面积基准 | 本次情景值 | 注册表来源 |
|---|---|---|---:|---|
| `agc.v2.irrigation.max_flow_kg_m2_s` | `max_flow_kg_m2_s` | kg m⁻² s⁻¹ / floor area | 1e-4 | `parameter_registry_v1.json#parameters[37]` |
| `agc.v2.irrigation.max_duration_s` | `max_duration_s` | s / 不适用 | 900 | `#parameters[36]` |
| `agc.v2.irrigation.response_time_constant_s` | `response_time_constant_s` | s / 不适用 | 0 | `#parameters[38]` |
| `agc.v2.irrigation.efficiency` | `efficiency` | 1 / 不适用 | 0.5 | `#parameters[35]` |
| `agc.v2.irrigation.saturation_flow_fraction` | `saturation_flow_fraction` | 1 / 不适用 | 0.8 | `#parameters[39]` |

这些是显式分析者情景值，不是来源表给出的 AGC 现场值；来源表的上下界是历史工程边界，不是统计置信区间或后验范围。执行器初始剩余脉冲 0 s 另作为状态初始化证据记录，不伪装成模型参数。

可选 30 s 脉冲另外有稳定情景输入 ID `agc.v2.pilot.irrigation_scenario_pulse_s`。它在默认配置中为 0，仅被指定情景打开；不从 AGC 的 `water_flow_duration` 计量字段推导。默认零脉冲和假设脉冲使用相同的五个物理参数绑定。

机器审计：[参数追溯结果 JSON](../results/agc_b0_irrigation_parameter_traceability_20260918.json)；复跑入口：[audit_b0_irrigation_parameter_traceability.py](../../experiments/audit_b0_irrigation_parameter_traceability.py)。审计检查两个情景的稳定 ID 唯一性、源行/参数名/单位/边界、运行值映射、证据等级和默认关闭策略；本次 **5 个物理参数 ID + 2 个情景输入实例通过，错误数为 0**。

## 边界

该检查只关闭新接入灌溉配置的追溯缺口，不代表整个仓库已拥有统一、无重复、全配置覆盖的参数登记表；其他运行模式和参数族仍按既有 B0 审计报告处理。它也不证明流量先验合理、根区动态可辨识或自由运行预测有效。模型状态仍为 `experimental`，晋级状态仍为 `hold`。
