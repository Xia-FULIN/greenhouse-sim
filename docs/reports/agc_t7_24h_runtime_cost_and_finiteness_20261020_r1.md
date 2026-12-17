# T7 六队共同 24 小时窗口：V1/V2 状态有限性与运行成本

这是当前代码和哈希匹配数据上的内部长时段诊断，不是独立验证。V1/V2模型范围和内部步长不同，耗时只描述本机本次运行。

| 团队 | V1状态/区间 | V1秒 | V1 T/RH/CO₂ RMSE | V2状态/区间 | V2秒 | V2有限轨迹 | V2 24h T/RH/CO₂ RMSE |
|---|---|---:|---|---|---:|---|---|
| tomatonuts | completed/288 | 0.78 | 3.568/10.1/40.32 | completed/288 | 878.37 | True | 未保存在本次结果JSON |
| mugrow | completed/288 | 0.87 | 2.153/8.621/79.97 | completed/288 | 837.28 | True | 未保存在本次结果JSON |
| agrifusion | completed/288 | 0.75 | 2.131/14.88/79.81 | completed/288 | 859.57 | True | 未保存在本次结果JSON |
| reference | completed/288 | 0.76 | 2.822/12.19/53.07 | completed/288 | 947.81 | True | 未保存在本次结果JSON |
| ideas | completed/288 | 0.90 | 1.211/11.55/37.65 | completed/288 | 925.47 | True | 未保存在本次结果JSON |
| trigger | completed/288 | 0.78 | 2.239/9.098/23.01 | completed/288 | 931.61 | True | 未保存在本次结果JSON |

本次长回放的 V2 记录保存了逐 5 分钟轨迹有限性布尔值，但未保存轨迹状态范围、V2 残差或可用的 horizon RMSE（相应汇总字段为空）。因此 V2 的 RMSE 在表中明确标为未保存，不能从这份 JSON 重建；为遵守不重复运行完整全天模型的约束，没有重跑。V1 的逐项 RMSE 已保存。有限性检查不证明未观测节点真实，也不替代边界范围检查。

候选保持 `experimental / hold`。数据源哈希、窗口与逐队失败/运行时间见配套JSON。
