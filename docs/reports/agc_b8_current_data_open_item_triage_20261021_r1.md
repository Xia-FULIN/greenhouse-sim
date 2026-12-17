# B8 开放项：当前数据范围分流 r1

来源为 B8 r97（SHA-256 `d017a4b50a967a85cfd48bae336924447d7f2e92d2466bffbd70008ed8713c3c`），新鲜度检查匹配。共 114 条开放项文本，去重后 111 项；重复出现 3 次，其中 53 条为历史/当前证据登记拒收记录。
本报告只做分流：**没有关闭任何 gate、重跑温室物理模型或提升模型状态**。B8 仍 `ready=false`，模型保持 `experimental / hold`。

## 分流总览

| 处置 | 唯一事项数 | 当前数据范围内的含义 |
|---|---:|---|
| `scenario_only_or_simplify_no_parameter_fit` | 13 | Missing observability/calibration means keep bounded scenario or simplify/disable; do not fit hidden parameters. |
| `provenance_or_redistribution_review` | 9 | Check local source lineage/notices; unresolved external rights/original records stay open. |
| `resolve_or_bound_from_current_records_and_documents` | 15 | Potentially resolvable from current CSVs and official local documents; unknown semantics remain unknown if evidence does not decide them. |
| `unavailable_under_current_data_scope` | 21 | Cannot be established from the current AGC release; do not claim independent/operational validation. |
| `current_source_reproduction_or_rejection_record` | 53 | Can be regenerated or re-rejected from current local data/code; not evidence that the underlying scientific gate is passed. |

## 可继续用现有材料处理

优先处理字段/单位/分母/时间粒度对账、官方文档版本差异、源码与历史证据的复现或明确拒收，以及可在现有数据范围内重算的内部诊断。检查通过只说明语义或产物可复核，不会自动证明预测正确。

## 只能保留为情景，或简化/停用

窗有效面积和流量系数、隐藏表面/顶部空气/冠层温度、凝结液膜、独立管路热状态、根区库存、雾化交付等，没有现有直接观测或独立校准时不拟合其自由参数。只保留来源明确、范围有界的情景；若所需控制体/输入连边界都无法定义，则当前用途停用该过程。

## 当前数据无法证明的事项

外部独立留出、AGC/Priva命令到设备的独立响应、未发布的控制器读取/预测版本时间、缺失的现场温度/流量/水量观测，以及生产级不确定性和操作控制收益，不能由现有回放或内部数据切分替代。当前数据可做内部时间/隔间阻塞评价，但必须披露其已开发暴露；不能称为独立外部验证。

## 逐项清单

JSON 按批次保留每条原始开放文本、重复次数、建议处置、证据边界和下一步。任何条目仍保持开放，直到对应权威证据和原门禁条件都通过。

模型最低复杂度裁决继续以冻结 V1 回顾性参考、P1 聚合热储能有界情景、完整多节点仅研究/情景对照为边界；不能把 V1 称为已辨识的最简充分物理模型。
