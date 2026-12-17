# AGC V2 B7 多起点自由运行筛查

运行时间：`2026-10-01T20:56:19.663424+00:00`。模型状态 `experimental`，晋级 `hold`。

## 设计与证据边界

六个团队分别运行四个预先固定的 24 小时窗口，起点为冻结截止点后第 0, 7, 14, 19 天；每个窗口内部步长 1 秒，不重叠，不拟合参数。汇总按团队×起点不加权，共最多 24 个 episode。六团队结果是补充时间窗口筛查，不是隔间留出。

验证分区是在此前检查过全季数据后冻结的，不能称为 untouched test。每行输入未来实测天气和历史设定值；其 available_time/controller_read_time 未知，所以结论只适用于该条件情景，不代表当时可操作的天气预报或控制信息。初始隐藏管温使用明确的室内气温先验。

## 状态误差：候选自由运行与 persistence

括号为有效 team-origin episode 数 n；缺失观测不填零。数值是每个时距末端误差汇总。

| 时距 | 变量 | 候选 MAE / RMSE | Persistence MAE / RMSE |
|---|---|---:|---:|
| 5m | 温度 (°C) | 1.756 / 2.066 (n=24) | 0.1958 / 0.3129 (n=24) |
| 5m | RH (百分点) | 4.695 / 6.112 (n=24) | 0.9667 / 1.532 (n=24) |
| 5m | CO₂ (ppm) | 96 / 127.9 (n=24) | 23.04 / 36.89 (n=24) |
| 5m | PAR (µmol m⁻² s⁻¹) | 77.76 / 106.2 (n=24) | 8.083 / 11.09 (n=24) |
| 30m | 温度 (°C) | 1.931 / 2.183 (n=24) | 0.5667 / 1.054 (n=24) |
| 30m | RH (百分点) | 13.84 / 16.18 (n=24) | 2.158 / 2.997 (n=24) |
| 30m | CO₂ (ppm) | 205 / 228.7 (n=24) | 63.42 / 92.75 (n=24) |
| 30m | PAR (µmol m⁻² s⁻¹) | 63.04 / 93.14 (n=24) | 13.21 / 22.61 (n=24) |
| 60m | 温度 (°C) | 1.387 / 1.685 (n=24) | 1.046 / 1.543 (n=24) |
| 60m | RH (百分点) | 17.43 / 19.57 (n=24) | 2.729 / 3.511 (n=24) |
| 60m | CO₂ (ppm) | 213.4 / 241.7 (n=24) | 83.29 / 108.2 (n=24) |
| 60m | PAR (µmol m⁻² s⁻¹) | 39.75 / 73.42 (n=24) | 57.75 / 81.21 (n=24) |
| 6h | 温度 (°C) | 1.036 / 1.407 (n=24) | 3.488 / 3.871 (n=24) |
| 6h | RH (百分点) | 23.43 / 24.57 (n=24) | 8.887 / 11.1 (n=24) |
| 6h | CO₂ (ppm) | 89.97 / 112.3 (n=24) | 181.6 / 215.8 (n=24) |
| 6h | PAR (µmol m⁻² s⁻¹) | 2.333 / 4.333 (n=24) | 101.8 / 126.9 (n=24) |
| 24h | 温度 (°C) | 1.863 / 2.629 (n=24) | 1.371 / 1.908 (n=24) |
| 24h | RH (百分点) | 26.79 / 30.9 (n=24) | 5.642 / 8.587 (n=24) |
| 24h | CO₂ (ppm) | 259.6 / 295.7 (n=24) | 67.58 / 107.2 (n=24) |
| 24h | PAR (µmol m⁻² s⁻¹) | 61.05 / 91.94 (n=24) | 39.62 / 70.3 (n=24) |

## 按光照和动作变化分层（描述性端点统计）

执行器误差现在按同一 `interval_end` 的实际输出评分，避免把候选端点状态与区间起点实测值错位比较。光照阈值和动作变化阈值是分析分层规则，不是官方 AGC 日夜定义或执行器死区；每组 `n` 是 team-origin 端点数，窗口/团队间相关，不能按独立样本解释。逐团队分层结果保存在 JSON。

| 分层 | 组别 | 时距 | 变量 | n | 覆盖团队数 | 候选 MAE | Persistence MAE |
|---|---|---|---|---:|---:|---:|---:|
| solar_regime | sunlit | 5m | 温度 (°C) | 24 | 6 | 1.756 | 0.1958 |
| solar_regime | sunlit | 5m | RH (百分点) | 24 | 6 | 4.695 | 0.9667 |
| solar_regime | sunlit | 5m | CO₂ (ppm) | 24 | 6 | 96 | 23.04 |
| solar_regime | sunlit | 5m | PAR (µmol m⁻² s⁻¹) | 24 | 6 | 77.76 | 8.083 |
| solar_regime | sunlit | 30m | 温度 (°C) | 24 | 6 | 1.931 | 0.5667 |
| solar_regime | sunlit | 30m | RH (百分点) | 24 | 6 | 13.84 | 2.158 |
| solar_regime | sunlit | 30m | CO₂ (ppm) | 24 | 6 | 205 | 63.42 |
| solar_regime | sunlit | 30m | PAR (µmol m⁻² s⁻¹) | 24 | 6 | 63.04 | 13.21 |
| solar_regime | sunlit | 60m | 温度 (°C) | 18 | 6 | 1.539 | 1.122 |
| solar_regime | sunlit | 60m | RH (百分点) | 18 | 6 | 17.56 | 2.744 |
| solar_regime | sunlit | 60m | CO₂ (ppm) | 18 | 6 | 212.3 | 101.1 |
| solar_regime | sunlit | 60m | PAR (µmol m⁻² s⁻¹) | 18 | 6 | 50.9 | 46.89 |
| solar_regime | sunlit | 24h | 温度 (°C) | 24 | 6 | 1.863 | 1.371 |
| solar_regime | sunlit | 24h | RH (百分点) | 24 | 6 | 26.79 | 5.642 |
| solar_regime | sunlit | 24h | CO₂ (ppm) | 24 | 6 | 259.6 | 67.58 |
| solar_regime | sunlit | 24h | PAR (µmol m⁻² s⁻¹) | 24 | 6 | 61.05 | 39.62 |
| solar_regime | low_or_dark | 6h | 温度 (°C) | 24 | 6 | 1.036 | 3.488 |
| solar_regime | low_or_dark | 6h | RH (百分点) | 24 | 6 | 23.43 | 8.887 |
| solar_regime | low_or_dark | 6h | CO₂ (ppm) | 24 | 6 | 89.97 | 181.6 |
| solar_regime | low_or_dark | 6h | PAR (µmol m⁻² s⁻¹) | 24 | 6 | 2.333 | 101.8 |
| solar_regime | low_or_dark | 60m | 温度 (°C) | 6 | 6 | 0.9311 | 0.8167 |
| solar_regime | low_or_dark | 60m | RH (百分点) | 6 | 6 | 17.05 | 2.683 |
| solar_regime | low_or_dark | 60m | CO₂ (ppm) | 6 | 6 | 216.7 | 30 |
| solar_regime | low_or_dark | 60m | PAR (µmol m⁻² s⁻¹) | 6 | 6 | 6.297 | 90.33 |
| observed_action_change | changed | 5m | 温度 (°C) | 10 | 5 | 2.22 | 0.25 |
| observed_action_change | changed | 5m | RH (百分点) | 10 | 5 | 5.116 | 1.26 |
| observed_action_change | changed | 5m | CO₂ (ppm) | 10 | 5 | 130 | 14.6 |
| observed_action_change | changed | 5m | PAR (µmol m⁻² s⁻¹) | 10 | 5 | 56.66 | 6.5 |
| observed_action_change | changed | 30m | 温度 (°C) | 16 | 6 | 1.878 | 0.5188 |
| observed_action_change | changed | 30m | RH (百分点) | 16 | 6 | 14.82 | 2.806 |
| observed_action_change | changed | 30m | CO₂ (ppm) | 16 | 6 | 213.8 | 46.88 |
| observed_action_change | changed | 30m | PAR (µmol m⁻² s⁻¹) | 16 | 6 | 55.49 | 15.75 |
| observed_action_change | changed | 60m | 温度 (°C) | 21 | 6 | 1.327 | 0.9619 |
| observed_action_change | changed | 60m | RH (百分点) | 21 | 6 | 18.15 | 2.862 |
| observed_action_change | changed | 60m | CO₂ (ppm) | 21 | 6 | 213.7 | 81.81 |
| observed_action_change | changed | 60m | PAR (µmol m⁻² s⁻¹) | 21 | 6 | 42.98 | 61.24 |
| observed_action_change | changed | 6h | 温度 (°C) | 24 | 6 | 1.036 | 3.488 |
| observed_action_change | changed | 6h | RH (百分点) | 24 | 6 | 23.43 | 8.887 |
| observed_action_change | changed | 6h | CO₂ (ppm) | 24 | 6 | 89.97 | 181.6 |
| observed_action_change | changed | 6h | PAR (µmol m⁻² s⁻¹) | 24 | 6 | 2.333 | 101.8 |
| observed_action_change | changed | 24h | 温度 (°C) | 24 | 6 | 1.863 | 1.371 |
| observed_action_change | changed | 24h | RH (百分点) | 24 | 6 | 26.79 | 5.642 |
| observed_action_change | changed | 24h | CO₂ (ppm) | 24 | 6 | 259.6 | 67.58 |
| observed_action_change | changed | 24h | PAR (µmol m⁻² s⁻¹) | 24 | 6 | 61.05 | 39.62 |
| observed_action_change | unchanged | 5m | 温度 (°C) | 14 | 6 | 1.425 | 0.1571 |
| observed_action_change | unchanged | 5m | RH (百分点) | 14 | 6 | 4.394 | 0.7571 |
| observed_action_change | unchanged | 5m | CO₂ (ppm) | 14 | 6 | 71.74 | 29.07 |
| observed_action_change | unchanged | 5m | PAR (µmol m⁻² s⁻¹) | 14 | 6 | 92.84 | 9.214 |
| observed_action_change | unchanged | 30m | 温度 (°C) | 8 | 5 | 2.037 | 0.6625 |
| observed_action_change | unchanged | 30m | RH (百分点) | 8 | 5 | 11.86 | 0.8625 |
| observed_action_change | unchanged | 30m | CO₂ (ppm) | 8 | 5 | 187.5 | 96.5 |
| observed_action_change | unchanged | 30m | PAR (µmol m⁻² s⁻¹) | 8 | 5 | 78.16 | 8.125 |
| observed_action_change | unchanged | 60m | 温度 (°C) | 3 | 2 | 1.809 | 1.633 |
| observed_action_change | unchanged | 60m | RH (百分点) | 3 | 2 | 12.42 | 1.8 |
| observed_action_change | unchanged | 60m | CO₂ (ppm) | 3 | 2 | 210.9 | 93.67 |
| observed_action_change | unchanged | 60m | PAR (µmol m⁻² s⁻¹) | 3 | 2 | 17.11 | 33.33 |
| candidate_action_change | changed | 5m | 温度 (°C) | 17 | 6 | 1.998 | 0.1765 |
| candidate_action_change | changed | 5m | RH (百分点) | 17 | 6 | 5.112 | 0.7412 |
| candidate_action_change | changed | 5m | CO₂ (ppm) | 17 | 6 | 116.1 | 22.76 |
| candidate_action_change | changed | 5m | PAR (µmol m⁻² s⁻¹) | 17 | 6 | 89.25 | 8.059 |
| candidate_action_change | changed | 30m | 温度 (°C) | 19 | 6 | 1.982 | 0.4368 |
| candidate_action_change | changed | 30m | RH (百分点) | 19 | 6 | 14.95 | 2.316 |
| candidate_action_change | changed | 30m | CO₂ (ppm) | 19 | 6 | 210 | 57.79 |
| candidate_action_change | changed | 30m | PAR (µmol m⁻² s⁻¹) | 19 | 6 | 68.19 | 14.53 |
| candidate_action_change | changed | 60m | 温度 (°C) | 20 | 6 | 1.327 | 0.965 |
| candidate_action_change | changed | 60m | RH (百分点) | 20 | 6 | 17.65 | 3 |
| candidate_action_change | changed | 60m | CO₂ (ppm) | 20 | 6 | 210.9 | 84.9 |
| candidate_action_change | changed | 60m | PAR (µmol m⁻² s⁻¹) | 20 | 6 | 43.67 | 62.25 |
| candidate_action_change | changed | 6h | 温度 (°C) | 24 | 6 | 1.036 | 3.488 |
| candidate_action_change | changed | 6h | RH (百分点) | 24 | 6 | 23.43 | 8.887 |
| candidate_action_change | changed | 6h | CO₂ (ppm) | 24 | 6 | 89.97 | 181.6 |
| candidate_action_change | changed | 6h | PAR (µmol m⁻² s⁻¹) | 24 | 6 | 2.333 | 101.8 |
| candidate_action_change | changed | 24h | 温度 (°C) | 24 | 6 | 1.863 | 1.371 |
| candidate_action_change | changed | 24h | RH (百分点) | 24 | 6 | 26.79 | 5.642 |
| candidate_action_change | changed | 24h | CO₂ (ppm) | 24 | 6 | 259.6 | 67.58 |
| candidate_action_change | changed | 24h | PAR (µmol m⁻² s⁻¹) | 24 | 6 | 61.05 | 39.62 |
| candidate_action_change | unchanged | 5m | 温度 (°C) | 7 | 3 | 1.171 | 0.2429 |
| candidate_action_change | unchanged | 5m | RH (百分点) | 7 | 3 | 3.683 | 1.514 |
| candidate_action_change | unchanged | 5m | CO₂ (ppm) | 7 | 3 | 47.08 | 23.71 |
| candidate_action_change | unchanged | 5m | PAR (µmol m⁻² s⁻¹) | 7 | 3 | 49.85 | 8.143 |
| candidate_action_change | unchanged | 30m | 温度 (°C) | 5 | 2 | 1.738 | 1.06 |
| candidate_action_change | unchanged | 30m | RH (百分点) | 5 | 2 | 9.596 | 1.56 |
| candidate_action_change | unchanged | 30m | CO₂ (ppm) | 5 | 2 | 186 | 84.8 |
| candidate_action_change | unchanged | 30m | PAR (µmol m⁻² s⁻¹) | 5 | 2 | 43.47 | 8.2 |
| candidate_action_change | unchanged | 60m | 温度 (°C) | 4 | 2 | 1.686 | 1.45 |
| candidate_action_change | unchanged | 60m | RH (百分点) | 4 | 2 | 16.34 | 1.375 |
| candidate_action_change | unchanged | 60m | CO₂ (ppm) | 4 | 2 | 225.8 | 75.25 |
| candidate_action_change | unchanged | 60m | PAR (µmol m⁻² s⁻¹) | 4 | 2 | 20.15 | 35.25 |

执行器输出同样逐团队、逐起点、逐时距保存在 JSON 中；该评分描述候选执行器生成值与观测值的差异，不等同于自由运行气候状态预测精度。

## 限制

四个时间起点只是降低单一起点偶然性的诊断扩展：同一季节、共享天气、同一控制策略和同一历史数据选择过程会使 episode 相关，24 个 episode 不能视为 24 个独立样本。未来工作若要评估真正推广能力，应冻结尚未用于选择/调参的未来季节或外部天气/隔间，并采用可用时刻的天气预报和控制输入。

### 源码指纹

- `docs\data_manifest.json`: `dd97d62745f4cf3ce1c85e46961706fde842ab6a3ded03dd62ba4ddca2b19dc8`
- `docs\results\agc_calendar_split_registry_20260918.json`: `bd3f89ef6c7f94770186a2a40f168bc47db4fe767fe84fe08855efd291e38a0a`
- `experiments\__init__.py`: `f67a437b3910b0400486a45167d0001163081e3b8b3f1d6166df4e3a3adf3581`
- `experiments\audit_b7_source_fingerprint_coverage.py`: `3fae4c57ab13772907a91639402b8e884d1c490ff799e72c0af27d37e7590709`
- `experiments\run_v2_agc_multinode_airflow_replay.py`: `4200af98a45477d45aed1097a2beffff0551329689bccf80046412212b8a59cc`
- `experiments\run_v2_b1_multinode_timestep_convergence.py`: `8f15b6ef19faf16b5ee43e5414dffb2b32d433da6ecb7194749abe91c81abe8f`
- `experiments\run_v2_b7_free_run_agc_pilot.py`: `098e7c2e98c235557707fdbc8ea7b6ab578c32ed33a97a457d9f91f79d00c330`
- `experiments\run_v2_b7_multi_origin_free_run_screen.py`: `3fc7fef1d08ac72e946366e39fcb10611d28d12ec268650b8b72153140708610`
- `experiments\run_v2_b7_temporal_free_run_screen.py`: `09c2f845a8b5bf119978eb515efa8a40a9560b1f4e95b407e3db26390aef8ff4`
- `experiments\run_v2_p1_integrated_timestep_convergence.py`: `80ab761ce396295860aa36673cf7d12d7ee9df05146b225a93357b7d5e1a72a5`
- `greenhouse_digital_twin\__init__.py`: `5d1890aa880381725066c90c15a56b874a15819ec00924890bff5cfb18ce1817`
- `greenhouse_digital_twin\_immutable.py`: `c181229c8b8b8831253a6e6e45ddc870f60e2e37aedae5ca452dad571b796e47`
- `greenhouse_digital_twin\actuators\__init__.py`: `4af1bb0b6b5b776be63f45d46ba7c49239c4f73fd20808ad6b1702361f60c98d`
- `greenhouse_digital_twin\actuators\base.py`: `14abcbd94a3b1ad6ad8f8e1330d6bf50b9d8fb23049653ef09eae73acc74a2b6`
- `greenhouse_digital_twin\actuators\co2.py`: `811a63f69d78c9192a69de1512a937dea74a79cc880f98b6ca0d0a24f341d9d9`
- `greenhouse_digital_twin\actuators\heating.py`: `96077394c25037553b365c8b128c74bfa8df296275ccdd629d0a5b5f7b225871`
- `greenhouse_digital_twin\actuators\irrigation.py`: `f133f67e1ca1d0ba3e40c3c5ccd8b2b4add272406c15a202cf17bb8f7d4f09c2`
- `greenhouse_digital_twin\actuators\led.py`: `40b1a95d887db0b5420c177e9866183c6fa871f6fcab644bbfcdde810d877bd3`
- `greenhouse_digital_twin\actuators\screens.py`: `d6abe11d658652ce2dc632bc404ebeb3304f22a086460f85e817fe091db70bdb`
- `greenhouse_digital_twin\actuators\v2_co2.py`: `acacd8fad5603edb3d9f9f492cac586040b94f8293b76227e125a917ea488b99`
- `greenhouse_digital_twin\actuators\v2_fault_scenarios.py`: `dd41658323f438e7646a6a5c6b0361046127dd3d9304553379993a70ca5158ee`
- `greenhouse_digital_twin\actuators\v2_fogging.py`: `bce51adbd58633e162921a8c2b1dadd0caf3f36ed2ee463420f3643029e724e3`
- `greenhouse_digital_twin\actuators\v2_hydronic_heating.py`: `f96467013d1d40949d4064f69650ba0f23a68b8630506e3831b0c3b53a9d528b`
- `greenhouse_digital_twin\actuators\v2_irrigation.py`: `517c4031e701723ddf60345f27b397761958fb49a7254177b43065dcff5b8b65`
- `greenhouse_digital_twin\actuators\v2_led.py`: `b72faf97401b9b2c13875689f334cfd1868bc626fd6a8222adfc5b951792816c`
- `greenhouse_digital_twin\actuators\v2_roof_windows.py`: `1760bfb83ba55be8f22301a240a32c99d11000a9737f2522d07348e451502c1c`
- `greenhouse_digital_twin\actuators\v2_screens.py`: `21c611bf6965a037d80a89a2e3e9ea333384c223b1bbe55f16c17b97981fb525`
- `greenhouse_digital_twin\actuators\ventilation.py`: `adc1cc2566a91784cbe3942c891a8ff5cb45d34e6840bcf9d7dc67d2930a8d77`
- `greenhouse_digital_twin\audit\__init__.py`: `1eee9728496ac7e1fe20c4bdeabd281d3fc4b893f1a371afd8baf89920130201`
- `greenhouse_digital_twin\audit\agc_p0.py`: `a068cdd1ec278f36bbcdf7a6dd6e24abb01e822b6892c2fe8fa378c50848e121`
- `greenhouse_digital_twin\audit\v2_run_closure.py`: `b1538433f20d11ee7a87ada1b7bc1b3eeadfa95e7c2ede663fabb2d15d193f5e`
- `greenhouse_digital_twin\audit\v2_topology_profile.py`: `99242e44ce34a8d114120af9f256cd770b791f0dfe9d66a1a53a5251aa48a4f5`
- `greenhouse_digital_twin\climate\__init__.py`: `13ef77775ce8fa19bbf5755c3febb144f219de47524d4379a6459548ba09f355`
- `greenhouse_digital_twin\climate\action_effect_models.py`: `17b053091a34867895ac3f801a256b8f47f8bf57b85747db98c8796bf3385d96`
- `greenhouse_digital_twin\climate\air_composition.py`: `0b444095e40d708787879d71291055f71bb9658aa2f913c634b01ef8cdf36dc3`
- `greenhouse_digital_twin\climate\canopy_ppfd.py`: `b87e95733be6da6df1c2a9201bd55a98dcca4e613aebbe7e6b2ff8a74b1bb5f1`
- `greenhouse_digital_twin\climate\canopy_transpiration.py`: `4590b0f0146a058b83b9682f44dea2324cc87c992efd73bdaec6640885ba635c`
- `greenhouse_digital_twin\climate\co2_effect.py`: `ef0be2abdfd0c8d308f59d040a650e55ef3ed97b608cd0aafe245f129c79ac8d`
- `greenhouse_digital_twin\climate\composite_flux.py`: `d2dcaa11737617d5a6b099488a3b0569eb6a1d6399dbb379ad59082b46576e17`
- `greenhouse_digital_twin\climate\conservation_solver.py`: `9aa5c0fc1a29353af07a658ffa8990230230bd329c2a09d7b22981cff76c6ca1`
- `greenhouse_digital_twin\climate\coupling.py`: `4e98d97284caadc3e910d11c697bb20aac2dbfbebb1c9a316711d663aba7d0be`
- `greenhouse_digital_twin\climate\crop_growth.py`: `b49f9446b01205947201b450f748057e53fbe9ee7917aaadadd573cbf28aa32e`
- `greenhouse_digital_twin\climate\fogging_effect.py`: `8c45c6086e7a38841bf6bfd91a91bc005276e336d94e4bff2d65c0af3bec8e46`
- `greenhouse_digital_twin\climate\hydronic_pipe.py`: `7413a32a8f41b1afba8111bc1c3408dc21f6f170c5df1a3bf9d17049a53534a9`
- `greenhouse_digital_twin\climate\inventory_balances.py`: `4cf1690b7f8764189b8216fb6bab34831cd91783439c413e74c68935ee9dd5f9`
- `greenhouse_digital_twin\climate\irrigation_effect.py`: `a2913b92d2a053d9aaee7dc4c78f5340e4afe39602771979139c16930e3a78c1`
- `greenhouse_digital_twin\climate\led_effect.py`: `a2429b96e712c2b242b72015ce44738977d305123f754c7e349de46d1f7f11c0`
- `greenhouse_digital_twin\climate\multinode_thermal.py`: `763d62c10fb850daa8aa2443127616003645b350a3c31341b2af0534725317ff`
- `greenhouse_digital_twin\climate\physics.py`: `5211b127eae60f05fc2b307ccacef9f22c6cd8f51cf0f20a9359fd36533e231d`
- `greenhouse_digital_twin\climate\pipe_heat.py`: `85b0052e81c874ca898dfa48a0a8ccb9db24db3d2322cb9291e36a4c3c273893`
- `greenhouse_digital_twin\climate\psychrometrics.py`: `605c99062863a0593f8f6242362e5260878072a329f8c2b4696e7237d2b211c8`
- `greenhouse_digital_twin\climate\root_zone_drainage.py`: `1773e3c4eeb79c438a3b85e5b5177196300501ade684683e9d1ad696225958ef`
- `greenhouse_digital_twin\climate\shared_ventilation.py`: `c117fcee7112c845895f5bdbadf26f76ab0c1d3202572bada7bf3ed4d5782ddf`
- `greenhouse_digital_twin\climate\shortwave.py`: `ebe22712f4e477c504660d995aa2d4329800bbd22858d34b409b4521ce6b90c2`
- `greenhouse_digital_twin\climate\structure_models.py`: `a3abf0379cca4158bed87af9a9161fee0e659ca8a8a565dbea3bdca5125991a9`
- `greenhouse_digital_twin\climate\typed_update.py`: `18782c0b784dad7cdaa068ee56002f0ba3d120f8aaab64b920e0c772ed36c7c9`
- `greenhouse_digital_twin\climate\vanthoor_crop.py`: `ca3aefdc1b8b109da4cdd69ff8742c30f0015d557fa7cc144d2ac1952b290129`
- `greenhouse_digital_twin\control\__init__.py`: `c2cfd409e5a01303555c1a15a6dddab2462a59b9f5efaf3d466fb126ee0f991f`
- `greenhouse_digital_twin\control\agc_targets.py`: `309667246cde78242dafc065a9533fa798df350d1d5bbb3816aaffe873ea8764`
- `greenhouse_digital_twin\control\climate_computer.py`: `fb5f4a82f4755dd5a3c3da8426597fa9f5c0c7a7b8cd9a7bb92f338f347f7ae2`
- `greenhouse_digital_twin\control\constrained_predictive_controller.py`: `7904c816c26d30d3e16e3c451c7bb3b047eafc692da91eb3a92d78c42f713e44`
- `greenhouse_digital_twin\control\constraints.py`: `1c9051f8c4f2c7c4a4c756d991425a64cf3f19cf654315c25282cf35d4d20848`
- `greenhouse_digital_twin\control\daylight.py`: `6009ebf72caaf9ddd85720aafd30b86b648c3c9c91ab908e56b59817e5fd826e`
- `greenhouse_digital_twin\control\delayed_observation_repropagation.py`: `1220b863202ffac28392caec1817e3c77ff15dc986414c6eba59f3e0a258672d`
- `greenhouse_digital_twin\control\latent_state_observer.py`: `76be3e61cfebb0b846108a044545ed2018b33fa97d758159ca657388d150c885`
- `greenhouse_digital_twin\control\predictive_control_gate.py`: `1b4cd11fa09cff7b903804df4b3173fe1b7dbad931eda72737e144fa09ad35ce`
- `greenhouse_digital_twin\control\rule_based_controller.py`: `1e550a37677a1e58e232cbb7e24fdc295f13689a78bf7c062d33df1a3782fda2`
- `greenhouse_digital_twin\control\slow_bias_observer.py`: `20fa7edc216c04ac93837aec0d9bd012b6f67880f82a958140aa9c2cf1b2e5c3`
- `greenhouse_digital_twin\control\state_initialization.py`: `e6b9295871c96c300cd191925cf8c0f545a804b54b6d231a82e3cf959507e988`
- `greenhouse_digital_twin\control\state_observer.py`: `b2f936c5a643e8160f6ed6e876c0e85aa4551d0774f31d1dc9492c6b806b68ed`
- `greenhouse_digital_twin\control\thermal_storage_observer.py`: `5852cb6844354029f1546077654831a86e0a8c0a342f33c69043e3b1ea9b5196`
- `greenhouse_digital_twin\control\v2_air_ekf.py`: `2f6442a09bfabb4d260c33e03499cfe94a4dda093f3ad8c3675f055773a0c20e`
- `greenhouse_digital_twin\core\__init__.py`: `983088b7e8bd016d1e9d1dff0944721b83eb862ab56c0e93a0e7b48bff824944`
- `greenhouse_digital_twin\core\closed_loop.py`: `b4c5a46108a0a309ab48962f4b16277cd451076567337f1093a288fc0f669d2e`
- `greenhouse_digital_twin\core\inventory_mode.py`: `c012f6731cc3e7b0a854de7465b2f806fd0f53c4aac5334b15829b44d34be757`
- `greenhouse_digital_twin\core\simulator.py`: `a2106e4f8d6da7d6599228d017658214c1bc0b44c57f4cc26f77db96de83b07a`
- `greenhouse_digital_twin\core\snapshot.py`: `745d10da65c25e85cf5e3926201c5b6b88371e4d9d0b88fa54664dbdb4bf5b49`
- `greenhouse_digital_twin\core\unified.py`: `d57e846175a1bb3e9df15c1c68589ec7bd75c8c5fa73af19234f08310bf0d888`
- `greenhouse_digital_twin\core\v1_compatibility.py`: `658ccaefb6c3d326ca962f1eefee9db77544a77e25bb1f3170d3d8cfa2234394`
- `greenhouse_digital_twin\core\v2_closed_loop.py`: `e841e5ae11bb83a1eb9ef59d11310a05cd83ddc6a17075ecf5f4742a3ae89b56`
- `greenhouse_digital_twin\core\v2_config.py`: `34c3e738e3582f21868009a10a76b8ed40d9ffa75f41c8c8bd97d965cd3eef44`
- `greenhouse_digital_twin\core\v2_modes.py`: `9ccb51f29e3fdb423d3f405c8835b883896de9e22406ea12299d36ef0fc7893c`
- `greenhouse_digital_twin\core\v2_runtime.py`: `16a63a4edbdcfd57c4f00f1d7c7a639d2f13917e886a009c0d910d5e2099ac2a`
- `greenhouse_digital_twin\core\v2_snapshot.py`: `fac64e0aae2521958f6aeed3e9b8bfd21a9d5a84ac96030f85713fa95d5edbbe`
- `greenhouse_digital_twin\core\v2_unified.py`: `2082aeca18c8a29fd3614d33cf0133b32877a72e1ac12c7c9863dfcae07a0bab`
- `greenhouse_digital_twin\crop\__init__.py`: `11f0a4c695c98ffd377970b51cc32b748b7082ceabdd5794fc4bbe59d1ed2af8`
- `greenhouse_digital_twin\crop\growth_state.py`: `f07c4819c3ae4d6488f64c8ea47fa140851b3449e64b3520052650773ffcbf02`
- `greenhouse_digital_twin\crop\root_zone_balance.py`: `3fbaf9dda5b1a55a6cbb97d7332970b572ed491d4f52da73412b91871eb34736`
- `greenhouse_digital_twin\data\__init__.py`: `8f430cc6a515dfd3805dffdc5a2a2b985e38866f1eb0ab26377215cfbd33d983`
- `greenhouse_digital_twin\data\agc_adapter.py`: `1052d64d5cde90e6849c773dd68170d24cd7a446763b931625f177c1207d8ae2`
- `greenhouse_digital_twin\data\agc_evidence.py`: `6ff051adea61cc2cd4d5ac72a1eb7b016596fbf1dfad712d9a4b143fec59458b`
- `greenhouse_digital_twin\data\agc_resource_channels.py`: `0e7c09b903fd685bab5e3928d6d7f3d8ec6ac6ff84bacd05601ce794c9d42da3`
- `greenhouse_digital_twin\data\command_adapters.py`: `b7ee5847625c5060b51de69e65e1843eed141cac614c6107ad01a16068595b22`
- `greenhouse_digital_twin\data\contracts.py`: `23f654c3a74a63dce31352fce4d1a28cab250048241751e3aa34abd9a7e898f5`
- `greenhouse_digital_twin\data\drainage.py`: `daf5463dadca95fe40ce4a0fcd9728b49cb245208232e88e0caeb831ef78849b`
- `greenhouse_digital_twin\data\flux_adapters.py`: `dc8ea6b5dd65acd03ef75c57563b41237871860ac755254b866c2244ded7088c`
- `greenhouse_digital_twin\data\geometry_registry.py`: `91247ef2025f62747bbac2f99c3abf2277064bf7bde183255c7e225dbe9d23fc`
- `greenhouse_digital_twin\data\inventories.py`: `52bdc3d1cd09cd0c295cbb0629bd87a759c40caee4426ecd9ff295894adca7d8`
- `greenhouse_digital_twin\data\inventory_projection.py`: `e5fbbbc93eb497b38614d2cf94c75a02aee4c86a1672ed1d912a767ad7e205f4`
- `greenhouse_digital_twin\data\inventory_state.py`: `1c7cdda624842fb7b8cf6a302df2046b1d71b96badbb8081de4811dbf00a2e15`
- `greenhouse_digital_twin\data\management_events.py`: `6138a723185bf22113a49727018d7b5d410449f6d19ccdb97698b313b0bfab01`
- `greenhouse_digital_twin\data\observation_adapters.py`: `17c21ebfe612f5275d36a439ad6d9b522ce984273281d2d9848adebf5caf4dd4`
- `greenhouse_digital_twin\data\physical_state.py`: `cc9052737a481048be42a7cf77f16b7eac57d1cb0bba62456a0bf51570620d86`
- `greenhouse_digital_twin\data\schema.py`: `400db0a8ecc09df8dba081ac59f8a99303e7abf3568d31665dbbf23ab1a45559`
- `greenhouse_digital_twin\data\semantic_registry.py`: `c8601e240a2087c43808a49d4f2a8adece1d45467d18ac80c566906eb98d2482`
- `greenhouse_digital_twin\data\v2_agc_replay.py`: `9d8a94556d0d9542d11b4e9f27711d40766d5432ecf9321c68f656cc32a74b45`
- `greenhouse_digital_twin\sensors\__init__.py`: `0fc4a67affac58fb2f239a28d54579ed7575aeab58a332dd4f2fbc7ea962afb3`
- `greenhouse_digital_twin\sensors\v2_sensor_fault_scenarios.py`: `5d3f6b16b9682a90b3b0c6cc8526ec312fcd61e4d41b177957034568776c2c2c`
- `greenhouse_digital_twin\sensors\v2_sensor_model.py`: `267286a61bcad9cba8f8f0510851f1185e7f0582d374e78bb5dcb9740d87c28e`
- `dataset\agrifusion.csv`: `6e19963780ed0b534cdeadd0d9e30c85967d49d19304abb0225f5d88ee9aa314`
- `dataset\ideas.csv`: `5f828a34a781961226a990393196843e6fec3c9b71f663312a7f0507c66eefda`
- `dataset\mugrow.csv`: `ef49f8065f5220e31e6697f467ca985b6c938c72c4a5ee2d533beb274ee4598d`
- `dataset\reference.csv`: `2aad86c83fececf647b746daaecee1087cf41d8828aa8d3de060c15f08c51cd8`
- `dataset\tomatonuts.csv`: `e0f2d974dca226657a302b04383afcd8b62fb2e44830c793edfd9f7a6415cd60`
- `dataset\trigger.csv`: `0e9ba8bd7b9a39f8b2666571796d8452d7e5eb2a6c5e3d5a7d7e2c0260b9fa7b`
