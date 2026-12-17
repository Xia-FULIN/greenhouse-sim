# B1 Reference 第二窗口：Greenhouses 玻璃凝结方程配对敏感性

固定 Reference 2024-11-09 16:45 UTC 窗口、天气、实测执行器、隐藏初态和 0.25 秒内部步长；唯一替换项为顶层空气至玻璃的凝结方程。两个情景均完整运行 12 个相同端点。该日期从已查看的公开数据中回顾性选择，不是独立留出。

| 情景 | 完成区间 | 温度 RMSE °C | RH RMSE 百分点 | 通量闭合最大残差 |
|---|---:|---:|---:|---:|
| 基线候选凝结律 | 12/12 | 1.3996 | 4.8332 | 6.883e-09 |
| Greenhouses 方程候选 | 12/12 | 1.3620 | 2.9464 | 6.412e-09 |

共同端点数：12。温度 RMSE 差（候选−基线）：-0.0376 °C；RH RMSE 差：-1.8868 个百分点。

## 结论边界

第二个回顾性筛选的 Reference 窗口中，固定 0.25 s 步长后，基线与 pinned Greenhouses 玻璃凝结方程候选均完成相同的 12 个端点；候选在这些共同端点上 RH RMSE 较低，温度 RMSE 小幅下降。这说明条件性的模型机制响应在另一窗口也可复现，但不能证明隐藏玻璃/幕上状态或凝结律符合 AGC 温室真实过程。

此方程只在完整配对端点上呈现条件性误差变化。温室内玻璃温度、幕上空气状态和实际凝结水均未观测；官方幕位字段也未验证为连续物理闭合率。不能把误差下降称为校准、因果证明或预测验证。模型仍为 `experimental`，晋级状态为 `hold`。

机器结果：[agc_b1_reference_glass_condensation_second_window_20261007_r1.json](../results/agc_b1_reference_glass_condensation_second_window_20261007_r1.json)。
可复跑输入记录：[agc_b1_reference_glass_condensation_second_window_inputs_20261007_r1.json](../results/agc_b1_reference_glass_condensation_second_window_inputs_20261007_r1.json).
