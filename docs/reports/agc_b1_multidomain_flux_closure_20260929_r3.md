# B1 六团队跨时段多域类型化通量闭合审计

范围：6 团队 × 3 个共同时段（清晨/正午/傍晚），完成 18/18 个五分钟候选运行，共 5400 个一秒子步；全程使用明确的空气温度管路初值情景，不拟合参数。审计推进 V2 候选状态。

本审计直接读取 V2 每个子步的完整 `FluxLedger`，独立重算热节点温度、干空气/水/CO₂库存、PAR赋值和相变水—潜热配对。所有通量仍由现有 `CentralConservationSolver` 更新；本实验不更换方程或状态更新器。

| 团队 | 时段 | 子步 | 热率残差 W/m² | 干空气残差 kg/m²/s | 水残差 kg/m²/s | CO₂残差 kg/m²/s | 相变配对残差 W/m² | 检查 |
|---|---|---:|---:|---:|---:|---:|---:|---|
| tomatonuts | morning | 300 | 3.55e-10 | 0 | 1.86e-17 | 4.87e-19 | 0 | pass |
| tomatonuts | midday | 300 | 3.55e-10 | 0 | 1.99e-17 | 6.66e-19 | 0 | pass |
| tomatonuts | evening | 300 | 3.55e-10 | 0 | 1.96e-17 | 5.61e-19 | 0 | pass |
| mugrow | morning | 300 | 3.55e-10 | 0 | 1.96e-17 | 4.83e-19 | 0 | pass |
| mugrow | midday | 300 | 3.54e-10 | 0 | 1.56e-17 | 5.32e-19 | 0 | pass |
| mugrow | evening | 300 | 3.55e-10 | 0 | 1.99e-17 | 4.81e-19 | 0 | pass |
| agrifusion | morning | 300 | 3.52e-10 | 0 | 2.04e-17 | 4.65e-19 | 0 | pass |
| agrifusion | midday | 300 | 3.54e-10 | 0 | 1.61e-17 | 6.09e-19 | 0 | pass |
| agrifusion | evening | 300 | 3.52e-10 | 0 | 1.93e-17 | 6.22e-19 | 0 | pass |
| reference | morning | 300 | 3.55e-10 | 0 | 1.96e-17 | 4.87e-19 | 0 | pass |
| reference | midday | 300 | 3.53e-10 | 0 | 1.73e-17 | 5.2e-19 | 0 | pass |
| reference | evening | 300 | 3.55e-10 | 0 | 1.9e-17 | 9.73e-19 | 0 | pass |
| ideas | morning | 300 | 3.55e-10 | 0 | 2.22e-17 | 5.25e-19 | 0 | pass |
| ideas | midday | 300 | 3.54e-10 | 0 | 1.73e-17 | 4.69e-19 | 0 | pass |
| ideas | evening | 300 | 3.54e-10 | 0 | 1.87e-17 | 5.46e-19 | 0 | pass |
| trigger | morning | 300 | 3.55e-10 | 0 | 2.07e-17 | 4.76e-19 | 0 | pass |
| trigger | midday | 300 | 3.55e-10 | 0 | 1.89e-17 | 5.98e-19 | 0 | pass |
| trigger | evening | 300 | 3.55e-10 | 0 | 1.99e-17 | 6e-19 | 0 | pass |

## 解读边界

审计状态：`pass`；所有量都是数值账本残差，不是传感器误差或模型预测误差。账本对已登记状态更新闭合，不代表物理网络没有遗漏过程，也不证明窗面积、热容量、凝结、作物或设备参数正确。

该窗口是回顾性条件输入，隐藏管路温度采用 analyst prior；不构成自由运行留出预测。模型仍为 `experimental / hold`。

机器结果：[`agc_b1_multidomain_flux_closure_20260929_r3.json`](../results/agc_b1_multidomain_flux_closure_20260929_r3.json)
