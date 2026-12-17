# B1-D 六团队雾化步长收敛矩阵

生成时间 UTC：2026-09-29T02:35:37.937100+00:00；团队 6 × 对齐时段 3 × 雾化工况 2；预期配对 36。
固定同一 300 s AGC 回放输入，以 0.5 s / 1 s 比较；较细步长仅为离散参照。雾化输出是明确 analyst scenario，并非 AGC 实测执行器状态。
温度、湿度比、CO₂与守恒阈值取自既有 whole-state convergence tolerance registry，不因本矩阵调整。

| 团队 | 时段 | 工况 | max ΔT °C | max Δw kg/kg | max ΔCO₂ ppm | 雾化剂量差 kg/m² | 检查 |
|---|---|---|---:|---:|---:|---:|---|
| tomatonuts | morning | fogging_only | 0.0065999 | 3.0317e-06 | 0.0043638 | 1.3878e-17 | 通过 |
| tomatonuts | morning | ventilation_plus_fogging | 0.0062485 | 2.2596e-06 | 0.0070308 | 1.3878e-17 | 通过 |
| mugrow | morning | fogging_only | 0.028362 | 1.4855e-05 | 0.0016938 | 1.3878e-17 | 通过 |
| mugrow | morning | ventilation_plus_fogging | 0.0017251 | 2.4998e-06 | 0.0040136 | 1.3878e-17 | 通过 |
| agrifusion | morning | fogging_only | 0.004553 | 1.5717e-06 | 0.0038414 | 1.3878e-17 | 通过 |
| agrifusion | morning | ventilation_plus_fogging | 0.00075212 | 4.246e-06 | 0.0084778 | 1.3878e-17 | 通过 |
| reference | morning | fogging_only | 0.0095687 | 4.3863e-06 | 0.0076628 | 1.3878e-17 | 通过 |
| reference | morning | ventilation_plus_fogging | 0.0061969 | 1.2121e-06 | 0.0014618 | 1.3878e-17 | 通过 |
| ideas | morning | fogging_only | 0.0020271 | 1.2259e-06 | 0.0011187 | 1.3878e-17 | 通过 |
| ideas | morning | ventilation_plus_fogging | 0.010079 | 4.0677e-06 | 0.0051144 | 1.3878e-17 | 通过 |
| trigger | morning | fogging_only | 0.012391 | 6.732e-06 | 0.0059074 | 1.3878e-17 | 通过 |
| trigger | morning | ventilation_plus_fogging | 0.010352 | 9.5039e-06 | 0.0038095 | 1.3878e-17 | 通过 |
| tomatonuts | midday | fogging_only | 0.0047397 | 1.5409e-06 | 0.014067 | 1.3878e-17 | 通过 |
| tomatonuts | midday | ventilation_plus_fogging | 0.0041856 | 4.6426e-06 | 0.030598 | 1.3878e-17 | 通过 |
| mugrow | midday | fogging_only | 0.003753 | 1.816e-06 | 0.0010007 | 1.3878e-17 | 通过 |
| mugrow | midday | ventilation_plus_fogging | 0.0034076 | 2.4343e-06 | 0.0015128 | 1.3878e-17 | 通过 |
| agrifusion | midday | fogging_only | 0.0017618 | 1.7811e-06 | 0.010668 | 1.3878e-17 | 通过 |
| agrifusion | midday | ventilation_plus_fogging | 0.0016629 | 1.8083e-06 | 0.0080756 | 1.3878e-17 | 通过 |
| reference | midday | fogging_only | 0.0032113 | 2.3113e-06 | 0.022037 | 1.3878e-17 | 通过 |
| reference | midday | ventilation_plus_fogging | 0.0024793 | 2.6168e-06 | 0.019481 | 1.3878e-17 | 通过 |
| ideas | midday | fogging_only | 0.0019592 | 1.9168e-06 | 0.0026559 | 1.3878e-17 | 通过 |
| ideas | midday | ventilation_plus_fogging | 0.0018325 | 1.9349e-06 | 0.0025727 | 1.3878e-17 | 通过 |
| trigger | midday | fogging_only | 0.0043349 | 2.4475e-06 | 0.031513 | 1.3878e-17 | 通过 |
| trigger | midday | ventilation_plus_fogging | 0.0048971 | 3.1534e-06 | 0.033483 | 1.3878e-17 | 通过 |
| tomatonuts | evening | fogging_only | 0.00047958 | 1.1968e-06 | 0.00068129 | 1.3878e-17 | 通过 |
| tomatonuts | evening | ventilation_plus_fogging | 0.0018169 | 8.0803e-07 | 0.006439 | 1.3878e-17 | 通过 |
| mugrow | evening | fogging_only | 0.0018706 | 8.0154e-07 | 0.0014872 | 1.3878e-17 | 通过 |
| mugrow | evening | ventilation_plus_fogging | 0.010438 | 4.0665e-06 | 0.0012229 | 1.3878e-17 | 通过 |
| agrifusion | evening | fogging_only | 0.003233 | 1.3548e-06 | 0.001184 | 1.3878e-17 | 通过 |
| agrifusion | evening | ventilation_plus_fogging | 0.0025462 | 2.9828e-06 | 0.019988 | 1.3878e-17 | 通过 |
| reference | evening | fogging_only | 0.003813 | 3.9718e-06 | 0.0004686 | 1.3878e-17 | 通过 |
| reference | evening | ventilation_plus_fogging | 0.0041851 | 1.9378e-06 | 0.070232 | 1.3878e-17 | 通过 |
| ideas | evening | fogging_only | 0.0047752 | 2.4021e-06 | 0.00032199 | 1.3878e-17 | 通过 |
| ideas | evening | ventilation_plus_fogging | 0.0016862 | 1.4793e-06 | 0.0088295 | 1.3878e-17 | 通过 |
| trigger | evening | fogging_only | 0.0061935 | 6.8886e-06 | 0.0016099 | 1.3878e-17 | 通过 |
| trigger | evening | ventilation_plus_fogging | 0.0037001 | 1.5828e-06 | 0.0063174 | 1.3878e-17 | 通过 |

完成配对 36/36；运行错误 0；未通过配对 0。
结果仅支持此日期、窗口、情景及参数下的数值离散比较。库存平衡通过不证明机理正确；AGC 未发布真实雾化输出，不能用于雾化动作因果验证或参数校准。
模型保持 `experimental`，`promotion_status=hold`。
