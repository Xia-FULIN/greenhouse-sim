# B8 当前源码捕获只读预演

本报告只运行内存预演，不创建候选捕获，不修改 `agc_b8_authoritative_gate_inputs_current.json`。

当前捕获时效：`stale_or_incomplete_capture`；注册 2973 项，哈希匹配 2969 项，差异记录 4 项。
差异路径规范化去重后为 4 个；正反斜杠形式的重复记录不会被误报为不同文件。
候选版本 `20261021_r1`：注册器尝试 88 项，接纳 52 项，拒收 36 项；候选源哈希不匹配 0 项。
候选门禁：`ready=false`；模型 `experimental`；晋级 `hold`。

## 注册拒收原因

| 原因 | 数量 |
|---|---:|
| RuntimeError: B1 Oct-15 full-day condensation candidate is stale, incomplete, or crosses its evidence boundary | 1 |
| RuntimeError: B1 Reference water ledger source is stale: experiments/run_v2_agc_multinode_airflow_replay.py | 1 |
| RuntimeError: B1 V1 replay audit is stale or differs beyond its declared frozen-baseline policy | 1 |
| RuntimeError: B1 absolute-zero audit source is missing or has drifted: greenhouse_digital_twin/audit/v2_run_closure.py | 1 |
| RuntimeError: B1 cold/humid replay source hash is stale: experiments/run_v2_agc_multinode_airflow_replay.py | 1 |
| RuntimeError: B1 current-source Greenhouses condensation refresh is stale, incomplete, or overclaimed | 1 |
| RuntimeError: B1 daytime negative-control source hash is stale: experiments/run_v2_agc_multinode_airflow_replay.py | 1 |
| RuntimeError: B1 distinct-regime source hash is stale: experiments/run_v2_agc_multinode_airflow_replay.py | 1 |
| RuntimeError: B1 exact RH failure-substep evidence is stale, incomplete, or overstates its boundary | 1 |
| RuntimeError: B1 final matrix has missing or stale source/data hashes | 1 |
| RuntimeError: B1 glass-condensation flux-activity source hash is stale: experiments/run_v2_agc_multinode_airflow_replay.py | 1 |
| RuntimeError: B1 roof-window peak source evidence is missing or stale: ['experiments/run_v2_agc_multinode_airflow_replay.py', 'greenhouse_digital_twin/climate/multinode_thermal.py', 'greenhouse_digital_twin/core/v2_runtime.py'] | 1 |
| RuntimeError: B1 screen-flow sensitivity evidence is stale, incomplete, or overstates its boundary | 1 |
| RuntimeError: B1 screen-transition source evidence is missing or stale: ['experiments/run_v2_agc_multinode_airflow_replay.py', 'greenhouse_digital_twin/climate/multinode_thermal.py', 'greenhouse_digital_twin/core/v2_runtime.py'] | 1 |
| RuntimeError: B1 screened glass-condensation source hash is stale: greenhouse_digital_twin/data/agc_adapter.py | 1 |
| RuntimeError: B1 second-window condensation evidence is stale, incomplete, or overstates its scope | 1 |
| RuntimeError: B1 second-window screen-flow sensitivity is stale, incomplete, or overstates its boundary | 1 |
| RuntimeError: B1 top-air/glass candidate source fingerprint is stale: experiments\run_v2_agc_multinode_airflow_replay.py | 1 |
| RuntimeError: B1 ventilation-event audit has missing/stale sources: ['replay_experiment'] | 1 |
| RuntimeError: B5 timestamp diagnostic input changed: greenhouse_digital_twin/audit/v2_run_closure.py | 1 |
| RuntimeError: B7 Mugrow current-source pilot is stale, inconsistent, or overstates validation: report_hash_references_and_scope_limits | 1 |
| RuntimeError: Oct-15 RH step-sensitivity attribution is incomplete, stale, or crosses its evidence boundary | 1 |
| RuntimeError: Oct-15 glass-condensation sensitivity evidence is stale, inconsistent, or crosses its calibration boundary | 1 |
| RuntimeError: Oct-15 local RH attribution is incomplete or exceeds its evidence boundary | 1 |
| RuntimeError: Reference boundary input is missing or stale: experiments/run_v2_agc_multinode_airflow_replay.py | 1 |
| RuntimeError: current-source Reference path-ablation evidence is missing, stale, or overstates its boundary | 1 |
| RuntimeError: observation-anchored initialization audit source is stale: experiments/run_v2_agc_multinode_airflow_replay.py | 1 |
| RuntimeError: r4 checkpoint input is missing or stale: experiments/run_v2_agc_multinode_airflow_replay.py | 1 |
| RuntimeError: r4 live input hash is stale: experiments/run_v2_agc_multinode_airflow_replay.py | 5 |
| RuntimeError: r4 paired checkpoint input is missing or stale: experiments/run_v2_agc_multinode_airflow_replay.py | 1 |
| RuntimeError: r5 frozen-source result has source/data signature drift: ['experiments/run_b1_oct15_source_frozen_refresh.py', 'experiments/run_v2_agc_multinode_airflow_replay.py', 'experiments/run_v2_b1_multinode_timestep_convergence.py', 'experiments/run_v2_p1_integrated_timestep_convergence.py', 'greenhouse_digital_twin/audit/v2_run_closure.py', 'greenhouse_digital_twin/climate/canopy_ppfd.py', 'greenhouse_digital_twin/climate/multinode_thermal.py', 'greenhouse_digital_twin/core/simulator.py', 'greenhouse_di | 1 |
| RuntimeError: saved Oct-15 six-team result is incomplete, stale, or crosses its evidence boundary | 1 |

当前 V1 回放证据：`docs/results/agc_b1_v1_default_replay_current_audit_20261020_r3.json`。它只支持 V1 冻结回放兼容，不支持候选模型预测有效性。

历史捕获的源码签名变化不会因本预演而被重新解释为有效；注册拒收仍是待核查事项。候选保持 `experimental / hold`。

机器结果：[agc_b8_current_source_capture_preview_20261021_r1.json](../results/agc_b8_current_source_capture_preview_20261021_r1.json)。
