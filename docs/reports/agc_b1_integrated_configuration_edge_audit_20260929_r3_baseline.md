# B1 配置闭合—拓扑—实际通量边联合审计

场景雾化脉冲为 0 s/min；非零值只表示显式 hypothetical candidate。每个队伍/时间窗配置均在未推进状态时构造，闭合/拓扑审计与既有 FluxLedger 边图按 configuration fingerprint、队伍和起止时间逐项精确连接。任何指纹/时段不匹配会使生成失败，不做近似 join。

| 队伍 | 窗口 | configuration fingerprint | 参数闭合 | finding 状态计数 | 拓扑/状态结构 | 实际边数 |
|---|---|---|---|---|---|---:|
| tomatonuts | morning | `68de191cb4c5…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| mugrow | morning | `a33a955f53d8…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 76 |
| agrifusion | morning | `3cbc6bc084e3…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| reference | morning | `5dee53034c3c…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| ideas | morning | `8bd95f51fcc4…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 68 |
| trigger | morning | `4b89ef9c5b17…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 72 |
| tomatonuts | midday | `2a37fb86f9c9…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 70 |
| mugrow | midday | `4e8d69231782…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 69 |
| agrifusion | midday | `2dfc581cbf98…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 70 |
| reference | midday | `c710579c3fc2…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| ideas | midday | `c1b901070050…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| trigger | midday | `e6b8f5c5b9b5…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 68 |
| tomatonuts | evening | `56e046a9aa5d…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| mugrow | evening | `0bbe22cc70c6…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| agrifusion | evening | `19ee08b727f6…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| reference | evening | `301a17b2184a…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| ideas | evening | `5c429bcca5f4…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 72 |
| trigger | evening | `16b276a21cf8…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |

精确指纹匹配 18/18；目标拓扑结构完整 True；状态字段结构完整 True。Expected-edge 聚合分类：`{'observed_nonzero': 59, 'observed_zero_only': 2, 'not_observed_activation_unproven': 4}`。

`review_required`、`unknown` 与情景假设仍保留为开放证据；observed edges 只描述代码实际发出的通量，不证明 expected-edge specification 已覆盖完整物理系统。本审计不推进状态，也不改变任何运行参数。基础实测 replay 与候选动作情景仍分开解释。

机器结果：[agc_b1_integrated_configuration_edge_audit_20260929_r3_baseline.json](../results/agc_b1_integrated_configuration_edge_audit_20260929_r3_baseline.json)。模型保持 `experimental / hold`。
