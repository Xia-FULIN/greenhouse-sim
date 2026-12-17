# B7 weather forecast 时间粒度与可用性审计 r1

审计日期：2026-10-01T20:52:40.954563+00:00。状态：`forecast_artifact_quality_characterized_operational_availability_unproven`。

## 数据与校验

- `weather_forecast.csv`：23,039 行；manifest SHA-256 匹配：True。
- `weather.csv`：23,039 行；manifest SHA-256 匹配：True。
- 时间戳：23,039 个唯一、带时区的 UTC 瞬时点；与实测天气 valid-time 完全交集 23,039 行。
- UTC 时间差计数：`{"300": 23037, "3900": 1}`；非标准间隔：`[{"previous_utc": "2024-10-27T00:55:00+00:00", "current_utc": "2024-10-27T02:00:00+00:00", "elapsed_seconds": 3900.0, "expected_300s_records_between": 12}]`。非标准间隔落在欧洲夏令时回拨附近，应作为时间语义/覆盖异常核查，不据此臆断源文件损坏。

## 粒度与字段覆盖

- 温度、RH、全球辐射、风速、云量五项核心预报字段同时非空：1,919/23,039 行（8.33%）；这些行集中在本地整点。
- `radiation_sum` 非空：23,039/23,039 行；同一 valid-time 与实测 `weather/radiation_sum` 数值完全相等 5,418/23,039（23.52%）。
- `radiation_sum` 的 5 分钟全覆盖、而其他预报字段为整点稀疏，说明不能仅凭字段名/覆盖率将它们统一当作同一瞬时预报向量。这个比较只暴露语义/粒度待确认，不证明预报值错误。

## 对数字孪生验证的影响

CSV 只有 valid-time `time`，没有 issue-time、available-time 或 forecast-run/reference-time 字段。因此无法判断某条天气值在控制器读取时是否已可用，也不能做无未来信息泄漏的 operational forecast skill 评分。已有的接口拒绝未来签发时间且合成边界测试通过；这份文件不能为该接口提供真实 issue-time 输入。

建议保持该文件为独立候选情景输入；在来源方确认 issue-time、更新时间/刷新周期、各字段单位与 radiation_sum 区间/累计含义之前，不把它作为已验证运行预报。若这些元数据无法补回，B7 只能报告未来实测天气条件预测与明确标记的持久性情景，不能称 operational forecast。

机器结果：[agc_b7_weather_forecast_temporal_quality_20261002_r1.json](../results/agc_b7_weather_forecast_temporal_quality_20261002_r1.json)。模型 `experimental`，晋级 `hold`。
