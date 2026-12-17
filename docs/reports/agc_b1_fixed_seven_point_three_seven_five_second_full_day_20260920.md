# B1 固定 7.375 秒全日边界屏幕

本次试验对六个团队执行 288 个五分钟区间的实测天气与实测执行器输出回放。内部积分步长固定为 7.375 秒，关闭自适应重试，不进行状态裁剪。

结果：六个团队均完成 288/288 个区间，未使用自适应重试，也未出现显式状态正性失败。与 7.5 秒部分失败结果结合，当前回放场景的观测边界进一步收窄为：7.375 秒全团队完成，7.5 秒出现团队/状态依赖的根区正性失败。

该结果仅支持候选内核的固定步长边界分析，不证明 AGC 预测性能、参数校准、独立留出泛化或模型晋级。模型保持 `experimental`，`promotion_status=hold`。

机器结果：[agc_b1_fixed_seven_point_three_seven_five_second_full_day_20260920.json](../results/agc_b1_fixed_seven_point_three_seven_five_second_full_day_20260920.json)
