# AGC V2 多节点热网络 + 共享通风 + 作物过程回放诊断

状态：`experimental`；`promotion_status=hold`。这是实测执行器回放集成诊断，不是完整温室预测验证。

## 设计边界

回放使用 AGC 实测迎风/背风窗位、双幕位置、全球辐射、天气和有效主空气观测初值。全球辐射经固定 GreenLight 参考结构的 PAR/NIR 单程分配进入玻璃、幕、冠层和地面；光学数值是合成先验。LAI 从显式 GreenLight 参考初值开始，随后由 Vanthoor 作物过程候选更新；初值不是 AGC 观测。摘叶行为采用 `no_leaf_pruning_candidate`，因为比赛资料未确认修叶记录，这只是候选管理情景。隐藏节点初值、根区水库存、通风几何、深土温度、天空温度及室外 CO2 均为显式情景。共享空气质量流同时驱动热、水汽和 CO2 通量；蒸腾、光合/呼吸与作物碳池过程也以配对通量进入同一 `CompositeFluxGenerator`，再由中央守恒求解器更新。未注册 LED 光通量生成器，因此不会将实测 LED 激活再加到太阳短波上；目前 shortwave boundary 的通用名称仍是 `solar_and_led`，本场景只输入全球太阳辐射。

管温测量通过显式候选管长/管径/换热系数映射为管到主空气的自由对流；它不等于测得热功率，且不含管路热惯性及完整长波去向。缺测管温不填零、不沿用上次值，而是省略该子步候选管热通量并记数。蒸腾现以同源候选通量扣减根区水、增加空气水汽并产生冠层潜热冷却；Vanthoor 作物候选用同一短波模块输出驱动作物碳池和 CO2 净交换。LAI、碳池初值及根区初始水库存均为先验，不是 AGC 实测；摘叶逻辑也未被 AGC 数据确认。仍省略灌溉、排液、雾化、CO2施放、表面液水及部分水过程。因此主空气误差只作结构/缺项诊断，不可作为整温室预测分数；隐藏状态也不由现有数据直接验证。短波分配残差只检验数值分配闭合，不验证玻璃/幕/冠层的真实吸收比例。
通风诊断计数读取 `component[shared_airflow].mass_flow_kg_dry_air_m2_s` 组件命名空间键，并分别报告模块计算步数、正的非零流步数和积分质量交换。此前管温峰值报告中的 `shared_airflow_substeps=0` 来自遗漏命名空间前缀的审计计数错误；该旧数字不能解释为模型没有计算通风。

## 六队结果

| 团队 | 状态 | 窗峰开度 (%) | 窗峰时刻 | 有效通风步 | 干空气交换 (kg/m²) | 完成区间 | 温度 MAE (°C) | RH MAE (百分点) | CO2 MAE (ppm) | 最大通量守恒残差 |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| tomatonuts | completed | 100.0 | 2024-09-02T22:05:00+00:00 | 3600 | 14.0022 | 12/12 | 0.7871721424995132 | 3.1976960902184266 | 48.26927472820032 | 1.5e-09 |
| mugrow | completed | 100.0 | 2024-09-05T11:15:00+00:00 | 3600 | 187.522 | 12/12 | 2.9186956252819463 | 8.908415405562481 | 66.27532134966413 | 3.04e-09 |
| agrifusion | completed | 100.0 | 2024-09-02T22:10:00+00:00 | 3600 | 11.7653 | 12/12 | 0.5292236080747917 | 2.8019902726177457 | 85.43476686389461 | 1.56e-09 |
| reference | completed | 100.0 | 2024-09-05T09:30:00+00:00 | 3600 | 202.405 | 12/12 | 2.124848090326329 | 9.355376456676032 | 63.31679138708771 | 2.1e-09 |
| ideas | completed | 100.0 | 2024-09-03T07:55:00+00:00 | 3600 | 38.3782 | 12/12 | 1.6021237952296652 | 4.056469228501975 | 53.607284575323746 | 1.8e-09 |
| trigger | completed | 100.0 | 2024-09-02T22:05:00+00:00 | 3600 | 19.9354 | 12/12 | 0.2762153284637578 | 5.934706149494985 | 74.9931916029565 | 1.9e-09 |

分数是本情景下、实际执行器输出已知时的逐步回放残差，包含初值/边界先验误差和未建模过程；不是自由运行预测，也不是命令响应辨识。失败区间不得静默丢弃，应按 JSON 中的时间和原因审计。

窗口选择规则：per-team roof_window_opening_peak, centered in replay window。峰值窗口由同一数据集选择用于激励诊断，不具代表性，也不是独立留出验证。管温到热量映射依赖候选管长、管径和换热参数；温度/RH/CO2残差含未建模过程，不能据此把热通量参数拟合为AGC真值。

## 蒸腾候选通量账本

| 团队 | 回放状态 | 蒸腾水量 (kg/m²) | 配对潜热 (MJ/m²) | 根区初值先验 (kg/m²) | 根区末值 (kg/m²) | 根区账本残差 (kg/m²) |
|---|---|---:|---:|---:|---:|---:|
| tomatonuts | completed | 0.000908176 | 0.00222503 | 0.2 | 0.199092 | -7.27e-16 |
| mugrow | completed | 0.0127978 | 0.0313546 | 0.2 | 0.187202 | 3.4e-16 |
| agrifusion | completed | 0.000789402 | 0.00193403 | 0.2 | 0.199211 | -5.65e-16 |
| reference | completed | 0.0077914 | 0.0190889 | 0.2 | 0.192209 | 7.64e-16 |
| ideas | completed | 0.00808576 | 0.0198101 | 0.2 | 0.191914 | 5.2e-17 |
| trigger | completed | 0.00101385 | 0.00248394 | 0.2 | 0.198986 | -9.54e-16 |

蒸腾水量与根区扣减、空气水汽增加使用同一 WaterMassFlux；潜热为对应蒸腾率乘汽化潜热，进入冠层蒸发冷却边界。根区初始库存 0.2 kg/m²、LAI 和碳池初值均为先验情景，且本窗口未模拟灌溉、排液、雾化或表面液水，不能据此解释实测湿度误差或声称作物参数已辨识。

## 作物碳过程候选账本

| 团队 | 带符号净 CO2 交换 (kg/m²；正=吸收) | 总同化 (mg CH2O/m²) | 生长呼吸 (mg CH2O/m²) | 维持呼吸 (mg CH2O/m²) | CO2化学计量残差 (kg/m²) | 末端 LAI | 摘叶情景 |
|---|---:|---:|---:|---:|---:|---:|---|
| tomatonuts | -0.000271933 | 0.0260609 | 180.53 | 4.90516 | 4.88e-19 | 0.12534 | no_leaf_pruning_candidate; official AGC evidence does not establish pruning behavior; alternative remains plausible |
| mugrow | -0.000218991 | 37.0007 | 181.368 | 4.94445 | 2.98e-19 | 0.125382 | no_leaf_pruning_candidate; official AGC evidence does not establish pruning behavior; alternative remains plausible |
| agrifusion | -0.000271868 | 0.027009 | 180.488 | 4.90331 | -2.17e-19 | 0.125337 | no_leaf_pruning_candidate; official AGC evidence does not establish pruning behavior; alternative remains plausible |
| reference | -0.000207346 | 44.3582 | 180.813 | 4.918 | -2.44e-19 | 0.125354 | no_leaf_pruning_candidate; official AGC evidence does not establish pruning behavior; alternative remains plausible |
| ideas | -0.000233089 | 26.9721 | 180.971 | 4.9253 | -1.9e-19 | 0.125361 | no_leaf_pruning_candidate; official AGC evidence does not establish pruning behavior; alternative remains plausible |
| trigger | -0.000271984 | 0.0251362 | 180.562 | 4.90663 | 1.08e-19 | 0.125341 | no_leaf_pruning_candidate; official AGC evidence does not establish pruning behavior; alternative remains plausible |

净 CO2交换按 GreenLight 固定版本的 Vanthoor 方程由同化减生长呼吸与维持呼吸计算，并以 44/30 摩尔质量比转换 CH2O 与 CO2。若结果为负，表示该组状态/参数先验下模型呼吸超过同化；这不是符号错误的证据，也不证明 AGC 作物真实净释放。AGC 未发布 LAI、冠层吸收率或碳池观测。本表同时报告化学计量闭合残差；闭合只证明公式/实现自洽，不验证作物生理准确性。

复跑：`python experiments/run_v2_agc_multinode_airflow_replay.py`。情景参数和逐团队明细见同名 JSON。
