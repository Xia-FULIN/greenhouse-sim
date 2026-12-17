# AGC B3 基质温度—环境观测耦合审计 r1

## 范围与结论边界

本审计检查发布的三路基质温度与主空气温度、管路水温及水流持续时间的描述性同变/时滞关系，并检查三路探头之间的一致性。使用五分钟记录的行偏移，不做插值、状态同化或参数拟合。相关性不作因果解释；水流持续时间字段的记录区间边界、探头位置和代表性均未由此审计解决。

## 六队通道覆盖

| 团队 | 基质探头数 | 记录行数 | 非五分钟间隔 | 说明 |
|---|---:|---:|---:|---|
| agrifusion | 3 | 22621 | 0 | 按探头分别统计，缺失值成对排除 |
| ideas | 3 | 20317 | 0 | 按探头分别统计，缺失值成对排除 |
| mugrow | 3 | 20029 | 0 | 按探头分别统计，缺失值成对排除 |
| reference | 0 | 21181 | 0 | 无该观测，跳过耦合统计 |
| tomatonuts | 3 | 22909 | 0 | 按探头分别统计，缺失值成对排除 |
| trigger | 3 | 22909 | 0 | 按探头分别统计，缺失值成对排除 |

## 探头间一致性

下表 `r(Δ)` 是两路探头五分钟变化量的相关系数，`median |Δ|` 是同时间重叠记录的中位绝对温差；它们刻画共同变化和空间/探头差异，不证明探头位置或整棚代表性。

| 团队 | 探头对 | 重叠记录 | r(Δ) | 中位绝对温差 °C | 最大绝对温差 °C |
|---|---|---:|---:|---:|---:|
| agrifusion | substrate_temperature::substrate_temperature.1 | 21782 | 0.986 | 0.110 | 1.210 |
| agrifusion | substrate_temperature::substrate_temperature.2 | 21782 | 0.991 | 0.430 | 1.780 |
| agrifusion | substrate_temperature.1::substrate_temperature.2 | 21782 | 0.995 | 0.350 | 1.330 |
| ideas | substrate_temperature::substrate_temperature.1 | 19495 | 0.997 | 0.340 | 5.720 |
| ideas | substrate_temperature::substrate_temperature.2 | 19495 | 0.993 | 0.260 | 5.740 |
| ideas | substrate_temperature.1::substrate_temperature.2 | 19495 | 0.945 | 0.130 | 2.200 |
| mugrow | substrate_temperature::substrate_temperature.1 | 19215 | 0.998 | 0.260 | 2.670 |
| mugrow | substrate_temperature::substrate_temperature.2 | 19214 | 0.990 | 0.210 | 1.110 |
| mugrow | substrate_temperature.1::substrate_temperature.2 | 19214 | 0.996 | 0.160 | 2.160 |
| tomatonuts | substrate_temperature::substrate_temperature.1 | 21992 | 0.994 | 0.210 | 3.340 |
| tomatonuts | substrate_temperature::substrate_temperature.2 | 21992 | 0.989 | 0.130 | 2.550 |
| tomatonuts | substrate_temperature.1::substrate_temperature.2 | 21993 | 0.990 | 0.240 | 3.030 |
| trigger | substrate_temperature::substrate_temperature.1 | 22029 | 0.993 | 0.110 | 1.930 |
| trigger | substrate_temperature::substrate_temperature.2 | 22028 | 0.984 | 0.080 | 1.540 |
| trigger | substrate_temperature.1::substrate_temperature.2 | 22028 | 0.996 | 0.140 | 2.310 |

## 环境驱动关联的使用方式

每个探头的机器结果包含主空气/管路温度变化量及水流持续时间与基质温度变化的 0、5、15、30、60、120 分钟偏移相关，附有效样本数。先看同队不同探头是否一致，再看不同滞后是否稳定；单一峰值不可用于选择传热系数。由于记录有强时间自相关，未报告朴素显著性检验。水流持续时间也不是水量或已知边界热焓。

## 可支持 / 不可支持

- 可支持：五队的基质探头是否具有变化、探头间是否共同变化，以及与已发布空气/管路/水流持续时间信号的描述性关联是否对滞后选择敏感。
- 不可支持：将基质探头等同于整棚根区温度；将记录相关解释为供热/灌溉因果响应；据此校准根区热容量或有效导热系数；将结果外推到缺少基质温度的 Reference 队。
- 下一验证门槛：先确认采样时间与区间边界、探头所在盆/深度及管路与灌溉测量语义；随后在预先登记的时间留出上检验候选模型的状态预测，不用全时段相关系数代替验证。

模型仍为 `experimental`，晋级状态仍为 `hold`。
