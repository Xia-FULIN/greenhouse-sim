# B5 初始幕上湿度与玻璃凝结系数：共同时间支持敏感方向

分析对象为已保存的 3×5 B1 候选敏感性扫描。只取 15 个情景共同成功的 9 个观测端点，分别对主空气温度残差与 RH 残差计算两参数的单侧 log-scale 有限差分，并比较方向余弦。没有拟合参数；所有输入都是情景探针，不是概率先验。

| 可观测残差 | 湿度侧 | 凝结系数侧 | 共同端点数 | 湿度敏感度 L2 | 系数敏感度 L2 | 方向余弦 |
|---|---|---|---:|---:|---:|---:|
| main_air_temperature_residual_c (°C residual) | lower | lower | 9 | 0.00300922 | 0.000236979 | -0.883741 |
| main_air_temperature_residual_c (°C residual) | lower | upper | 9 | 0.00300922 | 0.00230463 | -0.884359 |
| main_air_temperature_residual_c (°C residual) | upper | lower | 9 | 0.00333561 | 0.000236979 | -0.858919 |
| main_air_temperature_residual_c (°C residual) | upper | upper | 9 | 0.00333561 | 0.00230463 | -0.859941 |
| main_air_rh_residual_pp (RH residual (pp)) | lower | lower | 9 | 4.15838 | 0.0440932 | 0.655617 |
| main_air_rh_residual_pp (RH residual (pp)) | lower | upper | 9 | 4.15838 | 0.429184 | 0.656448 |
| main_air_rh_residual_pp (RH residual (pp)) | upper | lower | 9 | 7.08318 | 0.0440932 | 0.666541 |
| main_air_rh_residual_pp (RH residual (pp)) | upper | upper | 9 | 7.08318 | 0.429184 | 0.667361 |

## 如何解释

本窗口中，温度残差方向余弦约 −0.86 至 −0.88，RH 残差约 +0.66 至 +0.67；也就是说两参数对温度残差呈相反的时间形状，对 RH 残差则呈中等程度相似的时间形状。一个待验证假设是：温度和 RH 两个输出通道可能提供互补的参数信息。但方向余弦不包含传感器噪声、误差协方差、先验分布或参数物理可行性，因此既不能证明可辨识，也不能证明不可辨识。温度和 RH 分开报告，避免任意混合不同单位。

这是单隔间、单夜、已经反复检查过的开发数据窗口；不是 untouched holdout。数据支持的是候选模型结构敏感性，而非 AGC 参数估计。GreenLight/Greenhouses 参考方程和组件不提供本地隐藏状态观测或噪声模型。B5 仍 `not_passed`；全局模型仍 `experimental / hold`。

机器结果：[审计 JSON](../results/agc_b5_oct15_parameter_sensitivity_geometry_20261005_r2.json)。
