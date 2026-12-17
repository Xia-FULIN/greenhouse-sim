# T7 现有数据约束下的子系统建模与复杂度停止决策（r2）

本版修正供热能耗字段的证据标签；r1 保留为历史版本。模型整体仍为 `experimental / hold`，不改变 V1 数值路径。

## 供热语义修正

六队中 129888/129888 条完整记录与官方管轨公式一致；最大绝对残差 1.0e-10 MJ/m²。供热发布值是由同一行管温和主空气温度构造的派生输入代理，不是独立量热器。来源元数据仍记为 MJ / measurement；由公式支持的面积及5分钟区间解释属于本地派生语义，准确区间端点和泵运行状态仍未观测。

历史回放可以择一使用该派生区间代理，或使用管温驱动的 UA 候选通量；严禁同时加入两者。该代理不能用于独立验证交付热量、UA、热效率或设定值到供热量的因果关系。原始通道值不变。

## 子系统最低表达与停止条件

| 子系统 | 最低表达 | 隐藏结构处置 | 停止条件 |
|---|---|---|---|
| screens_and_top_air | Separate measured screen positions feed one-zone effective optical, heat-transfer, and air-exchange effects; preserve source/target and paired moisture/latent-heat bookkeeping where phase change is represented. | top-air temperature/RH, screen temperature, screen liquid-film state, permeability, effective optical area | Do not retain top-air/screen-temperature/liquid-film states unless multi-output main-zone held-window gains persist across initialization and permeability/condensation prior ranges; never fix RH failure by clipping or relaxing the state bound. |
| hydronic_heating | For historical replay, the published heating-energy series may be used as one explicitly derived pipe/air-temperature heat-input proxy. It is not independent heat-meter evidence. A pipe-temperature UA flux is a separate candidate and must never be injected alongside the proxy. | independent calorimeter or delivered greenhouse heat, validated pipe geometry and effective transfer area, pump-running state, exact interval endpoint convention | Do not claim delivered-heat or UA validation from the derived proxy. If an effective UA profile is boundary-seeking or multi-solution, report only its bounded scenario range. Do not add pipe thermal storage or radiative branches without stable held-window multi-output improvement and an independent input boundary. |
| co2_supply_and_crop_exchange | Use semantically supported interval dosage as the historical supply boundary; use the shared effective ventilation flow for exchange; keep crop uptake/respiration as one aggregate net term or scenario. | independent valve mass-flow calibration, exact interval boundary, documented midnight versus observed 07:00-08:35 reset conflict, separate crop uptake and respiration | Do not infer valve delivery from VIP/binary actuation or fit per-window crop uptake. Do not split uptake and respiration unless existing measurements make the terms identifiable; exclude or explicitly flag unresolved reset-crossing intervals for mass closure. |
| led_and_radiation | Drive lamp state from measured output in replay; compare modeled PAR to observed PAR; treat shortwave/longwave/convective heat allocation as explicit sourced scenarios. | lamp spectrum, lamp temperature, AGC electric-to-PAR/heat partition | Do not add a lamp temperature state or freely fit energy partition from indoor temperature alone. Retain more radiation bands only if PAR and thermal outputs improve jointly across held conditions. |
| crop_transpiration_and_canopy | At most one aggregate crop moisture/latent-heat exchange driven by available radiation and vapor-deficit proxies, with paired water and heat fluxes; parameters remain fixed priors/scenarios. | validated canopy temperature, LAI, leaf/stomatal resistance, transpiration ground truth | If plausible priors change the sign or ranking of T/RH/CO2 response, keep the mechanism as a scenario. Do not add tCan, dynamic LAI or stomatal submodels without stable held-out multi-output gain and independent state constraints. |
| irrigation_and_root_zone | Preserve irrigation and drainage records with their published semantics. Enable a single aggregate root-zone inventory only for intervals where water input/output mass and area basis are explicit and auditable. | duration-to-water-mass conversion, event interval boundary, calibrated substrate water content, pot count and pot-to-floor-area denominator | Until duration, delivered volume, and denominator are reconciled, do not fit root-zone capacity or silently convert duration to mass. Do not add multi-compartment soil states unless held-out drainage/water prediction and ledger closure improve robustly. |
| fogging | Mark as unobserved boundary; a no-fog case may be the reference scenario but is not a claim of observed zero fogging. | confirmed realized fogging output, fog-water delivery meter | Do not calibrate or promote nonzero fogging without a realized output or independent water/mass-balance evidence. |
| control_sensor_and_delay | For historical propagation, feed realized output only. For hypothetical operation, label the rule controller ClimateComputerSurrogate. Keep observation corrections separate from physical flux and free-run score. | raw command provenance, controller-read time, row-level sensor available time, physical timestamp latency | Do not infer controller internals or causal actuator/sensor delays from cross-correlations. Keep 0/5/10/20/30-minute delays as scenarios; defer EKF/UKF until observability, timing, and boundary semantics are established. |

## 共同边界

- Non-null coverage is not causal excitation, calibration, independent validation, or hidden-state observability.
- Evaluate T/RH/CO2/PAR and resource ledgers jointly; preserve failures and common-window coverage.
- External library parameters remain priors/scenarios, not AGC-calibrated values.
- Do not change V1 defaults or promote candidates on implementation tests alone.
- 供热代理与管温 UA 通量互斥；该字段的源 metadata 类型 measurement 与本地 derived-proxy 解释并列保留。
- GreenLight 与 Greenhouses Modelica Library 提供方程/组件结构参考，不提供 AGC 参数校准证据。

证据来源：`agc_t7_component_data_support_audit_20261020_r2`、`agc_t7_heating_input_provenance_20261020_r1` 及各组件矩阵中列出的既有审计。
