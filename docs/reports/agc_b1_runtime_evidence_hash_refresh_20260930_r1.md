# AGC B1：当前运行代码源指纹下的多域边图与雾化证据链刷新 r1

日期：2026-09-30  
范围：更新基础/候选图、预期边审计、通量闭合和雾化排液对账的当前版本；旧日期结果保留  
模型状态：`experimental`；`promotion_status=hold`

## 背景与决定

全量测试曾有两项雾化排液对账失败。核验发现不是账本数值失败，而是旧边图携带的运行源码清单有 19 个哈希已过期；旧雾化闭合清单另有一个过期哈希。过期来源包括多域回放编排与多节点组件的后续实现更新。

为保留审计真实性，本次没有放宽哈希比较，也没有覆盖 2026-09-29 结果，而是使用当前代码重新运行同一声明配置，并为新产物单独编号。

## 新结果链

| 产物 | 范围/结果 |
|---|---|
| [基础多域边图 r8](../results/agc_b1_multidomain_edge_graph_20260930_r8_baseline.json) | 六团队 × 三个共同时间窗，共 18 次运行；87 种唯一边 |
| [基础预期边审计 r10](../results/agc_b1_expected_edge_spec_audit_20260930_r10_baseline.json) | 61 条 observed-nonzero、1 条 observed-zero-only、3 条 activation-unproven；未登记边 0 |
| [雾化候选边图 r7](../results/agc_b1_multidomain_edge_graph_20260930_r7_fogging_candidate.json) | 同 18 次运行；显式假设 5 s/min 雾化脉冲；87 种唯一边 |
| [雾化预期边子集 r13](../results/agc_b1_expected_edge_spec_audit_20260930_r13_fogging_candidate_subset.json) | `subset_only`；3 条登记边均 observed-nonzero，0 条 activation-unproven；其余 84 条边属子集规格之外，不作为完整覆盖结论 |
| [雾化多域闭合 r8](../results/agc_b1_multidomain_flux_closure_20260930_r8_fogging_candidate.json) | 18 次运行、5400 个 1 s 子步；状态差可由 typed ledger 重算，`audit_status=pass`；内部热/水/CO₂边抵消及相变潜热配对残差为 0 |
| [雾化激活证据对账 r8](../results/agc_b1_activation_evidence_reconciliation_20260930_r8_fogging_candidate.json) | `base_replay_statuses_mutated=false`；未决路径 0；保留“仅假设情景成立、非 AGC 动作响应验证”的限定 |

另有 r12 输出曾使用完整 expected-edge profile，而非雾化 subset contract；现改名为 `r12_fogging_full_profile_candidate`，明确其范围不同，不被 r13 subset reconciliation 引用。

## 验证

- 新基础图、雾化图和闭合结果内嵌的源指纹逐项与当前工作树比较：过期项均为 0。
- 雾化排液对账和 V1 当前回放指纹测试：`6 passed`。
- 本次后续完整测试：`882 passed`。
- V1 当前回放 r6 仍独立验证六团队、42 个冻结团队字段；其他历史 V1 基线结果没有重写。

## 证据边界

这条链只证明当前候选实现于这些所选 AGC 时间窗中输出了声明通量边，且状态变化可由通量账本闭合。雾化输入是人为设定场景，不是发布的实际设备输出；因此它不证明 AGC 曾执行该动作、不辨识真实雾化响应，也不证明预测性能。全局模型仍为 `experimental/hold`。
