# AGC T7 LED–PAR 观测关系与物理通量路径核对（r1）

日期：2026-10-20  
结论状态：边界审计；不构成灯具校准、独立验证或模型晋级。

## 问题

T7 在限定观测支持域内给出的 LED→PAR 传感器有效斜率，是否能与当前 V2 LED 物理光子通量直接合并，或证明物理参数合理？

## 代码事实

- `EffectiveLedParObservationCandidate` 使用冻结 T7 周块分析的共享斜率 193.6874526 μmol m⁻² s⁻¹ / 100% realized LED；这是传感器预测关系，只在室外全球辐射≤5 W/m² 且 blackout 实测位置≥90% 时支持。
- V2 的 `LEDActionEffectFluxGenerator` 根据 `V2LEDActuatorParameters` 生成 `ShortwavePhotonFlux`，并由中央求解器进入物理状态。因此两条路径若在同一 PAR 预测中重复加和，会双计 LED 项。
- 当前参数注册表的 `max_ppfd_umol_m2_s=180` 标注为按地面面积的 100% 开度候选值，来源是舍入后的 pooled activation coefficient，且传感器位置影响未解决。
- LED `efficiency` 注册值为 1.0，但注明传感器位置与灯具效率未被分别辨识；运行情景范围为 0.75–1.0。不能把 1.0 解释为实测灯具效率。

## 量级核对（仅情景）

按当前物理接口，100% 开度的 photon flux 为：

```text
max_ppfd × activation_fraction × efficiency
```

故当前中央情景为 180 μmol m⁻² s⁻¹（180×1×1），0.75–1.0 效率情景为 135–180 μmol m⁻² s⁻¹。T7 观测斜率 193.687 比中央物理情景高 13.687 μmol m⁻² s⁻¹（约 7.6%）；它也高于上述情景范围上界。

这个接近程度**不能作为一致性验证**：两数的统计对象不同。T7 是特定暗环境、blackout 幕闭合条件下 PAR 传感器读数对已实现 LED 开度的有效增量；物理参数是按地面面积定义的候选入射光子通量。灯具布置、传感器位置/方向、冠层遮挡、空间平均方式、数据时间对齐与发布字段测量位置都可能造成差异。现有数据没有为这些因素提供足够独立约束。

## 工程裁决

1. 保留观测候选为单独的传感器预测修正，不把它作为物理 `FluxBundle` 输入。
2. 保留 V2 LED 通量候选，但 `max_ppfd` 与 `efficiency` 继续标记为候选/未校准；不因量级相近调参或晋级。
3. 若一个评估链同时使用物理 LED 光子通量和观测修正，必须证明观测基线明确排除了 LED 物理贡献；否则该链路判为重复计数并拒绝评分。
4. 目前停止新增 LED 隐状态、灯具效率自由参数或团队专属斜率。只有新证据能约束传感器与物理光子通量之间的映射，或预先冻结的独立预测/决策评估稳定改善，才重新开启复杂度。

## 证据边界

- 可复核：T7 结果文件 SHA-256 `EBAF4B8B21077DFEE02F87C5169F08DC5E5FBC2F04AC20B218734ECEFA6CEE74`；参数定义见 `docs/parameter_registry_v1.json` 与 `greenhouse_digital_twin/actuators/v2_led.py`。
- 未证实：T7 斜率是灯具实际 PPFD；V2 `max_ppfd` 是 AGC 实测；`efficiency=1` 是光学效率；物理与观测两数接近代表模型正确。
- 本核对没有修改原始数据、参数、运行默认或物理方程，也没有执行新的预测性能检验。
