# B7 天气预测文件覆盖审计

审计对象为仓库中的 `autonomous_greenhouse_challenge4_timeseries/timeseries/weather_forecast.csv`，未将其值回填到实测天气，也未假定它具有控制器可用时间。

文件包含 23,039 行和天气预测字段，但温度、相对湿度、全球辐射、风速及云量的非空覆盖率均为 **8.33%**；`radiation_sum` 为 100%。文件只有物理时间列，没有预测发布时间、`available_time` 或 issue-time 字段。预测时间戳与实测天气时间戳完全相交，因此仅凭该文件不能判断这些值是在控制器读取时已经可用，还是事后导出的预测/回放资料。

结论：该文件可以作为候选预测源的原始证据，但不能直接作为已验证的 AGC operational forecast。仍需预测发布时间语义、来源说明和 forecast skill 验证。模型保持 `experimental`，`promotion_status=hold`。

机器结果：[agc_b7_weather_forecast_file_coverage_audit_20260919.json](../results/agc_b7_weather_forecast_file_coverage_audit_20260919.json)
