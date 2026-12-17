# B1 固定 7 秒全日边界屏幕

本次试验对当前 V2 多节点回放执行六团队、288 个五分钟区间的实测天气与实测执行器输出回放。内部积分步长固定为 7 秒，关闭自适应重试，不进行状态裁剪。

结果：六个团队（`tomatonuts`、`mugrow`、`agrifusion`、`reference`、`ideas`、`trigger`）均完成 288/288 个区间；没有使用自适应重试。

这说明在当前参数和回放场景下，固定 7 秒可以完成该全日数值屏幕。与相邻证据合并后，当前已观察到的边界为：5 秒和 7 秒全团队完成，7.5 秒为部分团队完成且出现显式根区水库存正性失败，10 秒存在失败。

该结果只属于数值稳定性/状态边界证据，不证明方程、参数或隐藏状态已经通过 AGC 预测验证，也不支持模型晋级。模型仍为 `experimental`，`promotion_status=hold`。

机器结果：[agc_b1_fixed_seven_second_full_day_20260919.json](../results/agc_b1_fixed_seven_second_full_day_20260919.json)
