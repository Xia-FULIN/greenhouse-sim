# AGC B7 窗口起始天气持久化自由运行候选（2026-09-19）

## 结论

六个团队各连续运行 12 个五分钟区间，共 1 小时。每队只使用窗口起点天气向量，并将同一向量用于控制边界和物理扰动；后续执行器输出由候选动态生成。六队均完成 3,600 个 1 秒子步，最大绝对守恒残差约为 `1.60×10^-9–1.76×10^-9`。

该结果关闭了“候选自由运行是否会误用未来天气向量”的工程审计问题，但不是可部署天气预报验证。历史设定值仍作为候选日程输入，设定值的未来可用时间没有被 AGC 数据证明。

## 机器审计

- 每队天气输入向量数：1。
- 天气证据：`scenario`，在窗口起点预声明可用。
- 第一段之后的执行器：候选动态状态，不再用未来实测执行器输出替换。
- 每个区间均保留命令、执行器状态、天气证据、通量/守恒残差和隐藏状态诊断。
- `model_status=experimental`，`promotion_status=hold`。

机器结果：[agc_b7_six_team_weather_persistence_free_run_20260919_r2.json](../results/agc_b7_six_team_weather_persistence_free_run_20260919_r2.json)。
机器审计：[agc_b7_weather_persistence_free_run_audit_20260919.json](../results/agc_b7_weather_persistence_free_run_audit_20260919.json)。
