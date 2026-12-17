# AGC V2 多节点热网络 + 共享通风 + 作物过程回放诊断

状态：`experimental`；`promotion_status=hold`。这是实测执行器回放集成诊断，不是完整温室预测验证。

## 设计边界

回放使用 AGC 实测迎风/背风窗位、双幕位置、全球辐射、天气和有效主空气观测初值。全球辐射经固定 GreenLight 参考结构的 PAR/NIR 单程分配进入玻璃、幕、冠层和地面；光学数值是合成先验。LAI 从显式 GreenLight 参考初值开始，随后由 Vanthoor 作物过程候选更新；初值不是 AGC 观测。摘叶行为采用 `no_leaf_pruning_candidate`，因为比赛资料未确认修叶记录，这只是候选管理情景。隐藏节点初值、根区水库存、通风几何、深土温度、天空温度及室外 CO2 均为显式情景。共享空气质量流同时驱动热、水汽和 CO2 通量；蒸腾、光合/呼吸与作物碳池过程也以配对通量进入同一 `CompositeFluxGenerator`，再由中央守恒求解器更新。未注册 LED 光通量生成器，因此不会将实测 LED 激活再加到太阳短波上；目前 shortwave boundary 的通用名称仍是 `solar_and_led`，本场景只输入全球太阳辐射。

管温测量通过显式候选管长/管径/换热系数映射为管到主空气的自由对流；它不等于测得热功率，且不含管路热惯性及完整长波去向。缺测管温不填零、不沿用上次值，而是省略该子步候选管热通量并记数。蒸腾现以同源候选通量扣减根区水、增加空气水汽并产生冠层潜热冷却；Vanthoor 作物候选用同一短波模块输出驱动作物碳池和 CO2 净交换。LAI、碳池初值及根区初始水库存均为先验，不是 AGC 实测；摘叶逻辑也未被 AGC 数据确认。仍省略灌溉、排液、雾化、CO2施放、表面液水及部分水过程。因此主空气误差只作结构/缺项诊断，不可作为整温室预测分数；隐藏状态也不由现有数据直接验证。短波分配残差只检验数值分配闭合，不验证玻璃/幕/冠层的真实吸收比例。

## 六队结果

| 团队 | 状态 | 管温峰值 (°C) | 峰值时刻 | 完成区间 | 辐射峰值 (W/m²) | 温度 MAE (°C) | RH MAE (百分点) | CO2 MAE (ppm) | 管温覆盖 (min) | 管热通量积分 (MJ/m²) | 最大通量守恒残差 |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| tomatonuts | completed | 69.8 | 2024-09-14T07:35:00+00:00 | 12/12 | 800.0 | 4.352210177986823 | 13.613689865656669 | 90.13702425375946 | 60.0 | 0 | 2.86e-09 | 1.71e-13 W/m² |
| mugrow | completed | 40.7 | 2024-09-12T22:10:00+00:00 | 12/12 | 800.0 | 3.481517254405862 | 6.0565590255212856 | 71.44851850935639 | 60.0 | 0 | 2.98e-09 | 1.71e-13 W/m² |
| agrifusion | completed | 69.0 | 2024-11-20T08:50:00+00:00 | 12/12 | 800.0 | 3.0880686312205667 | 20.50254205822416 | 26.23304830746264 | 60.0 | 0 | 2.92e-09 | 1.71e-13 W/m² |
| reference | completed | 62.1 | 2024-11-15T10:05:00+00:00 | 12/12 | 800.0 | 2.472034928781802 | 8.173899350208481 | 62.85251375300529 | 60.0 | 0 | 2.74e-09 | 1.71e-13 W/m² |
| ideas | completed | 64.5 | 2024-11-08T21:50:00+00:00 | 12/12 | 800.0 | 3.0583752497086727 | 1.9208314322675537 | 85.92122690215679 | 60.0 | 0 | 2.83e-09 | 1.71e-13 W/m² |
| trigger | completed | 59.8 | 2024-11-20T11:10:00+00:00 | 12/12 | 800.0 | 2.9963724414797217 | 11.389092003914945 | 57.544475002393746 | 60.0 | 0 | 2.73e-09 | 2.27e-13 W/m² |

分数是本情景下、实际执行器输出已知时的逐步回放残差，包含初值/边界先验误差和未建模过程；不是自由运行预测，也不是命令响应辨识。失败区间不得静默丢弃，应按 JSON 中的时间和原因审计。

窗口按每队观测管温最高记录选择，并在其前后回放。管温到热量映射仍依赖候选管长、管径和换热参数；峰值窗口被数据选择用于激励诊断，不具代表性，也不是独立留出验证。温度/RH/CO2残差含未建模过程，不能据此把管热通量参数拟合为AGC真值。

## 蒸腾候选通量账本

| 团队 | 回放状态 | 蒸腾水量 (kg/m²) | 配对潜热 (MJ/m²) | 根区初值先验 (kg/m²) | 根区末值 (kg/m²) | 根区账本残差 (kg/m²) |
|---|---|---:|---:|---:|---:|---:|
| tomatonuts | completed | 0.0206259 | 0.0505335 | 0.2 | 0.179374 | 0 |
| mugrow | completed | 0.0207061 | 0.05073 | 0.2 | 0.179294 | 1.18e-16 |
| agrifusion | completed | 0.0193062 | 0.0473002 | 0.2 | 0.180694 | -8.92e-16 |
| reference | completed | 0.0214519 | 0.0525571 | 0.2 | 0.178548 | -2.91e-16 |
| ideas | completed | 0.0213706 | 0.052358 | 0.2 | 0.178629 | -1.21e-16 |
| trigger | completed | 0.0210947 | 0.051682 | 0.2 | 0.178905 | 6.49e-16 |

蒸腾水量与根区扣减、空气水汽增加使用同一 WaterMassFlux；潜热为对应蒸腾率乘汽化潜热，进入冠层蒸发冷却边界。根区初始库存 0.2 kg/m²、LAI 和碳池初值均为先验情景，且本窗口未模拟灌溉、排液、雾化或表面液水，不能据此解释实测湿度误差或声称作物参数已辨识。

## 作物碳过程候选账本

| 团队 | 带符号净 CO2 交换 (kg/m²；正=吸收) | 总同化 (mg CH2O/m²) | 生长呼吸 (mg CH2O/m²) | 维持呼吸 (mg CH2O/m²) | CO2化学计量残差 (kg/m²) | 末端 LAI | 摘叶情景 |
|---|---:|---:|---:|---:|---:|---:|---|
| tomatonuts | -0.000216323 | 38.8099 | 181.359 | 4.94397 | -2.71e-19 | 0.125381 | no_leaf_pruning_candidate; official AGC evidence does not establish pruning behavior; alternative remains plausible |
| mugrow | -0.000189384 | 57.1178 | 181.302 | 4.94165 | 7.59e-19 | 0.125379 | no_leaf_pruning_candidate; official AGC evidence does not establish pruning behavior; alternative remains plausible |
| agrifusion | -0.00020525 | 46.1983 | 181.205 | 4.93647 | -8.13e-20 | 0.125373 | no_leaf_pruning_candidate; official AGC evidence does not establish pruning behavior; alternative remains plausible |
| reference | -0.000199866 | 50.1057 | 181.43 | 4.94816 | 6.78e-19 | 0.125385 | no_leaf_pruning_candidate; official AGC evidence does not establish pruning behavior; alternative remains plausible |
| ideas | -0.00020035 | 49.764 | 181.418 | 4.9478 | -6.51e-19 | 0.125385 | no_leaf_pruning_candidate; official AGC evidence does not establish pruning behavior; alternative remains plausible |
| trigger | -0.000213037 | 41.1316 | 181.436 | 4.94827 | 6.78e-19 | 0.125386 | no_leaf_pruning_candidate; official AGC evidence does not establish pruning behavior; alternative remains plausible |

净 CO2交换按 GreenLight 固定版本的 Vanthoor 方程由同化减生长呼吸与维持呼吸计算，并以 44/30 摩尔质量比转换 CH2O 与 CO2。若结果为负，表示该组状态/参数先验下模型呼吸超过同化；这不是符号错误的证据，也不证明 AGC 作物真实净释放。AGC 未发布 LAI、冠层吸收率或碳池观测。本表同时报告化学计量闭合残差；闭合只证明公式/实现自洽，不验证作物生理准确性。

复跑：`python experiments/run_v2_agc_multinode_airflow_replay.py`。情景参数和逐团队明细见同名 JSON。
