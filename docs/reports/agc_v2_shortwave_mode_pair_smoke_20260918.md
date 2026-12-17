# V2 短波模型配对集成烟雾测试

状态：`experimental / hold`。同一固定 AGC 窗口，比较默认单程与多层漫反射候选；这是两区间工程敏感性检查，不是校准或预测验证。

窗索引：`1590`；各队起止时刻见机器结果。冠层反射率候选：PAR=0.1, NIR=0.05，明确标记为 synthetic、非 AGC 实测/校准。

| 团队 | 状态 | 区间 | 温度 MAE Δ (°C) | RH MAE Δ (百分点) | CO₂ MAE Δ (ppm) | PAR MAE Δ (µmol m⁻² s⁻¹) | 最大末态节点温差 (°C) | 候选短波闭合残差 (W/m²) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| tomatonuts | paired_completed_diagnostic | 2 | -0.0617167 | 0.209464 | -0.023488 | -19.297 | 2.14833 | 1.71e-13 |
| mugrow | paired_completed_diagnostic | 2 | -0.0147319 | -0.0434929 | 0.00858675 | -27.6239 | 0.482464 | 1.42e-13 |
| agrifusion | paired_completed_diagnostic | 2 | -0.0570553 | 0.193487 | 0.0279893 | -19.5277 | 2.13254 | 1.99e-13 |
| reference | paired_completed_diagnostic | 2 | -0.0175253 | 0.0544489 | 0.00591553 | -29.6168 | 0.521843 | 1.99e-13 |
| ideas | paired_completed_diagnostic | 2 | -0.0269989 | -0.0805088 | -0.0155158 | -27.6239 | 0.486855 | 1.42e-13 |
| trigger | paired_completed_diagnostic | 2 | -0.0418445 | -0.120224 | 0.0276732 | -27.6239 | 0.488767 | 1.14e-13 |

Δ 定义为候选减单程。误差变化仅描述这段 hindsight actual-actuator replay；短窗口、合成光学参数、已知未来天气/执行器及未闭合的其他物理过程均限制解释。任何误差下降都不能单独说明候选光学参数更真实。

复跑：`python experiments/compare_v2_shortwave_replay_modes.py`。
