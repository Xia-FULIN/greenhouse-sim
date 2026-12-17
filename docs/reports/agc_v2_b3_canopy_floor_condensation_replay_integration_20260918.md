# B3 冠层/地面凝结：AGC 回放链路集成审计

日期：2026-09-18  
状态：`candidate` / `experimental` / `promotion_status=hold`

## 本次补齐

`run_v2_agc_multinode_airflow_replay.py` 现在可显式接收冠层、地面凝结系数及隐藏表面初值情景偏移，并逐团队统计凝结水质量、配对潜热和活跃子步。所有新增参数默认不启用凝结；未提供系数时仍为 `None`。候选只通过既有 `MultiNodeThermalFluxGenerator → FluxBundle → CentralConservationSolver` 更新状态，不另写状态或旁路守恒求解器。

凝结情景通过独立的输出文件名后缀留存，避免覆盖原有多节点回放结果。报告同时记录参数为 analyst scenario，而非 AGC 测量、校准参数或 GreenLight/Greenhouses 默认值。

## 六团队受控情景

复跑命令：

```powershell
C:\Users\xfl\anaconda\python.exe experiments/run_v2_agc_multinode_airflow_replay.py --intervals 2 --start-index 1590 --canopy-condensation-coefficient 1e-5 --floor-condensation-coefficient 1e-5 --cold-canopy-floor-offset-c 10
```

该情景对每队使用同一数据集索引窗口（每队 2 个区间），两项传质系数均显式设为 `1e-5 kg m-2 s-1 / humidity-ratio`；冠层与地面隐藏初始温度都比第一条实测室内空气温度低 10°C。后者是人为设置的未观测初始化情景，只用于测试冷表面凝结链路，不是温室实测或合理性确认。

| 团队 | 冠层凝结 (kg/m²) | 地面凝结 (kg/m²) | 活跃子步（冠层/地面） | 最大通量余额残差 |
|---|---:|---:|---:|---:|
| tomatonuts | 5.86×10⁻⁷ | 5.91×10⁻⁷ | 41 / 42 | 1.80×10⁻⁹ |
| mugrow | 0 | 0 | 0 / 0 | 1.87×10⁻⁹ |
| agrifusion | 8.17×10⁻⁷ | 8.25×10⁻⁷ | 54 / 55 | 1.70×10⁻⁹ |
| reference | 4.79×10⁻⁷ | 4.81×10⁻⁷ | 36 / 36 | 1.78×10⁻⁹ |
| ideas | 1.25×10⁻⁸ | 1.26×10⁻⁸ | 8 / 9 | 1.75×10⁻⁹ |
| trigger | 1.76×10⁻⁸ | 1.79×10⁻⁸ | 12 / 12 | 1.73×10⁻⁹ |

凝结质量与对应潜热使用同一凝结率，`Q_latent = m_cond × 2.45 MJ/kg`。`mugrow` 在该设置下没有达到表面凝结条件；这正说明模块不会无条件生成凝结通量。六队均完成回放，通量余额残差处于约 `2×10⁻⁹` 以下。

完整逐队数据和自动生成报告：

- `docs/results/agc_v2_multinode_airflow_replay_diagnostic_20260918_cond-c1em05-f1em05-cold10.json`
- `docs/reports/agc_v2_multinode_airflow_replay_diagnostic_20260918_cond-c1em05-f1em05-cold10.md`

## 证据边界与剩余工作

- 此结果证明参数可配置、冷表面条件可触发通量、凝结水和潜热进入既有中央更新链并保持数值账本闭合。
- 凝结系数与隐藏温度均未从 AGC 数据辨识；显式冷表面情景不是数据验证，逐时温湿残差也不是自由运行预测得分。
- 冠层/地面液态水被作为凝结水边界排出；尚无表面液膜储量、再蒸发、润湿滞后或排水动力学。
- 在未人为降低隐藏表面初温的原回放场景中，六团队窗口均未触发冠层/地面凝结。因此当前 AGC 回放没有提供自然发生该过程的证据。
- V1、默认配置、模型状态和晋级状态未改变；没有把候选方程或参数提升为默认。

## 验证

- `tests/test_v2_agc_multinode_airflow_replay.py`：`3 passed`，包括默认关闭与显式候选回放账本检查。
- 全量测试：`457 passed`。
