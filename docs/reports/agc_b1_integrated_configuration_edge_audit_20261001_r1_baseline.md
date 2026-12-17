# B1 配置闭合—拓扑—实际通量边联合审计

场景雾化脉冲为 0 s/min；非零值只表示显式 hypothetical candidate。每个队伍/时间窗配置均在未推进状态时构造，闭合/拓扑审计与既有 FluxLedger 边图按 configuration fingerprint、队伍和起止时间逐项精确连接。任何指纹/时段不匹配会使生成失败，不做近似 join。

| 队伍 | 窗口 | configuration fingerprint | 参数闭合 | finding 状态计数 | 拓扑/状态结构 | 实际边数 |
|---|---|---|---|---|---|---:|
| tomatonuts | morning | `6d7578d42bf0…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| mugrow | morning | `db91468ddb63…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 75 |
| agrifusion | morning | `55de75506fd9…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 75 |
| reference | morning | `e7ab0bc126f1…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| ideas | morning | `32730811ee50…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 69 |
| trigger | morning | `b43351efbe3e…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| tomatonuts | midday | `f7c351072240…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 70 |
| mugrow | midday | `de74493ff2c3…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 69 |
| agrifusion | midday | `971a064c62bc…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 70 |
| reference | midday | `f71a442471d0…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| ideas | midday | `902037591305…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| trigger | midday | `c7174a72a026…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 68 |
| tomatonuts | evening | `ea11d555da3e…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| mugrow | evening | `a848159e480d…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| agrifusion | evening | `2693af1cd392…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| reference | evening | `4641100245b5…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| ideas | evening | `f3848ceb47ba…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 72 |
| trigger | evening | `337245f912cf…` | review_required | `{'closed': 25, 'documented_prior': 66, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 75 |

精确指纹匹配 18/18；目标拓扑结构完整 True；状态字段结构完整 True。Expected-edge 聚合分类：`{'observed_nonzero': 61, 'observed_zero_only': 1, 'not_observed_activation_unproven': 3}`。

`review_required`、`unknown` 与情景假设仍保留为开放证据；observed edges 只描述代码实际发出的通量，不证明 expected-edge specification 已覆盖完整物理系统。本审计不推进状态，也不改变任何运行参数。基础实测 replay 与候选动作情景仍分开解释。

机器结果：[agc_b1_integrated_configuration_edge_audit_20261001_r1_baseline.json](../results/agc_b1_integrated_configuration_edge_audit_20261001_r1_baseline.json)。模型保持 `experimental / hold`。
