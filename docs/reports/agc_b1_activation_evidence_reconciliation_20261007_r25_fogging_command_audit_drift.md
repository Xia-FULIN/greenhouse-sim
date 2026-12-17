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

本版沿用已冻结的基础无雾化图、候选雾化边图和多域闭合结果，不覆盖历史产物。源码哈希逐项复核；8 项明确登记的诊断/审计元数据变更不冒称为当前哈希，其他不匹配仍会拒绝。历史哈希、当前哈希及具体变更范围如下：

- `greenhouse_digital_twin/climate/observed_co2_dosage.py`：`a90173237493fe159354a358bef798ecb075dfd61444c86dc0c878ced2e51881` → `5afc0c69c70294596cfc8b70796fd4168b77fef426d0fe0312f9ca66aab5a3e9`；added a fail-closed consistency check for unresolved cumulative-counter reset metadata at the observed CO2 dosage boundary; the registered fogging/drainage replays bind no ObservedCO2DosageFluxGenerator and the guard is not called by their component graphs, so their emitted fogging, drainage, phase-change, and closure values are unchanged; retain this source mismatch as explicit non-exercised diagnostic drift。
- `greenhouse_digital_twin/control/__init__.py`：`c2cfd409e5a01303555c1a15a6dddab2462a59b9f5efaf3d466fb126ee0f991f` → `cd35fabae0be7898e362f4dc214ab1c926d98735fc213e56d9c68c49b6882cc9`；exports ExplicitCommandBoundsArbiter from the public control package; the saved fogging/drainage evidence uses measured-actuator replay and does not instantiate the V2 closed-loop command bridge or this arbiter。
- `greenhouse_digital_twin/control/climate_computer.py`：`fb5f4a82f4755dd5a3c3da8426597fa9f5c0c7a7b8cd9a7bb92f338f347f7ae2` → `93ff580b48cb5e6c892f44f28b9fecda1778b9708469961f59f407fdf8064275`；records the surrogate's pre-limit command separately from the limited command; command value generation and the applied value remain unchanged, and the registered B1 edge graphs replay realized actuator outputs without executing the climate-computer surrogate; physical fluxes and replay labels are unaffected。
- `greenhouse_digital_twin/control/constraints.py`：`1c9051f8c4f2c7c4a4c756d991425a64cf3f19cf654315c25282cf35d4d20848` → `14e40cf71a10cf581d758e103715d685441221fe800fcf44745f00c750b042b6`；adds an opt-in command-bound arbiter for closed-loop commands; the saved fogging/drainage evidence uses measured-actuator replay and does not call this command-arbitration module。
- `greenhouse_digital_twin/control/delayed_estimation_session.py`：`9e48de75f91dc03bfdaf467f7d8e04715af96901f28a4fee41ac56d6bc7b2484` → `2dfc1a97498e2a5467ce603a8de68eed48096a1545ccb89d82729abfaa04d3c9`；added consistency checks between an observation's recorded controller_read_time and the explicit delayed-assimilation read time, including snapshot restore; the registered fogging/drainage runs do not create or assimilate sensor observations and do not invoke this session, so candidate edges and closure outputs are unchanged; retain this source mismatch as explicit non-exercised diagnostic drift。
- `greenhouse_digital_twin/control/rule_based_controller.py`：`1e550a37677a1e58e232cbb7e24fdc295f13689a78bf7c062d33df1a3782fda2` → `0db4d87978aaf727f081847d8bcb8fe164fe1e250eae51d31fb001c495a51d53`；removed the legacy fallback that promoted read-only VIP feedback fields into actuator targets; the registered B1 evidence runs replay measured actuator outputs and do not execute this supervisory rule controller, so the control-authority boundary is not exercised and physical fluxes, integration, and fogging/drainage evidence are unchanged; retain the artifacts as historical physics diagnostics, not a current-source controller replay。
- `greenhouse_digital_twin/core/v2_closed_loop.py`：`ca5585ad2bbafd9de9ab6fb73cc8fec5b6d2cf8633c11a5e161cda7f2ad67213` → `159856c3edd2d87dad8bd78242882a5ef58401e5f9c7777c0d76be678a10bc5e`；preserves the surrogate's pre-limit request separately from its applied command, then adds the opt-in command-bound arbiter after roof-window mapping and validates specialized interlock output; saved fogging/drainage evidence uses V2 actual-actuator replay and does not execute V2ClosedLoopRuntime。
- `greenhouse_digital_twin/core/v2_runtime.py`：`75cb50c40e03acc9599927de84301a3cbf8afb4eca809104ffa62e4db15f0554` → `07d76e6a3577ed2c9f340f21e0bbbca76cf69b50adaa7e68e39f460fdde2bde4`；added fail-closed timestamp checks for held commands and nested requested/applied command timestamps; the registered B1 edge graphs are actual-actuator replays driven through V2ActuatorReplayRunner, so they supply realized actuator outputs rather than held or scheduled commands; no command timestamp guard is exercised and physical flux composition/integration is unchanged for these evidence runs。
- 历史模型源码漂移 `greenhouse_digital_twin/climate/composite_flux.py`：`d2dcaa11737617d5a6b099488a3b0569eb6a1d6399dbb379ad59082b46576e17` → `a0849e310878d33daefb9fcfa6a71f99453eb2ff9f297562b1b3a0aed2846adb`；runtime behavior changed: the composite now rejects missing or unresolved declared state/geometry inputs. The archived graph and closure outputs predate this guard; no equivalence is assumed. Retain these artifacts as historical structural diagnostics only, not current-source replay or promotion evidence。

复现：`python -m experiments.reconcile_b1_fogging_drainage_edge_evidence --json-output docs/results/agc_b1_activation_evidence_reconciliation_20261007_r25_fogging_command_audit_drift.json --report-output docs/reports/agc_b1_activation_evidence_reconciliation_20261007_r25_fogging_command_audit_drift.md`；定向回归：`python -m pytest tests\test_b1_fogging_drainage_evidence_reconciliation.py tests\test_b1_activation_evidence_reconciliation.py -q`。

模型状态继续为 `experimental`，晋级状态继续为 `hold`。
