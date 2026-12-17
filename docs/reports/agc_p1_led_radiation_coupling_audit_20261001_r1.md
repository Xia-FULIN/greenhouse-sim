# AGC P1 LED 辐射—冠层耦合查缺补漏 r1

日期：2026-10-01  
状态：`candidate / experimental`；全局晋级：`hold`  
适用范围：仅限显式启用 LED 的 V2 候选回放；V1 默认路径不变。

## 发现

现有 LED action-effect 组件将实际 LED 输出变为室内显热、冠层 PPFD 和用电量；但原聚合路径只把 LED 光子并入作物光合 PPFD，冠层蒸腾所需辐射驱动仍直接取自太阳短波分配器，LED PAR 辐射能量也未进入冠层/地面热节点。这会让同一灯具在不同物理子系统里出现不一致的边界表达。

这属于代码路径审查发现，不是 AGC 数据证明 LED 影响了蒸腾或某个隐藏节点温度。

## 采用的候选关系

固定 GreenLight 上游版本 `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f` 中 LED 参数集给出 `zetaLampPar = 5.4 µmol photon J⁻¹ PAR`（Katzin 2021 扩展参数，Table 4.3）。本地把该值登记为文献点先验，仅作候选转换，不代表 AGC 灯具实测效率，也没有可用的统计区间或 AGC 校准值。

候选模块按以下关系计算：

```text
P_LED,PAR = PPFD_LED / zeta_LED
Q_canopy = P_LED,PAR × canopy_interception × canopy_absorptance
Q_floor  = (P_LED,PAR − Q_canopy) × floor_absorptance
Q_escape = P_LED,PAR − Q_canopy − Q_floor
R_transpiration = R_solar,above_canopy + P_LED,PAR
PPFD_crop = PPFD_solar,absorbed + PPFD_LED × canopy_interception × canopy_absorptance
```

短波能量由类型化 `ShortwaveEnergyFlux` 进入中央守恒求解器；光合使用吸收光子通量；蒸腾使用太阳与 LED 的 PAR 辐射能量之和。LED PAR 辐射能量不得超过 LED action-effect 给出的非热电功率预算。组件通过显式上下文依赖连接，不直接写状态。

## 简化与风险

- 假设 LED 位于覆盖层和幕布内侧，且候选 PPFD 是冠层平面入射值；现有 AGC 记录不能独立证实空间分布或位置。
- 使用单次 canopy→floor 分配；没有建模叶片角度、向上反射、多次层间反射、LED NIR/远红外光谱或灯具表面热惯性。
- `Q_escape` 是聚合的未吸收辐射边界项，不能解释为已测得的天空反射。
- 非热电功率中未由 PAR 光学预算解释的部分没有强行分配给特定热节点；不得据此声称完整灯具能量闭合。
- Greenhouses Modelica Library 的照明例子是 HPS 结构，不将其 HPS 热量/PAR 比例移植到 AGC LED。
- 5.4 转换值、LED 最大功率/PPFD、热分数与转换效率保持彼此独立的候选参数；没有通过候选轨迹改善进行联合校准。

## 实现与审计

- 新增 `CanopyAbsorbedPPFDAggregator`，仅在 `include_led_candidate=True` 时启用；V1 和无 LED 候选的太阳驱动未更改。
- 短波模块显式提供 canopy/floor PAR 吸收率；LED 模块提供非热功率预算；聚合组件同时提供光合 PPFD 与蒸腾辐射驱动。
- 新参数 `agc.v2.led.par_umol_per_j` 绑定至参数注册表 `docs/results/v2_multinode_parameter_registry_20260917.json#parameters[34]`，标记 `not_calibrated_to_AGC`、未辨识、先验区间不可用。
- 独立测试检查光子—能量换算、canopy/floor/escape 能量和、输入缺失/越界、光功率预算及溯源字段；端到端 LED 候选回放保持完成。
- 本轮 LED、短波、多节点热、蒸腾、复合通量、执行器、AGC 回放和参数溯源定向回归：113 passed；B8/V1 审计回归：30 passed。参考知识库校验 `VERIFY OK`。
- 冻结 V1 六团队回放 r10 通过：42 个冻结字段无超限差异；104 个 metric 末位差异满足 `1e-12` 比较容差，最大绝对差约 `2.96e-12`。

上述结果是工程合同和 V1 冻结回放证据，不是 LED 光学参数辨识、隐藏冠层/表面温度验证、自由运行预测验收或模型晋级依据。
