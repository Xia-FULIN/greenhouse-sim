# B8 拒收登记分诊 r1

来源：不可变捕获 `docs/results/agc_b8_authoritative_gate_inputs_20261021_r85.json`。本审计不改变原拒收，不将历史数值恢复为当前证据。

共 41 项拒收：B1 38 项, B5 1 项, B7 1 项, B8 1 项。

## 解释边界

- 拒收表示：The registered numerical claim was not admitted under the current source/signature contract.
- 不表示：It does not establish that the physical result is false; the original artifact remains historical and must not be presented as current-source evidence.
- 当前模型用途决定：The separately registered current-data model-use decision supports the frozen V1 path as a retrospective reference and hidden states as bounded scenarios/disabled by default.
- 替代边界：T6 current-source comparison is not claimed to reproduce the separate Oct-15 reference diagnostics; no per-mechanism successor is asserted unless explicitly listed.
- 后续规则：Rerun a rejected diagnostic only if a current decision or claim depends on that specific mechanism; otherwise preserve it as historical, keep its scientific uncertainty explicit, and do not expand default complexity.

## 逐项记录

| 批次 | 登记函数 | 分类 | 原拒收原因 | 当前替代证据 |
|---|---|---|---|---|
| B7 | `_register_b7_mugrow_current_source_pilot` | stale_or_incomplete_source_signature | RuntimeError: B7 Mugrow current-source pilot is stale, inconsistent, or overstates validation: report_hash_references_and_scope_limits | `无：不主张已替代` |
| B1 | `_register_b1_absolute_zero_boundary` | source_currency_not_established | RuntimeError: B1 absolute-zero audit source is missing or has drifted: greenhouse_digital_twin/audit/v2_run_closure.py | `无：不主张已替代` |
| B8 | `_register_b8_minimum_model_selection_decision_r3` | stale_or_incomplete_source_signature | RuntimeError: minimum-model selection r3 is stale or crosses its internal-only adoption boundary | `docs/results/agc_current_data_model_use_decision_20261021_r2.json` |
| B1 | `_register_b1_current_source_action_support_stratification` | stale_or_incomplete_source_signature | RuntimeError: current-source action-support stratification is missing, stale, or overclaims causal evidence | `无：不主张已替代` |
| B1 | `_register_b1_current_source_timing_boundary_r26` | stale_or_incomplete_source_signature | RuntimeError: refreshed T7 timing/profile evidence is stale or overstates semantics | `无：不主张已替代` |
| B1 | `_register_b1_harvest_economics_complexity_r17` | stale_or_incomplete_source_signature | RuntimeError: harvest/economics evidence is stale, incomplete, or overstates outcome validation | `无：不主张已替代` |
| B1 | `_register_b1_t5_profile_admissibility_r18` | stale_or_incomplete_source_signature | RuntimeError: T5 profile decision is stale or incorrectly claims formal likelihood intervals | `无：不主张已替代` |
| B1 | `_register_b1_t1_supplementary_data_boundary_r21` | stale_or_incomplete_source_signature | RuntimeError: T1 data-role boundary is stale or overstates validation independence | `无：不主张已替代` |
| B1 | `_register_b1_current_workspace_fine_step_and_v1_audit` | stale_or_incomplete_source_signature | RuntimeError: B1 V1 replay audit is stale or differs beyond its declared frozen-baseline policy | `无：不主张已替代` |
| B1 | `_register_b1_oct15_reference_rh_boundary_attribution` | source_currency_not_established | RuntimeError: Oct-15 local RH attribution is incomplete or exceeds its evidence boundary | `无：不主张已替代` |
| B1 | `_register_b1_oct15_current_source_six_team_convergence` | stale_or_incomplete_source_signature | RuntimeError: saved Oct-15 six-team result is incomplete, stale, or crosses its evidence boundary | `无：不主张已替代` |
| B1 | `_register_b1_oct15_source_frozen_refresh` | source_currency_not_established | RuntimeError: r5 frozen-source result has source/data signature drift: ['experiments/run_b1_oct15_source_frozen_refresh.py', 'experiments/run_v2_agc_multinode_airflow_replay.py', 'experiments/run_v2_b1_multinode_timestep_convergence.py', 'experiments/run_v2_p1_integrated_timestep_convergence.py', 'greenhouse_digital_twin/audit/v2_run_closure.py', 'greenhouse_digital_twin/climate/canopy_ppfd.py', 'greenhouse_digital_twin/climate/coupling.py', 'greenhouse_digital_twin/climate/multinode_thermal.py', 'greenhouse_ | `无：不主张已替代` |
| B1 | `_register_b1_oct15_r4_partial_checkpoints` | stale_or_incomplete_source_signature | RuntimeError: r4 checkpoint input is missing or stale: experiments/run_v2_agc_multinode_airflow_replay.py | `无：不主张已替代` |
| B1 | `_register_b1_oct15_r4_live_partial_audit` | stale_or_incomplete_source_signature | RuntimeError: r4 live input hash is stale: experiments/run_v2_agc_multinode_airflow_replay.py | `无：不主张已替代` |
| B1 | `_register_b1_oct15_r4_live_partial_audit` | stale_or_incomplete_source_signature | RuntimeError: r4 live input hash is stale: experiments/run_v2_agc_multinode_airflow_replay.py | `无：不主张已替代` |
| B1 | `_register_b1_oct15_r4_live_partial_audit` | stale_or_incomplete_source_signature | RuntimeError: r4 live input hash is stale: experiments/run_v2_agc_multinode_airflow_replay.py | `无：不主张已替代` |
| B1 | `_register_b1_oct15_r4_live_partial_audit` | stale_or_incomplete_source_signature | RuntimeError: r4 live input hash is stale: experiments/run_v2_agc_multinode_airflow_replay.py | `无：不主张已替代` |
| B1 | `_register_b1_oct15_r4_live_partial_audit` | stale_or_incomplete_source_signature | RuntimeError: r4 live input hash is stale: experiments/run_v2_agc_multinode_airflow_replay.py | `无：不主张已替代` |
| B1 | `_register_b1_oct15_r4_completed_matrix` | stale_or_incomplete_source_signature | RuntimeError: B1 final matrix has missing or stale source/data hashes | `无：不主张已替代` |
| B1 | `_register_b1_oct15_r4_completed_team_pairs` | stale_or_incomplete_source_signature | RuntimeError: r4 paired checkpoint input is missing or stale: experiments/run_v2_agc_multinode_airflow_replay.py | `无：不主张已替代` |
| B1 | `_register_b1_oct15_r4_reference_boundary_prefix` | stale_or_incomplete_source_signature | RuntimeError: Reference boundary input is missing or stale: experiments/run_v2_agc_multinode_airflow_replay.py | `无：不主张已替代` |
| B1 | `_register_b1_reference_current_source_path_ablation` | stale_or_incomplete_source_signature | RuntimeError: current-source Reference path-ablation evidence is missing, stale, or overstates its boundary | `无：不主张已替代` |
| B1 | `_register_b1_oct15_reference_rh_step_sensitivity` | stale_or_incomplete_source_signature | RuntimeError: Oct-15 RH step-sensitivity attribution is incomplete, stale, or crosses its evidence boundary | `无：不主张已替代` |
| B1 | `_register_b1_oct15_glass_condensation_sensitivity` | stale_or_incomplete_source_signature | RuntimeError: Oct-15 glass-condensation sensitivity evidence is stale, inconsistent, or crosses its calibration boundary | `无：不主张已替代` |
| B1 | `_register_b1_roof_window_peak_six_team_fine_step` | stale_or_incomplete_source_signature | RuntimeError: B1 roof-window peak source evidence is missing or stale: ['experiments/run_v2_agc_multinode_airflow_replay.py', 'greenhouse_digital_twin/climate/multinode_thermal.py', 'greenhouse_digital_twin/core/v2_runtime.py'] | `无：不主张已替代` |
| B1 | `_register_b1_screen_transition_six_team_fine_step` | stale_or_incomplete_source_signature | RuntimeError: B1 screen-transition source evidence is missing or stale: ['experiments/run_v2_agc_multinode_airflow_replay.py', 'greenhouse_digital_twin/climate/multinode_thermal.py', 'greenhouse_digital_twin/core/v2_runtime.py'] | `无：不主张已替代` |
| B1 | `_register_b1_reference_near_saturation_flux_ledger` | stale_or_incomplete_source_signature | RuntimeError: B1 ventilation-event audit has missing/stale sources: ['replay_experiment'] | `无：不主张已替代` |
| B1 | `_register_b1_top_air_glass_natural_convection_candidate` | stale_or_incomplete_source_signature | RuntimeError: B1 top-air/glass candidate source fingerprint is stale: experiments\run_v2_agc_multinode_airflow_replay.py | `无：不主张已替代` |
| B1 | `_register_b1_greenhouses_glass_condensation_current_source_refresh` | stale_or_incomplete_source_signature | RuntimeError: B1 current-source Greenhouses condensation refresh is stale, incomplete, or overclaimed | `无：不主张已替代` |
| B1 | `_register_b1_glass_condensation_daylight_negative_control` | stale_or_incomplete_source_signature | RuntimeError: B1 daytime negative-control source hash is stale: experiments/run_v2_agc_multinode_airflow_replay.py | `无：不主张已替代` |
| B1 | `_register_b1_glass_condensation_cold_humid_sensitivity` | stale_or_incomplete_source_signature | RuntimeError: B1 cold/humid replay source hash is stale: experiments/run_v2_agc_multinode_airflow_replay.py | `无：不主张已替代` |
| B1 | `_register_b1_glass_condensation_flux_activity_windows` | stale_or_incomplete_source_signature | RuntimeError: B1 glass-condensation flux-activity source hash is stale: experiments/audit_b1_glass_condensation_screened_window_coverage.py | `无：不主张已替代` |
| B1 | `_register_b1_glass_condensation_distinct_regime_flux_activity` | stale_or_incomplete_source_signature | RuntimeError: B1 distinct-regime source hash is stale: experiments/audit_b1_glass_condensation_screened_window_coverage.py | `无：不主张已替代` |
| B1 | `_register_b1_reference_rh_failure_substep_time` | stale_or_incomplete_source_signature | RuntimeError: B1 exact RH failure-substep evidence is stale, incomplete, or overstates its boundary | `无：不主张已替代` |
| B1 | `_register_b1_reference_screen_flow_sensitivity` | stale_or_incomplete_source_signature | RuntimeError: B1 screen-flow sensitivity evidence is stale, incomplete, or overstates its boundary | `无：不主张已替代` |
| B1 | `_register_b1_reference_second_screen_flow_sensitivity` | stale_or_incomplete_source_signature | RuntimeError: B1 second-window screen-flow sensitivity is stale, incomplete, or overstates its boundary | `无：不主张已替代` |
| B1 | `_register_b1_reference_glass_condensation_second_window` | stale_or_incomplete_source_signature | RuntimeError: B1 second-window condensation evidence is stale, incomplete, or overstates its scope | `无：不主张已替代` |
| B5 | `_register_b5_timestamp_aligned_lag_diagnostic` | source_currency_not_established | RuntimeError: B5 timestamp diagnostic input changed: greenhouse_digital_twin/audit/v2_run_closure.py | `无：不主张已替代` |
| B1 | `_register_b1_oct15_glass_condensation_full_day_candidate` | stale_or_incomplete_source_signature | RuntimeError: B1 Oct-15 full-day condensation candidate is stale, incomplete, or crosses its evidence boundary | `无：不主张已替代` |
| B1 | `_register_b1_reference_preboundary_water_flux_ledger` | stale_or_incomplete_source_signature | RuntimeError: B1 Reference water ledger source is stale: experiments/run_v2_agc_multinode_airflow_replay.py | `无：不主张已替代` |
| B1 | `_register_b1_historical_source_bound_fixture_archive` | stale_or_incomplete_source_signature | RuntimeError: B1 historical source-bound fixture archive is stale, incomplete, or weakens rejection | `无：不主张已替代` |

未重跑历史 Oct-15/多节点分支。当前 T6 的 60 窗口结果只支持对应的内部比较和复杂度停止裁决，不冒充这些旧分支的逐机制复现。模型仍 `experimental / hold`。
