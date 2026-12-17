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

本版沿用已冻结的基础无雾化图、候选雾化边图和多域闭合结果，不覆盖历史产物。源码哈希逐项复核；3 项明确登记的诊断/审计元数据变更不冒称为当前哈希，其他不匹配仍会拒绝。历史哈希、当前哈希及具体变更范围如下：

- `greenhouse_digital_twin/control/climate_computer.py`：`fb5f4a82f4755dd5a3c3da8426597fa9f5c0c7a7b8cd9a7bb92f338f347f7ae2` → `93ff580b48cb5e6c892f44f28b9fecda1778b9708469961f59f407fdf8064275`；records the surrogate's pre-limit command separately from the limited command; command value generation and the applied value remain unchanged, and the registered B1 edge graphs replay realized actuator outputs without executing the climate-computer surrogate; physical fluxes and replay labels are unaffected。
- `greenhouse_digital_twin/core/v2_closed_loop.py`：`ca5585ad2bbafd9de9ab6fb73cc8fec5b6d2cf8633c11a5e161cda7f2ad67213` → `8c05ef6aac8e47aa35775d94971429b21f9d979c5697f7d83414ccb23c8762fe`；preserves the surrogate's pre-limit request and limit reasons separately from the applied command; the registered B1 edge graphs are actual-actuator replays through V2ActuatorReplayRunner and bypass this controller bridge, while actuator steppers consume the unchanged applied command; physical fluxes, integration, and the registered replay labels are unaffected。
- `greenhouse_digital_twin/core/v2_runtime.py`：`75cb50c40e03acc9599927de84301a3cbf8afb4eca809104ffa62e4db15f0554` → `07d76e6a3577ed2c9f340f21e0bbbca76cf69b50adaa7e68e39f460fdde2bde4`；added fail-closed timestamp checks for held commands and nested requested/applied command timestamps; the registered B1 edge graphs are actual-actuator replays driven through V2ActuatorReplayRunner, so they supply realized actuator outputs rather than held or scheduled commands; no command timestamp guard is exercised and physical flux composition/integration is unchanged for these evidence runs。
- 历史模型源码漂移 `greenhouse_digital_twin/climate/composite_flux.py`：`d2dcaa11737617d5a6b099488a3b0569eb6a1d6399dbb379ad59082b46576e17` → `a0849e310878d33daefb9fcfa6a71f99453eb2ff9f297562b1b3a0aed2846adb`；runtime behavior changed: the composite now rejects missing or unresolved declared state/geometry inputs. The archived graph and closure outputs predate this guard; no equivalence is assumed. Retain these artifacts as historical structural diagnostics only, not current-source replay or promotion evidence。

复现：`python -m experiments.reconcile_b1_fogging_drainage_edge_evidence --json-output docs/results/agc_b1_activation_evidence_reconciliation_20261006_r24_fogging_command_audit_drift.json --report-output docs/reports/agc_b1_activation_evidence_reconciliation_20261006_r24_fogging_command_audit_drift.md`；定向回归：`python -m pytest tests\test_b1_fogging_drainage_evidence_reconciliation.py tests\test_b1_activation_evidence_reconciliation.py -q`。

模型状态继续为 `experimental`，晋级状态继续为 `hold`。
