# AGC weather_forecast 发布时间/版本可用性审计

## 结论
当前发布文件不足以证明这些值是控制器当时可获得的 operational forecast。文件仅有 `time`，没有 issue/publish/available 时间、预报版本或明确 lead time；channel_info 的描述也没有定义 `time` 的 forecast vintage 语义。故目前只可作为明确标记的 forecast-named 情景，不能据此报告部署可用的预报技巧。

## 数据核验
- weather_forecast：23,039 行，2024-09-03 00:05:00+02:00 至 2024-11-21 23:55:00+01:00；重复时间戳 0。
- 气温、RH、全球辐射、风速、云量等非 radiation_sum 字段合计在 1,919 个时间点有值；相邻有值时点间隔（分钟）计数：`{'60.0': 1917, '120.0': 1}`。
- radiation_sum 在 23,039/23,039 行非空；channel_info 将其描述为日累计辐射，但没有给出逐行累计/重置边界解释。
- 六队数据以外的天气表 `weather.csv` 有完整同刻记录；文件哈希均与 `docs/data_manifest.json` 匹配。详细哈希和字段范围见 JSON。

## 同刻配对差异（不是预报准确率）
| forecast 字段 | 同刻配对 n | forecast−observed 平均差 | MAE |
|---|---:|---:|---:|
| `weather_forecast/air_temperature.outside` | 1919 | -0.2106 | 0.6561 |
| `weather_forecast/relative_humidity.outside` | 1919 | 4.381 | 5.698 |
| `weather_forecast/radiation_global` | 1919 | 2.073 | 19.87 |
| `weather_forecast/wind_speed` | 1919 | 1.094 | 1.473 |

这些是相同时间标签上的描述性差值。缺少 forecast issue time/vintage 时，无法确定提前量，也不能判断是否存在未来信息泄漏；因此不得把这些数值称为 forecast RMSE 或部署性能。

## 对建模计划的影响
- 本轮基于现有数据完成语义审计，不要求新增数据，也不改任何模型输入或物理方程。
- 24 h V1/V2 条件回放中的同刻实测天气仍只是回顾性条件边界，不代表运行时可用的预报天气。
- 只有在发布字段本身提供可追溯 vintage/issue time/valid time 语义时，才可用现有文件评估按提前量分层的预报输入；当前证据不满足该条件。
- 候选状态仍为 `experimental / hold`。
