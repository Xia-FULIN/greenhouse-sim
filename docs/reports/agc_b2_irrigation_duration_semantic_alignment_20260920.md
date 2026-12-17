# B2 供水时长语义对齐修正（由 T7 r1 补充）

`channel_info.json` 将 `compartment/water_supply/water_flow_duration` 定义为 minute 单位的 measurement，描述为 water flow duration。当前本地注册已与该证据对齐为 `measurement`，但仍保持只读观测边界。

此前“该字段不作 shot count 解释”的表述过于确定，现由 `docs/reports/agc_t7_irrigation_rootzone_semantics_audit_20261020_r1.md` 修正：官方 PDF 内部一处称按距上次 shot 的分钟登记，另一处称按 shot 登记；六队通道又呈逐日递增整数的候选计数形态。shot-count 只能作为候选解释，尚未确认，不能直接进入默认根区库存或生成默认灌溉通量。

仍待确认：该通道究竟是 shot 计数还是分钟/时长、复位/漏报规则、有效面积分母及官方文档内部语义冲突。后续六队逐日审计还发现排液下降全部发生在同一本地日内，且完整观测日中约46%首末差为负，故不得直接按简单日累计量差分。详见 `agc_t7_rootzone_candidate_response_stop_audit_20261020_r1.md`。允许在明确标记下进行候选边界情景；V1/V2 默认行为不变，模型状态保持 `experimental`，晋级状态保持 `hold`。
