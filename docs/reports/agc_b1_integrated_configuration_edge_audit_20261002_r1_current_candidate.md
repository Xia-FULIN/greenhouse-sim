# B1 配置闭合—拓扑—实际通量边联合审计

场景雾化脉冲为 5 s/min；非零值只表示显式 hypothetical candidate。每个队伍/时间窗配置均在未推进状态时构造，闭合/拓扑审计与既有 FluxLedger 边图按 configuration fingerprint、队伍和起止时间逐项精确连接。任何指纹/时段不匹配会使生成失败，不做近似 join。

| 队伍 | 窗口 | configuration fingerprint | 参数闭合 | finding 状态计数 | 拓扑/状态结构 | 实际边数 |
|---|---|---|---|---|---|---:|
| tomatonuts | morning | `effca7bf0d9d…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 77 |
| mugrow | morning | `449eb60b3e0b…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 78 |
| agrifusion | morning | `3d17337976e7…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 80 |
| reference | morning | `2a1a2c3731ea…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 76 |
| ideas | morning | `1e6592600177…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| trigger | morning | `1c8db5c0517f…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 77 |
| tomatonuts | midday | `d669498144ef…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 72 |
| mugrow | midday | `1d9455be6d80…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| agrifusion | midday | `9d678b7ef99f…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 72 |
| reference | midday | `5a1dfa7b5c47…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| ideas | midday | `f9e4a763023c…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| trigger | midday | `2868c74a2cda…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 70 |
| tomatonuts | evening | `3dd751cb61a2…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| mugrow | evening | `8d67139e17f0…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| agrifusion | evening | `001821fe70c8…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| reference | evening | `188f90f596eb…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 70 |
| ideas | evening | `876ffd7b3739…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| trigger | evening | `a4cc430166f1…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |

精确指纹匹配 18/18；目标拓扑结构完整 True；状态字段结构完整 True。Expected-edge 聚合分类：`{'observed_nonzero': 67, 'observed_zero_only': 1, 'not_observed_activation_unproven': 0}`。

`review_required`、`unknown` 与情景假设仍保留为开放证据；observed edges 只描述代码实际发出的通量，不证明 expected-edge specification 已覆盖完整物理系统。本审计不推进状态，也不改变任何运行参数。基础实测 replay 与候选动作情景仍分开解释。

机器结果：[agc_b1_integrated_configuration_edge_audit_20261002_r1_current_candidate.json](../results/agc_b1_integrated_configuration_edge_audit_20261002_r1_current_candidate.json)。模型保持 `experimental / hold`。
