# B7 Reference 幕上空气 RH 边界配对归因审计

生成时间（UTC）：`2026-10-07T08:08:25.543302+00:00`；状态：`paired_source_equation_attribution_completed`。

## 试验设计

使用 B7 联合先验传播第 0 组共享参数向量，固定 Reference 队、`2024-10-14T22:15:00+00:00` 起始时刻、12 个五分钟区间、2 秒内步长、窗口起点天气持续、实际执行器回放及隐藏状态初始化。基线与候选唯一差异为 `phase_change.glass_condensation.top_air`：候选用 pinned Greenhouses-Library `Convection_Condensation` 方程替换原候选律。RH 上限仍为 105%，不裁剪状态。

## 配对结果

| 情景 | 状态 | 已处理区间 | 最后成功状态时刻 | 失败节点 / RH | 温度 RMSE °C | RH RMSE pp | CO₂ RMSE ppm |
|---|---|---:|---|---|---:|---:|---:|
| 基线 | failed_or_partial | 8/12 | 2024-10-14T22:55:00+00:00 | top_air / 105.00645488860091% | 1.14417 | 6.59818 | 28.5619 |
| Greenhouses 方程 | completed | 12/12 | 2024-10-14T23:15:00+00:00 | — | 1.52612 | 2.72455 | 26.9281 |

## 解释与证据边界

基线失败诊断：节点 `top_air`，RH=105.006455%，含湿量 `0.01044889418712653` kg/kg，温度变化 `-0.0016866521229506048` °C；通量逐项记录见机器结果。

若候选越过边界，仅支持该固定窗口对玻璃凝结律敏感；不能证明隐藏玻璃温度、幕上湿度、初始分层或真实凝结量正确。若候选仍失败，也不能据此否定该方程，因为拓扑、初态和幕间水汽交换仍未观测。此单窗口条件回放不属于独立留出或模型晋级证据；候选保持 default-off，整体 `experimental` / `hold`。

B7 输入结果 SHA-256：`4a3d9235e1a1fc6a4af632031c15d92bb9c89242ed209a5d5ac8bbd404e0a673`。实现来源与代码 SHA-256 见机器结果。

机器结果：[agc_b7_reference_top_air_rh_boundary_attribution_20261007_r1.json](../results/agc_b7_reference_top_air_rh_boundary_attribution_20261007_r1.json)。
