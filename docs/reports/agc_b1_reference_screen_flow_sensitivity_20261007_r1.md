# Reference 幕间空气交换系数敏感性审计

本审计固定 Reference 2024-10-15 夜间窗口、天气、实际执行器输出和初始化策略，只改变双幕使用的幕间空气流量系数。Greenhouses Library 文档列出的材料系数用于情景锚点，不代表 AGC 实际幕布材料。

| 情景 | 节能幕 K | 遮光幕 K | 完成区间 | RH 边界失败时刻 UTC | 失败顶空气温 °C | 失败顶空 RH % |
|---|---:|---:|---:|---|---:|---:|
| 原测试夹具 | 0.01 | 0.005 | 10 | 2024-10-15T00:50:00+00:00 | 13.533 | 105.0034 |
| 上游材料表下限情景 | 0.000161 | 0.000161 | 7 | 2024-10-15T00:35:00+00:00 | 12.655 | 105.0080 |
| 上游材料表上限情景 | 0.00048 | 0.00048 | 6 | 2024-10-15T00:30:00+00:00 | 13.345 | 105.0074 |

## 结果解释

三个配置的越界时间并非单调：双幕系数 0.000480 的上游材料表情景早于 0.000161 越界；两者又都早于原 0.01/0.005 测试夹具。幕间交换同时传递显热和水汽，两者对 RH 的影响相反。因此这只是条件性的模型敏感性，不能证明任一系数或隐藏状态轨迹正确。

系数响应不是单调的：相对于原测试夹具，两组上游材料表情景都更早失败；但材料表上端 0.000480 又比下端 0.000161 更早失败。当前模型的幕间空气交换同步传输显热和水汽，显热倾向减缓冷却升高 RH，水汽则可能直接抬高 RH。隐藏温湿状态、幕布材料、玻璃温度和凝结量均无独立观测，因此该三点结果不能选定系数，也不能把失败归因于单一通量。

通量账本最大闭合残差在各情景均低于 1e-6；这只证明数值账本闭合。不同情景的残差指标样本数因失败时间不同，不作预测性能排名。全局状态继续为 `experimental / hold`。

### 限制

- Only one Reference team and one 60-minute weather/action window were tested.
- The two material-table values were assigned identically to both screen layers; AGC screen fabrics are not identified.
- Top-air temperature, humidity, glass temperature, and condensate are hidden and initialized by candidate priors.
- The global radiation boundary is nearly zero in this night window; the result does not validate a full energy balance.
- Completed-interval residual scores have different sample counts after different failure times and are not directly comparable as predictive scores.
- Numerical flux closure proves internal accounting consistency, not physical adequacy or field truth.

上游方程文件 SHA-256：`e0504a29ee9d8bd69400de845e467b80486056eb1e1638bcfac25bd2674423f4`。
回放脚本 SHA-256：`b21c932ba6b1308f5b7553e564c61d878315c5b0ea535394ea83f78fb8642599`。
敏感性实验脚本 SHA-256：`76804f9b9db37aa590980a309d7e75ebe57b5314ce0bd3a5cac93d935dd27224`。
机器结果：`docs/results/agc_b1_reference_screen_flow_sensitivity_20261007_r1.json`。
