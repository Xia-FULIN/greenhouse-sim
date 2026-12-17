# T7 五类可选配置单区间运行筛查

只对同一个已使用过的 Reference 5 分钟区间运行五种候选配置。这个筛查检查实际运行链和即时状态差异，不构成独立验证。

源文件：`timeseries/reference.csv`；SHA-256：`2aad86c83fececf647b746daaecee1087cf41d8828aa8d3de060c15f08c51cd8`。天气和控制按同刻可用情景处理；温室外边界及执行器先验保持显式情景。

| 配置 | 运行状态 | 步数 | 温度变化 °C | RH变化百分点 | CO₂变化 ppm | 非零候选通量组件 |
|---|---:|---:|---:|---:|---:|---|
| base_led | 完成 | 300 | -1.46182 | 0.172301 | 3.76675 | candidate_co2_dosing, candidate_hydronic_pipe |
| irrigation_scenario | 完成 | 300 | -1.46182 | 0.172301 | 3.76675 | candidate_irrigation_supply, candidate_co2_dosing, candidate_hydronic_pipe |
| fogging_scenario | 完成 | 300 | -1.95861 | 6.36978 | 5.55411 | candidate_fogging_scenario, candidate_co2_dosing, candidate_hydronic_pipe |
| surface_film_candidate | 完成 | 300 | -1.46182 | 0.172301 | 3.76675 | candidate_co2_dosing, candidate_hydronic_pipe |
| pipe_condensation_candidate | 完成 | 300 | -1.46182 | 0.172301 | 3.76675 | candidate_co2_dosing, candidate_hydronic_pipe |

## 解释限制

- 同一区间和共同输入边界提高了工程对照的可比性，但不是数据留出；区间已在既有开发/审计中反复使用。
- 情景模块即使能运行，也只证明实现可以计算，不证明参数、状态或输入动作符合温室现场。
- 报告保留运行失败；没有通过删除失败情景或状态裁剪制造成功。
- 所有配置保持 `experimental / hold`。
## 观测到的凝结必要条件情景筛查

六团队共找到 4 个有效区间，满足同刻非零实测管温低于 Magnus 露点近似。该规则只表示可能具备凝结热力学条件，不能证明管表凝结实际发生。

| 团队 | 时间 | 管温 °C | 计算露点 °C | 基线 ΔRH百分点 | 候选 ΔRH百分点 | 凝结水积分 kg/m² | 候选非零通量组件 |
|---|---|---:|---:|---:|---:|---:|---|

| ideas | 2024-09-29T02:30:00+00:00 | 16.60 | 17.09 | 1.5990144657147027 | 1.328755980808893 | 0.000137 | candidate_hydronic_pipe |
| ideas | 2024-10-21T07:10:00+00:00 | 18.40 | 18.72 | -3.8941463666754146 | -3.91175421351889 | 1.46e-05 | candidate_hydronic_pipe |
| ideas | 2024-10-24T04:35:00+00:00 | 16.10 | 17.22 | -17.49406394736812 | -17.574729026371372 | 6.84e-05 | candidate_hydronic_pipe |
| ideas | 2024-10-26T21:00:00+00:00 | 18.30 | 18.48 | -3.927909476574044 | -3.938545170940671 | 6.93e-06 | candidate_hydronic_pipe |

露点计算是从同刻 T/RH 派生的筛查量；选择这些区间仅为路径触发测试，不用于参数校准、效果评分或独立验证。
