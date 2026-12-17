# B1 历史源绑定测试夹具归档 20261020_r1

## 归档范围

- 用例数：20（16 个测试函数展开）。
- 测试源：`tests/test_b8_capture_builder.py`，SHA-256 `0b35c29ddb9231bec0d9aa12fac3d9d539c27d951f4b18f38bdaed7de9d1f630`。
- 对照 B8 快照：`docs/results/agc_b8_authoritative_gate_inputs_20261008_r299.json`，SHA-256 `26c20c2d8851a150540e11c18333b321f3049e3a40fcb9a1a8f28edc7b6c595d`。
- 拒收策略：`strict=True` 且仅将 `RuntimeError` 视为预期拒收；不得放宽或把 XPASS 当成通过。
- 归档状态：仅归档测试身份与拒收策略；没有重新运行这些历史数值结果，也没有把它们接纳为当前源码证据。

## 测试用例

| 测试用例 | 源码行 | 历史结果引用数 | 拒收策略 |
|---|---:|---:|---|
| `test_b8_b1_registration_sequence_rejects_stale_fine_step_evidence` | 543 | 0 | strict xfail / RuntimeError |
| `test_oct15_current_source_six_team_historical_artifacts_are_rejected` | 991 | 0 | strict xfail / RuntimeError |
| `test_oct15_r4_stale_partial_checkpoints_are_rejected` | 1025 | 1 | strict xfail / RuntimeError |
| `test_oct15_r4_stale_live_partial_matrix_snapshot_is_rejected[revision=r2,completed=6]` | 1053 | 0 | strict xfail / RuntimeError |
| `test_oct15_r4_stale_live_partial_matrix_snapshot_is_rejected[revision=r3,completed=6]` | 1053 | 0 | strict xfail / RuntimeError |
| `test_oct15_r4_stale_live_partial_matrix_snapshot_is_rejected[revision=r4,completed=8]` | 1053 | 0 | strict xfail / RuntimeError |
| `test_oct15_r4_stale_live_partial_matrix_snapshot_is_rejected[revision=r6,completed=8]` | 1053 | 0 | strict xfail / RuntimeError |
| `test_oct15_r4_stale_live_partial_matrix_snapshot_is_rejected[revision=r7,completed=9]` | 1053 | 0 | strict xfail / RuntimeError |
| `test_oct15_r4_stale_completed_matrix_is_rejected` | 1078 | 1 | strict xfail / RuntimeError |
| `test_oct15_r4_stale_three_team_step_comparison_is_rejected` | 1103 | 1 | strict xfail / RuntimeError |
| `test_oct15_r4_stale_reference_prefix_diagnostic_is_rejected` | 1128 | 1 | strict xfail / RuntimeError |
| `test_historical_reference_path_ablation_is_rejected` | 1207 | 2 | strict xfail / RuntimeError |
| `test_b1_stale_glass_condensation_sensitivity_is_rejected` | 1857 | 6 | strict xfail / RuntimeError |
| `test_b1_stale_top_air_glass_candidate_is_rejected` | 2510 | 1 | strict xfail / RuntimeError |
| `test_b1_stale_greenhouses_glass_condensation_refresh_is_rejected` | 2552 | 2 | strict xfail / RuntimeError |
| `test_b1_stale_daylight_glass_condensation_control_is_rejected` | 2600 | 2 | strict xfail / RuntimeError |
| `test_b1_stale_cold_humid_glass_condensation_replay_is_rejected` | 2623 | 2 | strict xfail / RuntimeError |
| `test_b1_stale_glass_condensation_flux_activity_is_rejected` | 2671 | 1 | strict xfail / RuntimeError |
| `test_b1_stale_distinct_regime_flux_activity_is_rejected` | 2698 | 1 | strict xfail / RuntimeError |
| `test_b1_stale_exact_rh_failure_substep_record_is_rejected` | 2747 | 3 | strict xfail / RuntimeError |

## 证据边界

That historical numerical results are current-source, scientifically valid, or admissible; source-bound numerical reruns remain required.

模型保持 `experimental`，晋级状态保持 `hold`。
