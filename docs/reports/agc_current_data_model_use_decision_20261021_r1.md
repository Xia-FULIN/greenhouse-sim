# 仅用现有 AGC 数据的模型用途与复杂度裁决 r1

## 裁决

当前工作只使用 manifest 中已有 AGC 发布数据。冻结 V1 单区路径继续保留为历史条件回放参考，不称为真实物理结构或数据辨识出的最简充分模型。共享通风和聚合热储能只保留为显式参数情景；M3/M4、多节点及所有未观测状态不进入推荐默认。虚拟闭环只能称透明控制代理，不称 Priva 重建。

## 为什么不按旧 M0–M4 分数排序

旧 M0–M4 分数和由其直接汇总的 r1 推荐不用于本裁决的当前数值排名：它们的运行源码签名早于后续 `physics.py` 变化。现有路径影响审计支持有限的代码路径结论，但没有重新计算整组旧分数；因此旧结果保留为历史开发证据，不刷新其哈希，也不把它们当作当前源码验证。

## 当前数据允许的用途

- 24 个 manifest 文件当前哈希匹配；这只确认文件身份。重打包表不重复计为独立样本，来源未闭合的补充汇总不作为校准或验证标签。
- 任何按时间或隔间切分都仍是内部评价；没有未触碰的外部测试集证据。
- setpoint、VIP、实测执行器状态、计量字段和天气扰动保持不同语义。未知可用时间不假设为零延迟。
- 隐藏节点只有在直接观测约束，或固定可追溯的情景先验下才可用于敏感性分析。
- 不将有限网格等价包络称作 Raue 剖面似然或参数置信区间。

## 候选处置

| 路径 | 当前状态 | 允许用途 | 停止/简化决定 |
|---|---|---|---|
| frozen V1 single-zone compatibility path | reference_only | retrospective conditional replay under declared observed weather and actuator boundaries | preserve historical behavior; do not silently change V1 defaults |
| shared-airflow M1 | candidate_scenario | conservation-consistent heat/water-vapor/CO2 exchange sensitivity with explicit geometry and flow assumptions | keep opt-in; no additional ventilation degrees of freedom until current-data stability gates pass |
| lumped thermal-storage M2 | bounded_scenario | prior-bounded aggregate thermal-memory sensitivity | do not split the aggregate node into more hidden thermal states |
| combined M3 and integrated M4 multi-node branch | research_scenario_only | explicitly parameterized structural sensitivity and engineering-path tests | retain for reproducible research only; no promotion based on historical development windows |
| setpoint-driven virtual operation | surrogate_scenario_only | transparent rule-based ClimateComputerSurrogate with explicit availability scenarios | keep setpoint, VIP, realized output, meter, and disturbance as separate fields; unknown availability remains unavailable |
| glass, top-air, canopy, floor, screen, root-zone, pipe-wall hidden states | scenario_or_disabled | fixed, sourced, explicitly labeled sensitivity cases only | do not add to the recommended default |

## 停止增加复杂度的门槛

1. Direct observation constraint or a fixed, source-traceable prior scenario is required.
2. Near-equivalent parameter combinations must give stable target-output and decision directions.
3. A predeclared temporal/compartment internal evaluation must show useful joint multi-output or decision gain across teams and periods.
4. Gain must persist over reasonable initialization and prior ranges and exceed runtime, maintenance, and failure-mode costs.
5. No per-window retuning, test-period correction, clipping, or boundary relaxation may create the gain.
6. If any condition is unmet, keep the mechanism scenario-only or simplify; do not promote it.

## 证据与限制

当前输入及来源哈希见机器结果 `agc_current_data_model_use_decision_20261021_r1.json`。当前 B8 捕获为 r76，源码新鲜度为 `matches_registered_capture`；门禁仍 `ready=false`，模型仍 `experimental / hold`。这份裁决不声称模型预测验证已通过，也不声称冻结 V1 已被当前数据证明充分。

GreenLight 与 Greenhouses Modelica Library 仅作为方程/组件边界参考；它们的默认参数不能替代 AGC 参数或观测。
