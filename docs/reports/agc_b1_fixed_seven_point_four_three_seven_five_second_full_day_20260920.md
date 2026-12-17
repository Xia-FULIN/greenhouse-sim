# B1 固定 7.4375 秒全天边界审计

## 结果

在实测天气和实测执行器输出回放下，六个团队均完成 288 个控制区间。测试使用固定内部步长 7.4375 s，不启用自适应重试，不进行状态裁剪；所有记录均为 `completed`，没有出现 positivity-boundary failure。

该结果将当前已观测数值边界收窄为：7.4375 s 全团队全天通过，而 7.5 s 仍有部分失败。它不证明更大步长稳定，也不证明预测准确、参数校准、独立留出或模型晋级。

机器可读结果：`docs/results/agc_b1_fixed_seven_point_four_three_seven_five_second_full_day_20260920.json`。

模型状态继续保持 `experimental`，晋级状态继续保持 `hold`。
