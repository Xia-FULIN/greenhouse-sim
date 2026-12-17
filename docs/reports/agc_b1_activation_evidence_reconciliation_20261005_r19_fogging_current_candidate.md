# B1 基础回放动作对账与雾化排液边补充审计

基础回放、后仲裁合成动作矩阵和显式雾化边图是不同证据层。本版只补充一条此前未由动作矩阵覆盖的雾化未蒸发液体排液边；不重写基础回放标签，也不把候选情景称为 AGC 实测。

| 路径 | 基础回放状态 | 候选动作情景/边图 | 正通量运行数 | 守恒/相变 |
|---|---|---|---:|---:|
| hydronic_supply_to_pipe | `observed_nonzero` | `roof_ventilation_plus_hydronic_heating` | 18/18 | 18/18 / 18/18 |
| co2_injection | `observed_nonzero` | `ventilation_co2_and_irrigation` | 18/18 | 18/18 / 18/18 |
| irrigation_delivery | `observed_zero_only` | `ventilation_co2_and_irrigation` | 18/18 | 18/18 / 18/18 |
| fogging_vaporization | `not_observed_activation_unproven` | `ventilation_plus_fogging_pulses` | 18/18 | 18/18 / 18/18 |
| fogging_un_evaporated_liquid_drainage | `not_observed_activation_unproven` (unchanged) | hypothetical fogging edge graph | 18/18; 450 nonzero substeps | closure `pass`; phase/heat/water cancellation residuals 0 |

## 补充证据

六队×三窗口、每个五分钟窗口 300 个一秒子步的显式 `5 s/min` 雾化情景中，边 `fogging → drainage`（`fogging.un_evaporated_liquid_drainage`）在 18/18 个运行出现，450 个子步为非零。水汽蒸发边与蒸发潜热边共享 `v2_fogging_water_partition_candidate_v1:evaporated_fog_water`；多域闭合审计 18/18 运行通过，5,400 子步无运行错误。

该结果证明的是声明情景中的候选软件边和账本闭合。它不证明比赛中雾化器曾启动、5 s/min 是真实脉冲、未蒸发比例已校准，或模型预测了实际雾化响应。原基础实测执行器回放仍为 `not_observed_activation_unproven`。

## 输入和复现

本版沿用已冻结的基础无雾化图、候选雾化边图和多域闭合结果，不覆盖历史产物。源码哈希逐项复核；7 项明确登记的诊断/审计元数据变更不冒称为当前哈希，其他不匹配仍会拒绝。历史哈希、当前哈希及具体变更范围如下：

- `greenhouse_digital_twin/audit/v2_run_closure.py`：`b1538433f20d11ee7a87ada1b7bc1b3eeadfa95e7c2ede663fabb2d15d193f5e` → `af0c1322a2102d8cd5cec46f8d8e474e62449da28c5f1027908c9974f9801880`；closure-audit classification metadata only: inactive parameter bindings and non-physical I/O components are reported as not_applicable, including explicitly disabled null-valued optional parameters; V2 simulation equations, integration, and emitted FluxLedger records unchanged。
- `greenhouse_digital_twin/climate/conservation_solver.py`：`666f0a90d9871368a9f797d015e23947f74dcac2b34602963f51529d4d40c9bb` → `152a34db9c15969866b755948926db2a13cc969a7d87da660e6e87c8e7b11c35`；failure-path RH boundary diagnostics only; successful flux/state update equations unchanged。
- `greenhouse_digital_twin/climate/fogging_effect.py`：`8c45c6086e7a38841bf6bfd91a91bc005276e336d94e4bff2d65c0af3bec8e46` → `37fef5dee9f7ba96557d462ef67ed1ce8f967b0cfd32ce28d1fae219b03d9033`；fogging parameter-binding metadata only: indoor-air thermal capacity is marked inactive when the initial-air-temperature limiter is selected; fogging flux equations and V2 integration unchanged。
- `greenhouse_digital_twin/control/agc_targets.py`：`309667246cde78242dafc065a9533fa798df350d1d5bbb3816aaffe873ea8764` → `328d8555715ee6130e8f9c313ee3055f73222d103044bbfa8ce4b1209243c091`；added an explicit set of AGC-writable setpoint field names for MPC authority checks; target parsing, actuator realization, and physical flux calculations unchanged。
- `greenhouse_digital_twin/control/constrained_predictive_controller.py`：`7904c816c26d30d3e16e3c451c7bb3b047eafc692da91eb3a92d78c42f713e44` → `897110cc326ca10dd87180741f6db8e40e3ebe3c0cebbaa9323a0b903b3ce753`；MPC candidate and base-setpoint fields now require explicit AGC writable-setpoint authority, finite values, and declared in-range bounds; objective scoring and physical flux equations unchanged。
- `greenhouse_digital_twin/core/v2_closed_loop.py`：`e841e5ae11bb83a1eb9ef59d11310a05cd83ddc6a17075ecf5f4742a3ae89b56` → `ca5585ad2bbafd9de9ab6fb73cc8fec5b6d2cf8633c11a5e161cda7f2ad67213`；closed-loop estimator correction ledger now snapshots the latest observation timing, delay approximation, effective variance, innovation, and state-component deltas; controller decisions, V2 physical fluxes, integration, and base replay labels are unchanged。
- `greenhouse_digital_twin/validation/splits.py`：`071ff6cffb6f91c12931f1aa59d25b2319dcb1666455efe2e2586c35b4ecb840` → `d27650f2913d9b6470c42018e9118d2cb1d07272ef959467c158eb6955e93a15`；B5 split-boundary validation only: reject overlapping partitions and duplicate timestamps across the temporal cutoff; greenhouse runtime equations and emitted physical fluxes unchanged。

复现：`python -m experiments.reconcile_b1_fogging_drainage_edge_evidence --json-output docs/results/agc_b1_activation_evidence_reconciliation_20261004_r17_fogging_current_candidate.json --report-output docs/reports/agc_b1_activation_evidence_reconciliation_20261004_r17_fogging_current_candidate.md`；定向回归：`python -m pytest tests\test_b1_fogging_drainage_evidence_reconciliation.py tests\test_b1_activation_evidence_reconciliation.py -q`。

模型状态继续为 `experimental`，晋级状态继续为 `hold`。
