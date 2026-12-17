# B1 配置闭合—拓扑—实际通量边联合审计

场景雾化脉冲为 5 s/min；非零值只表示显式 hypothetical candidate。每个队伍/时间窗配置均在未推进状态时构造，闭合/拓扑审计与既有 FluxLedger 边图按 configuration fingerprint、队伍和起止时间逐项精确连接。任何指纹/时段不匹配会使生成失败，不做近似 join。

| 队伍 | 窗口 | configuration fingerprint | 参数闭合 | finding 状态计数 | 拓扑/状态结构 | 实际边数 |
|---|---|---|---|---|---|---:|
| tomatonuts | morning | `025d36eb307d…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 77 |
| mugrow | morning | `c75713ad75e8…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 78 |
| agrifusion | morning | `78524a673e45…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 77 |
| reference | morning | `93416ec72499…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 76 |
| ideas | morning | `49d59f0f1156…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| trigger | morning | `d8899d7b7fca…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 77 |
| tomatonuts | midday | `9b968833bdfd…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 72 |
| mugrow | midday | `ecdf6158e53c…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| agrifusion | midday | `c213847fff8b…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 72 |
| reference | midday | `2a607f935b25…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| ideas | midday | `f0ce85289af7…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| trigger | midday | `3f1a1e88ff64…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 70 |
| tomatonuts | evening | `4926320351a4…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| mugrow | evening | `1deb26f62d05…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| agrifusion | evening | `921332e749a2…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| reference | evening | `b9641b942f01…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 70 |
| ideas | evening | `02ce097e3237…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| trigger | evening | `68feabd28147…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |

精确指纹匹配 18/18；目标拓扑结构完整 True；状态字段结构完整 True。Expected-edge 聚合分类：`{'observed_nonzero': 64, 'observed_zero_only': 1, 'not_observed_activation_unproven': 0}`。

`review_required`、`unknown` 与情景假设仍保留为开放证据；observed edges 只描述代码实际发出的通量，不证明 expected-edge specification 已覆盖完整物理系统。本审计不推进状态，也不改变任何运行参数。基础实测 replay 与候选动作情景仍分开解释。

机器结果：[agc_b1_integrated_configuration_edge_audit_20261001_r2_fogging_hypothetical.json](../results/agc_b1_integrated_configuration_edge_audit_20261001_r2_fogging_hypothetical.json)。模型保持 `experimental / hold`。
