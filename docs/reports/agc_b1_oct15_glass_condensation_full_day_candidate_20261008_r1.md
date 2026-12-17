# Reference 全日 Greenhouses 玻璃凝结方程候选回放

捕获时间（UTC）：2026-10-08T02:17:05.822400+00:00

## 设计与边界

这是观察到 Reference 基线 RH 边界失败后的 post-hoc 机制敏感性试验，不是预注册留出、参数拟合或预测验证。仅对 Reference 同一 2024-10-15 全天实测天气/实际执行器回放，在 0.25/0.5 s 下启用 default-off Greenhouses 方程候选；基线行复用冻结、当前源码 r5 结果。候选不改变 V1，也不提升模型状态。

凝结候选沿用 pinned Greenhouses `Convection_Condensation`：通过温差、幕位和屋顶坡度形成对流换热项，再以水汽分压差计算空气至玻璃的水汽通量和配对潜热。参数/方程来源见 JSON；AGC 玻璃温度、幕上湿度和现场凝结量均未观测。

## 结果

| 步长 s | 基线区间/状态 | 候选区间/状态 | 候选失败时刻/节点 | 候选最大幕上 RH % | 最大通量残差 |
|---:|---|---|---|---:|---:|
| 0.25 | 10/None failed_or_partial | 288/288 completed | — / — | None | 8.675655749357247e-09 |
| 0.5 | 10/None failed_or_partial | 288/288 completed | — / — | None | 4.168263956216833e-09 |

五分钟端点误差使用各自可用时段；若完成长度不同，不作全窗模型优劣排序。即使候选完整跑完，也只说明该文献方程候选在此后选历史轨迹下可运行；不证明隐藏状态真实、参数已识别或能自由运行预测。若仍失败，完整保留失败和步长信息。

机器结果：[agc_b1_oct15_glass_condensation_full_day_candidate_20261008_r1.json](../results/agc_b1_oct15_glass_condensation_full_day_candidate_20261008_r1.json)。
