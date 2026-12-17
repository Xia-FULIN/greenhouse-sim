# B8 r54→r60 拒收事件差异与处置（2026-10-21）

## 对比规则

以 `(registration, batch, reason)` 为事件键，并保留重复出现次数；原因文字改变时单独列为“原因修订”，不能把它悄悄算作原事件已解决。原始捕获不可变，本报告不修改拒收状态。

r54 有 35 个拒收事件、31 个唯一注册器/原因组合；r60 有 40 个事件、36 个唯一组合。r60 中 34 个事件与 r54 完全一致，6 个是新增或原因修订；旧列表另有 1 个事件不再以相同键出现。完整逐项对应见 JSON。

## 新增/修订事件的当前影响

| 注册器 | 影响评估 | 当前处置 |
|---|---|---|
| `_register_b4_vip_read_only_boundary` | control-boundary smoke evidence; outside the current physical model-choice result | remain rejected; no hash refresh or numerical admission |
| `_register_b8_minimum_model_selection_decision_r3` | decision_relevant; narrowly covered by the separate M0-M3 zero-flow path-impact reconciliation, but original signature remains stale | remain rejected; retain the separate bounded impact reconciliation only |
| `_register_b1_current_source_action_support_stratification` | diagnostic support stratification; not itself causal or independent validation | remain rejected; no hash refresh or numerical admission |
| `_register_b3_observation_anchored_initialization` | hidden-state initialization diagnostic; does not establish hidden-state observability | remain rejected; no hash refresh or numerical admission |
| `_register_b1_current_workspace_fine_step_and_v1_audit` | V1 baseline/fine-step source evidence; separate zero-flow path proof does not reproduce its convergence metrics | remain rejected; no hash refresh or numerical admission |
| `_register_b1_oct15_source_frozen_refresh` | multi-node/full-day historical numerical evidence; not required for the current simple-model default and not covered by M0-M3 reconciliation | remain rejected; no full-day rerun unless required by a named decision |

## 当前裁定

最低复杂度 M0–M3 数值摘要的旧来源签名仍未通过注册；单独的零流量路径核对只说明本次代码修复不会触发既有 M0–M3 场景中的零流量分支，并未重跑、重签或重新接纳旧数值。多节点/Oct-15 全日类旧记录与当前简单模型选择不是同一问题，继续排除在当前可支持结论之外。

没有必要为了减少拒收计数而重跑所有历史事件。只有当某项数值证据会改变当前模型决策时，才安排与该证据对应的最小重跑；否则保留为历史拒收。当前 B8 仍 `ready=false`，模型状态 `experimental / hold`。

逐项原因、继承的既有处置及源文件哈希见同目录 JSON。
