# Oct-15 玻璃凝结候选：保存端点顶部空气 RH 审计 20261008_r2

该审计不修改或覆盖原数值结果。RH 使用存档湿度比、顶部空气温度及结果内记录的压力情景逐端点重算，并且不把超饱和值截断到 100%。

- 来源清单：`docs/results/agc_b1_oct15_glass_condensation_full_day_candidate_20261008_r1_checkpoints/provenance/source_manifest.json`（152 项）。
- 覆盖：`both_steps_audited`；已审计步长：[0.25, 0.5]。

| 步长 s | 状态 | 已保存端点 | 压力 Pa | 端点 RH 最小值 % | 端点 RH 最大值 % | >100% 端点数 |
|---:|---|---:|---:|---:|---:|---:|
| 0.25 | completed | 288 | 101325.0 | 46.791 | 90.333 | 0 |
| 0.5 | completed | 288 | 101325.0 | 46.797 | 90.334 | 0 |

范围仅为保存的五分钟区间端点，不能替代内部子步最大 RH；压力是模型情景，不是 AGC 实测气压。隐藏状态仍未观测，模型保持 `experimental/hold`。
