# B7 Reference 幕上空气 RH 边界配对归因审计

生成时间（UTC）：`2026-10-07T08:12:50.175651+00:00`；状态：`paired_source_equation_attribution_completed`。

## 试验设计

使用 B7 联合先验传播第 0 组共享参数向量，固定 Reference 队、`2024-10-14T22:15:00+00:00` 起始时刻、12 个五分钟区间、2 秒内步长、窗口起点天气持续、实际执行器回放及隐藏状态初始化。基线与候选唯一差异为 `phase_change.glass_condensation.top_air`：候选用 pinned Greenhouses-Library `Convection_Condensation` 方程替换原候选律。RH 上限仍为 105%，不裁剪状态。

## 配对结果

| 情景 | 状态 | 已处理区间 | 最后成功状态时刻 | 失败节点 / RH | 温度 RMSE °C | RH RMSE pp | CO₂ RMSE ppm |
|---|---|---:|---|---|---:|---:|---:|
| 基线 | failed_or_partial | 8/12 | 2024-10-14T22:55:00+00:00 | top_air / 105.00645488860091% | 1.14417 | 6.59818 | 28.5619 |
| Greenhouses 方程 | completed | 12/12 | 2024-10-14T23:15:00+00:00 | — | 1.52612 | 2.72455 | 26.9281 |

## 相同观测端点比较

基线和候选仅在 `8` 个共同端点比较（2024-10-14T22:20:00+00:00 至 2024-10-14T22:55:00+00:00 UTC），避免将 8 与 12 个端点的全窗指标直接比较。

| 指标 | 基线 RMSE | Greenhouses 方程候选 RMSE | 单位 |
|---|---:|---:|---|
| 温度 | 1.14417 | 1.12202 | °C |
| RH | 6.59818 | 2.85968 | 百分点 |
| CO₂ | 28.5619 | 28.5541 | ppm |

## 边界越限分解与参考方程

失败节点 `top_air` 的 RH 从子步前 104.996669% 变化到 105.006455%。保持原含湿量只改变温度时为 105.008166%；保持原温度只改变含湿量时为 104.994958%。该子步净热通量 `-0.5066107710312302` W/m²、温度变化 `-0.0016866521229506048` °C、净水汽通量 `-5.1730378095531455e-08` kg·m⁻²·s⁻¹。对这个局部子步而言，温度下降使 RH 越过 105% 上界，而水量变化本身略微降低 RH。

GreenLight Vanthoor 第 8 章将幕上水汽压状态写作 `(mvAirTop - mvTopCovIn - mvTopOut) / capVpTop`（Eq. 8.11），即幕间交换、覆盖层凝结和顶层通风共同决定；Greenhouses-Library `Convection_Condensation` 用幕位、温差和蒸汽压差计算顶层至玻璃的凝结，并配对潜热。两者支持把这些机制作为独立但守恒耦合的通量审查，不能证明本地隐藏状态先验正确。

## 解释与证据边界

Greenhouses 候选在本次 12 区间试验中未触发 RH 边界；共同 8 个观测端点上的 RH 误差有所下降，但这是同一个历史窗口的条件性机制敏感性，且幕上 RH、玻璃温度和凝结量均未观测。它不能证明隐藏玻璃温度、幕上湿度、初始分层或真实凝结量正确。候选仍 default-off，整体 `experimental` / `hold`。

B7 输入结果 SHA-256：`4a3d9235e1a1fc6a4af632031c15d92bb9c89242ed209a5d5ac8bbd404e0a673`。实现来源与代码 SHA-256 见机器结果。

机器结果：[agc_b7_reference_top_air_rh_boundary_attribution_20261007_r3.json](../results/agc_b7_reference_top_air_rh_boundary_attribution_20261007_r3.json)。
