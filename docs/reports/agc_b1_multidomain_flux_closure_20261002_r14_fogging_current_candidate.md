# B1 六团队跨时段多域类型化通量闭合审计

范围：6 团队 × 3 个共同时段（清晨/正午/傍晚），完成 18/18 个五分钟候选运行，共 5400 个一秒子步；使用空气温度管路初值情景，不拟合参数。雾化假设为 5.0 秒/分钟；大于零时仅为分析者情景，不是 AGC 实测执行输出。审计推进 V2 候选状态。

本审计直接读取 V2 每个子步的完整 `FluxLedger`，独立重算热节点温度、干空气/水/CO₂库存、PAR赋值和相变水—潜热配对。所有通量仍由现有 `CentralConservationSolver` 更新；本实验不更换方程或状态更新器。

| 团队 | 时段 | 子步 | 热率残差 W/m² | 干空气残差 kg/m²/s | 水残差 kg/m²/s | CO₂残差 kg/m²/s | 相变配对残差 W/m² | 检查 |
|---|---|---:|---:|---:|---:|---:|---:|---|
| tomatonuts | morning | 300 | 3.55e-10 | 0 | 2.05e-17 | 4.98e-19 | 0 | pass |
| tomatonuts | midday | 300 | 3.54e-10 | 0 | 2e-17 | 5.71e-19 | 0 | pass |
| tomatonuts | evening | 300 | 3.54e-10 | 0 | 1.94e-17 | 5.55e-19 | 0 | pass |
| mugrow | morning | 300 | 3.55e-10 | 0 | 2.02e-17 | 5.01e-19 | 0 | pass |
| mugrow | midday | 300 | 3.54e-10 | 0 | 1.7e-17 | 4.79e-19 | 0 | pass |
| mugrow | evening | 300 | 3.54e-10 | 0 | 1.96e-17 | 4.39e-19 | 0 | pass |
| agrifusion | morning | 300 | 3.51e-10 | 0 | 2.02e-17 | 4.9e-19 | 0 | pass |
| agrifusion | midday | 300 | 3.55e-10 | 0 | 1.78e-17 | 5.19e-19 | 0 | pass |
| agrifusion | evening | 300 | 3.54e-10 | 0 | 2.11e-17 | 6.28e-19 | 0 | pass |
| reference | morning | 300 | 3.5e-10 | 0 | 2.23e-17 | 5.44e-19 | 0 | pass |
| reference | midday | 300 | 3.54e-10 | 0 | 1.77e-17 | 5.93e-19 | 0 | pass |
| reference | evening | 300 | 3.55e-10 | 0 | 2.13e-17 | 8.39e-19 | 0 | pass |
| ideas | morning | 300 | 3.51e-10 | 0 | 2.03e-17 | 4.97e-19 | 0 | pass |
| ideas | midday | 300 | 3.55e-10 | 0 | 1.62e-17 | 4.79e-19 | 0 | pass |
| ideas | evening | 300 | 3.55e-10 | 0 | 2.01e-17 | 5.86e-19 | 0 | pass |
| trigger | morning | 300 | 3.55e-10 | 0 | 1.97e-17 | 4.57e-19 | 0 | pass |
| trigger | midday | 300 | 3.53e-10 | 0 | 1.8e-17 | 4.93e-19 | 0 | pass |
| trigger | evening | 300 | 3.55e-10 | 0 | 1.87e-17 | 5.4e-19 | 0 | pass |

## 解读边界

审计状态：`pass`；所有量都是数值账本残差，不是传感器误差或模型预测误差。账本对已登记状态更新闭合，不代表物理网络没有遗漏过程，也不证明窗面积、热容量、凝结、作物或设备参数正确。

该窗口是回顾性条件输入，隐藏管路温度采用 analyst prior；不构成自由运行留出预测。模型仍为 `experimental / hold`。

机器结果：[`agc_b1_multidomain_flux_closure_20261002_r14_fogging_current_candidate.json`](../results/agc_b1_multidomain_flux_closure_20261002_r14_fogging_current_candidate.json)
