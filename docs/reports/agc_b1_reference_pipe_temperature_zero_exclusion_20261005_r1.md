# B1 Reference 管温零值与候选热通量缺席审计

## 结论

在 near-saturation 重放的 UTC 2024-10-15 00:00–00:50 窗口中，Reference 原始 CSV 的当地时间为 02:00–02:50（UTC+02），共 11 个五分钟采样点。`compartment/heating_lower_circuit/pipe_temperature` 在这 11 个点均为数值 `0.0`。

V2 回放初始化 [`v2_agc_replay.py`](../../greenhouse_digital_twin/data/v2_agc_replay.py) 默认采用 `exclude_exact_zero_as_suspected_sentinel`：精确零被标记为“疑似哨兵”，不会进入隐藏管温状态。[`OptionalMeasuredPipeHeatFluxGenerator`](../../greenhouse_digital_twin/climate/pipe_heat.py) 在没有可用的实际管温状态时省略管道显热通量。因此 r5 中没有 `heating.pipe_to_air_convection` ledger 边，与输入处理路径一致。

## 证据与边界

- 官方技术文档 v20240614_2：第 14 页称管温是混水阀后传感器测得的实际水温；第 16 页列出 `Temperature rail pipe`、单位 °C、5 分钟间隔；第 24 页说明供热成本依据管温与温室空气温差计算，且仅在 heating pipe on（pump running）时适用。文档**没有**说明 `0.0` 是缺失码、停泵状态码或有效的 0°C 测量。
- 官方技术文档 v20240628 的对应条款未发现针对 `0.0` 的编码定义；配套 FAQ 也未找到该字段零值语义说明。两版资料对照不能替代数据发布端的字段编码确认。
- 原始数据：[`reference.csv`](../../autonomous_greenhouse_challenge4_timeseries/timeseries/reference.csv)；其哈希由 B8 当前捕获登记。
- 官方文件：[20240614_2](../../challenge%20documents/Greenhouse%20experiment%20technical%20document%20v20240614_2.pdf)、[20240628](../../challenge%20documents/Greenhouse%20experiment%20technical%20document%20v20240628.pdf)、[FAQ 20240628](../../challenge%20documents/Answers%20to%20FAQ%20v20240628.pdf)。
- 候选回放结果：[`near-saturation consumed-flux ledger r5`](../results/agc_b1_reference_near_saturation_flux_ledger_20261005_r5.json)，记录 10 个已完成区间和 `pipe_to_indoor_air_heat_edge_present_in_replay=false`。
- 解释：该结果说明候选 V2 数据策略将这段时间的零值排除，因而没有计算管道热通量。它**不**证明实际管温为 0°C，也不证明真实管道没有向温室供热；零值究竟是缺失哨兵、设备状态编码还是有效测量，仍需依据 AGC 字段官方语义确认。
- 本审计未改变物理方程、传感器数据、零值策略或参数；不构成管道热模型校准、热量辨识或预测验证。下一步需要 AGC 数据字典/发布者确认零值语义，且需要泵/流量或可信供热状态，才能判定管道热交换是否应激活。`model_status=experimental`，`promotion_status=hold`。
