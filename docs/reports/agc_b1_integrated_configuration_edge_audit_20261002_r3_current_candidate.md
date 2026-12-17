# B1 配置闭合—拓扑—实际通量边联合审计

场景雾化脉冲为 0 s/min；非零值只表示显式 hypothetical candidate。每个队伍/时间窗配置均在未推进状态时构造，闭合/拓扑审计与既有 FluxLedger 边图按 configuration fingerprint、队伍和起止时间逐项精确连接。任何指纹/时段不匹配会使生成失败，不做近似 join。

| 队伍 | 窗口 | configuration fingerprint | 参数闭合 | finding 状态计数 | 拓扑/状态结构 | 实际边数 |
|---|---|---|---|---|---|---:|
| tomatonuts | morning | `4513cb51b407…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| mugrow | morning | `04c1f4d534c9…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 75 |
| agrifusion | morning | `20ebab381184…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 78 |
| reference | morning | `857b66f371c5…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| ideas | morning | `1949c7e28030…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 69 |
| trigger | morning | `8f8f6f9d1153…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| tomatonuts | midday | `e67536d99301…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 70 |
| mugrow | midday | `cf2e04b7b2f9…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 69 |
| agrifusion | midday | `4a51c2baca28…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 70 |
| reference | midday | `c2848c6422f8…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| ideas | midday | `3e5f51cff995…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| trigger | midday | `44566d9691eb…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 68 |
| tomatonuts | evening | `a47768dd1c62…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| mugrow | evening | `c6f81f8a91bc…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| agrifusion | evening | `99f3186a88a1…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| reference | evening | `04eddaf3b085…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| ideas | evening | `b7d283c61bed…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 72 |
| trigger | evening | `9ebc1525e629…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 75 |

精确指纹匹配 18/18；目标拓扑结构完整 True；状态字段结构完整 True。Expected-edge 聚合分类：`{'observed_nonzero': 61, 'observed_zero_only': 1, 'not_observed_activation_unproven': 3}`。

`review_required`、`unknown` 与情景假设仍保留为开放证据；observed edges 只描述代码实际发出的通量，不证明 expected-edge specification 已覆盖完整物理系统。本审计不推进状态，也不改变任何运行参数。基础实测 replay 与候选动作情景仍分开解释。

未知项适用性：18 条为当前作物模型未使用的兼容状态字段；它们仍保留原始 `unknown` 状态，但从当前配置的活动未决项中单独标识。

机器结果：[agc_b1_integrated_configuration_edge_audit_20261002_r3_current_candidate.json](../results/agc_b1_integrated_configuration_edge_audit_20261002_r3_current_candidate.json)。模型保持 `experimental / hold`。
