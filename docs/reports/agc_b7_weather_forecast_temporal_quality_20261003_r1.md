# B7 天气预报官方时序语义与数据版本映射审计 r1

审计日期：2026-10-02T16:05:44.652842+00:00。状态：`official_update_cadence_documented_forecast_vintage_availability_unproven`。

## 数据与校验

- `weather_forecast.csv`：23,039 行；manifest SHA-256 匹配：True。
- `weather.csv`：23,039 行；manifest SHA-256 匹配：True。
- 时间戳：23,039 个唯一、带时区的 UTC 瞬时点；与实测天气 valid-time 完全交集 23,039 行。
- UTC 时间差计数：`{"300": 23037, "3900": 1}`；非标准间隔：`[{"previous_utc": "2024-10-27T00:55:00+00:00", "current_utc": "2024-10-27T02:00:00+00:00", "elapsed_seconds": 3900.0, "expected_300s_records_between": 12}]`。非标准间隔落在欧洲夏令时回拨附近，应作为时间语义/覆盖异常核查，不据此臆断源文件损坏。

## 粒度与字段覆盖

- 温度、RH、全球辐射、风速、云量五项核心预报字段同时非空：1,919/23,039 行（8.33%）；这些行集中在本地整点。
- `radiation_sum` 非空：23,039/23,039 行；同一 valid-time 与实测 `weather/radiation_sum` 数值完全相等 5,418/23,039（23.52%）。
- `radiation_sum` 的 5 分钟全覆盖、而其他预报字段为整点稀疏，说明不能仅凭字段名/覆盖率将它们统一当作同一瞬时预报向量。这个比较只暴露语义/粒度待确认，不证明预报值错误。

## 官方文档核实

优先版本 20240614_2 第 5.2 节（PDF 第 15–16 页，印刷页码 14–15）说明预报覆盖未来 7 天、预期值按小时给出；气候计算机的更新不是每 5 分钟，而是在新预报可用时更新，约每日 2–4 次，新值覆盖旧值。20240628 对照版本第 5.2 节（PDF 第 16–17 页，印刷页码 15–16）在这些时序语义上相同。两份 PDF 的 SHA-256 与机器记录中的固定值核对。

这些官方信息补足了预报产品的更新频率，但没有给出每次更新的确切 issue-time，也没有说明发布 CSV 如何保存不同 forecast vintage。归档 CSV 只有 valid-time，故无法把某一行绑定到控制器读取时可用的预报版本。尤其 CSV 的 `radiation_sum` 虽在 5 分钟网格全覆盖，官方表仍将其预期间隔标为 hourly；不得把填充密度解释成更新频率。

## 对数字孪生验证的影响

CSV 仍无法用于无未来信息泄漏的 operational forecast skill 评分。已有接口拒绝未来签发时间且合成边界测试通过；但文档所述每日更新频率不能替代记录级 available-time 或 vintage 日志。

建议将已证实的每日 2–4 次更新频率作为产品级官方语义保存，但把每行预报的可用时间与 vintage 继续标为未知。只有取得 API 拉取日志、带 issue-time 的原始版本快照或来源方对归档构造方式的确认，才可重建 operational forecast 场景并评分；否则 B7 只能报告未来实测天气条件预测与明确标记的持久性/分析者情景，不能称 operational forecast。

机器结果：[agc_b7_weather_forecast_temporal_quality_20261003_r1.json](../results/agc_b7_weather_forecast_temporal_quality_20261003_r1.json)。模型 `experimental`，晋级 `hold`。
