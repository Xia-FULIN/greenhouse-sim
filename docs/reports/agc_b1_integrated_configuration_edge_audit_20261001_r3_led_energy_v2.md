# B1 配置闭合—拓扑—实际通量边联合审计

场景雾化脉冲为 5 s/min；非零值只表示显式 hypothetical candidate。每个队伍/时间窗配置均在未推进状态时构造，闭合/拓扑审计与既有 FluxLedger 边图按 configuration fingerprint、队伍和起止时间逐项精确连接。任何指纹/时段不匹配会使生成失败，不做近似 join。

| 队伍 | 窗口 | configuration fingerprint | 参数闭合 | finding 状态计数 | 拓扑/状态结构 | 实际边数 |
|---|---|---|---|---|---|---:|
| tomatonuts | morning | `05980f0bef56…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 77 |
| mugrow | morning | `46343057eb50…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 78 |
| agrifusion | morning | `357b7ec2abb6…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 80 |
| reference | morning | `a5a54a16b3fe…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 76 |
| ideas | morning | `2a2c8628350e…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| trigger | morning | `d5108aa3c3a5…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 77 |
| tomatonuts | midday | `726a99e28289…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 72 |
| mugrow | midday | `e0174bbc0203…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| agrifusion | midday | `063b51078d31…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 72 |
| reference | midday | `b991a85c76a3…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| ideas | midday | `4dffb4a45c03…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| trigger | midday | `319e9a4ef3d6…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 70 |
| tomatonuts | evening | `84b2cf1d0106…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| mugrow | evening | `1fb57fae2786…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |
| agrifusion | evening | `f9caad4962e6…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 74 |
| reference | evening | `b0263c458ea4…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 70 |
| ideas | evening | `07f3d09b2b4d…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 71 |
| trigger | evening | `35bf132d707e…` | review_required | `{'closed': 25, 'documented_prior': 67, 'scenario_assumption': 167, 'unknown': 16}` | structurally_complete / state=True | 73 |

精确指纹匹配 18/18；目标拓扑结构完整 True；状态字段结构完整 True。Expected-edge 聚合分类：`{'observed_nonzero': 67, 'observed_zero_only': 1, 'not_observed_activation_unproven': 0}`。

`review_required`、`unknown` 与情景假设仍保留为开放证据；observed edges 只描述代码实际发出的通量，不证明 expected-edge specification 已覆盖完整物理系统。本审计不推进状态，也不改变任何运行参数。基础实测 replay 与候选动作情景仍分开解释。

机器结果：[agc_b1_integrated_configuration_edge_audit_20261001_r3_led_energy_v2.json](../results/agc_b1_integrated_configuration_edge_audit_20261001_r3_led_energy_v2.json)。模型保持 `experimental / hold`。
