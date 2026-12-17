# B1 固定 7.25 秒全日边界屏幕

本次试验在六个 AGC 团队上执行 288 个五分钟区间的实测天气与实测执行器输出回放。内部积分步长固定为 7.25 秒，关闭自适应重试，不进行状态裁剪。

结果：六个团队均完成 288/288 个区间；没有自适应重试，也没有出现显式状态正性失败。

与相邻屏幕合并后，当前回放场景的数值证据为：固定 5 秒、7 秒和 7.25 秒全团队完成；7.5 秒为部分团队完成并出现根区水库存正性失败；10 秒存在失败。该结果仍是候选内核的数值边界证据，不是 AGC 预测验证，也不支持模型晋级。

模型保持 `experimental`，`promotion_status=hold`。

机器结果：[agc_b1_fixed_seven_point_two_five_second_full_day_20260919.json](../results/agc_b1_fixed_seven_point_two_five_second_full_day_20260919.json)
