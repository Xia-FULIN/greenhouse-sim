# B1 Greenhouses 玻璃凝结方程候选：当前源码共同端点复核

这是对 Oct-05 配对试验在当前通量组合器/中央求解器源码上的重新运行与共同时间支持复核；旧结果保持不变。
共同端点数：10，范围 2024-10-15T00:05:00+00:00 至 2024-10-15T00:50:00+00:00 UTC。

| 指标 | 基线 RMSE | Greenhouses 方程候选 RMSE | 候选−基线 | 单位 |
|---|---:|---:|---:|---|
| temperature_c | 1.55911 | 1.52579 | -0.0333195 | °C |
| rh_pct | 6.50778 | 1.73706 | -4.77072 | pp |
| co2_ppm | 50.1406 | 50.1354 | -0.00518078 | ppm |

## 完成区间不同的全窗结果（不可直接配对）

基线：10/12 区间；候选：12/12 区间。
完整轨迹 RMSE 分别基于 10 与 12 个端点，不用于两模型间优劣判断。

共同窗内候选最大幕上 RH：90.3326%；最大通量闭合残差：基线 6.804e-09，候选 6.706e-09。

## 证据边界

这是 Reference 单队、历史实测天气/实际执行器驱动的条件敏感性。幕上温湿度、玻璃温度与实际凝结量未观测；共同端点的误差变化不能证明方程对现场正确，也不是独立留出验证。候选保持 default-off，`model_status=experimental`、`promotion_status=hold`。
执行包装器 SHA-256：`388a0d08d443e8b02df6af907e00fb4f4cf41e98f1d7a949c95ec300a4e2b883`。
原始当前源码回放：[JSON](../results/agc_b1_reference_glass_condensation_source_equation_candidate_20261006_r1.json)；复核机器结果：[JSON](../results/agc_b1_reference_glass_condensation_source_equation_candidate_20261006_r1_reconciled.json)。
