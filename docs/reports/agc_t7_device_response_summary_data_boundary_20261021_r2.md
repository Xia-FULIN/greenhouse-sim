# T7 补充设备响应汇总表的数据边界审计（r2）

状态：`manifest_verified_semantics_and_lineage_unresolved_excluded_from_identification`；模型保持 `experimental / hold`。本次只读检查当前数据包中的两个 `device_response_*` CSV、manifest 和仓库内既有消费者；没有改原始文件、拟合参数或运行温室模拟。

| 文件 | 数据形态 | 核验缺口 |
|---|---|---|
| `timeseries/device_response_outdoor_temperature_change.csv` | 7 行非空数值、5 个空单元格；列为设备名称 | 无行条件标签、时间戳、单位、样本/事件ID或不确定度定义 |
| `timeseries/device_response_outdoor_temperature_profile.csv` | 8 个温度分箱（Tout 数值范围 4.92–27.26） | 无逐记录时间、分箱样本分母、统计定义、单位或不确定度 |

两个文件均与当前 manifest 的 SHA-256 和大小匹配（True）。这只确认文件身份，不证明这些摘要是原始测量，也不补足生成 lineage。仓库内 T1–T3 审计已将其归为补充响应摘要、生成来源未解决；现有消费者也明确称 profile 为无原始命令时间戳的派生摘要，且不把描述性滞后视为执行器延迟校准。

因此，不能用这些表拟合执行器延迟/时间常数、动作增益或 AGC 参数，也不能计入预测验证分数；它们不构成增加执行器动态复杂度的证据。只在当前已有材料中找到指标定义和生成链时才重新评估。若无法恢复，就排除在模型拟合与验证之外，将执行器动态留作明确标注的情景。

机器可读结果：`docs/results/agc_t7_device_response_summary_data_boundary_20261021_r2.json`。该结论是数据可用性边界，不证明设备不存在动态响应。
