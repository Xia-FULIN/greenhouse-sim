# T7 六队幕位事件：热幕短波光学敏感性

三臂均完成的团队：`6/6`；源 CSV 哈希匹配 manifest：`True`。

基准并非 AGC 标定值：当前配置取自合成收敛测试夹具（PAR/NIR 透射率 0.4/0.3、吸收率 0.3/0.4）。透明与反射端点是研究者设定的范围情景。

只改变热幕的 PAR/NIR 透射/吸收参数情景，保留 blackout 幕、热幕实际位置、幕间空气交换、表面热/长波通量、执行器与天气回放。透明和全反射两端只是敏感性边界，不表示 AGC 实测材料属性。

各数值为情景臂减现有配置的六队等权平均端点 RMSE 差；正数表示情景误差更大。

| 场景 | T RMSE差 °C | RH RMSE差 pp | CO₂ RMSE差 ppm | PAR RMSE差 μmol m⁻² s⁻¹ |
|---|---:|---:|---:|---:|
| transparent_energy_screen | +0.036727 | -0.50614 | -2.5196 | -4.5718 |
| fully_reflective_energy_screen | +0.055608 | -0.72609 | -4.152 | +3.1152 |

## 团队配对差值

| 团队 | 幕位变化 pp | 场景 | T °C | RH pp | CO₂ ppm | PAR μmol m⁻² s⁻¹ |
|---|---:|---|---:|---:|---:|---:|
| tomatonuts | 77.4 | transparent_energy_screen | +0.2891 | -1.6738 | +0.74861 | -15.582 |
| tomatonuts | 77.4 | fully_reflective_energy_screen | +0.46803 | -2.3166 | -0.67802 | +10.778 |
| mugrow | 89.7 | transparent_energy_screen | -0.0062933 | +0.02657 | +0.0078499 | -0.15041 |
| mugrow | 89.7 | fully_reflective_energy_screen | +0.005235 | -0.023529 | -0.0055762 | +0.10031 |
| agrifusion | 80.9 | transparent_energy_screen | -0.10957 | -0.45436 | +0.4232 | -5.737 |
| agrifusion | 80.9 | fully_reflective_energy_screen | -0.16616 | -0.60465 | -0.4717 | +3.8261 |
| reference | 85.8 | transparent_energy_screen | +0.032012 | -0.84656 | -16.349 | -4.2604 |
| reference | 85.8 | fully_reflective_energy_screen | +0.027092 | -1.1845 | -23.765 | +2.8517 |
| ideas | 72.0 | transparent_energy_screen | +0.0093163 | -0.050214 | -0.040362 | -0.30416 |
| ideas | 72.0 | fully_reflective_energy_screen | -0.018657 | -0.13411 | +0.072071 | +0.20281 |
| trigger | 72.4 | transparent_energy_screen | +0.0058031 | -0.038441 | +0.0922 | -1.3968 |
| trigger | 72.4 | fully_reflective_energy_screen | +0.018114 | -0.093125 | -0.063467 | +0.9325 |

## 解释边界

- 透明/全反射两端是参数敏感性情景，不是对 AGC 热幕材料属性的测量或拟合。
- PAR 仅对数据中存在的实测端点评分；各臂实际可评分端点数以 JSON 为准。
- 这些回顾性窗口已经用于开发；条件回放不能替代独立预测验证。
- 同期动作和隐藏状态先验仍可能影响结果，RMSE 差不能解释为幕布动作因果效应。
- 不拟合、不晋级；候选仍 `experimental / hold`，V1 默认路径不变。
