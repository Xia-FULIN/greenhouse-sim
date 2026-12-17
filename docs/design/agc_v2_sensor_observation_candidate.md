# V2 传感器观测与延迟候选

状态：`candidate`；总模型仍为 `experimental / hold`。本模块只把 V2 物理状态转成带来源与时间戳的观测记录，不更新物理状态，也不代表 AGC 传感器误差已经标定。

## 可用通道边界

候选仅开放 AGC 发布的主空气温度、相对湿度、CO₂、PAR 和混水阀后管温。玻璃、冠层、幕上空气、地面和幕温虽然可能是 V2 隐状态，但没有对应 AGC 观测，传感器配置会拒绝这些字段。管温状态映射到 AGC 发布的混水后水温测点仅为等效观测映射；不表示整个管网温度均匀或该点等同管壁温度。

| 观测变量 | 状态映射 | 单位 | 缺值行为 |
|---|---|---|---|
| `air_temperature_c` | `PhysicalState.air_temperature_c` | °C | 状态契约要求有限值 |
| `relative_humidity_pct` | 主空气水汽质量 / 干空气质量，经显式压力先验换算 | % | 缺少任一库存时生成带原因的缺失记录 |
| `co2_ppm` | 主空气 CO₂质量 / `co2_capacity_kg_m2_ppm` | ppm | 无效容量时生成缺失记录 |
| `indoor_par_umol_m2_s` | `PhysicalState.indoor_par_umol_m2_s` | µmol m⁻² s⁻¹ | 状态契约要求非负有限值 |
| `pipe_temperature_c` | 等效 V2 管路状态 | °C | 无状态时保留 `value=None`，不插值 |

## 噪声、偏差与时间

每个通道须显式配置单位、bias、noise 标准差、来源和证据等级。噪声是由 seed、通道和 sample timestamp 派生的确定性高斯样本，因此相同配置和时刻在分段运行/快照恢复后不会改变。它不提供传感器动态响应、量化、漂移或故障模型。

`latency_s=None` 表示可用时刻未知，输出 `available_time=None`；不会退化成零延迟。已知 latency 才按 `available_time = sample_time + latency_s` 计算。样本时间必须等于所提供 `PhysicalState.timestamp`，V2Runtime 会将采样时刻加入固定步长边界，防止拿未来状态伪造历史观测。

ObservationQueue 的 `available_at(t)` 排除未知、时区无效或未来可用的记录。V2 闭环未显式传入 observation mapping 时，只从队列构造读数时刻已可用的观测；每条已用读数的 controller-read time 记录在控制决策审计中。原记录的 `controller_read_time` 保持空值，除非上游实际写入该读数事件。

## 来源、识别与验证边界

- AGC 官方技术文档（20240614_2，第14页）明确空气温度/RH/CO₂作物高度测量、无幕上测量箱及混水阀后管温测点；PAR 来自本地发布数据 schema/通道，而非该页的 default-sensors 列表。上述来源均不能推出传感器精度、滤波常数或逐条可用延迟。
- 温湿度换算使用本地 `psychrometrics.relative_humidity_from_ratio` 与必填的显式压力值及来源；当前测试使用标准大气压仅作 synthetic 场景，不是 AGC 现场压力观测。这是假设的状态到传感器映射，不是新的温室物理过程。
- bias/noise/latency 当前为 caller-supplied scenario prior；没有伪装为 AGC 已测或已校准参数。
- 本地测试覆盖时间戳/延迟筛选、未知可用时间隔离、缺测保留、隐藏节点拒绝、确定性噪声、运行采样边界、快照恢复和闭环可用性门控。
- 尚缺传感器响应/偏差的现场标定、概率延迟模型、离群/漂移/故障模型、EKF/UKF、迟到数据重传播和独立滤波修正账本。因此不得以该模块宣称 B6 完成或将滤波表现等同自由运行预测性能。
