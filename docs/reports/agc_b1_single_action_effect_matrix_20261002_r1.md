# B1/B2 单动作端到端通量路径矩阵

时间窗：2024-09-11T05:50:00+00:00 至 2024-09-11T05:55:00+00:00（mugrow）；
固定内步长 1 s；模式为 V2 synthetic post-arbitration action wiring audit。
本审计不是控制器识别、参数校准或预测验证。

| 单动作 | 目标执行器 | 执行器变化 | 共享通风入流 Δ (kg/m²) | LED PAR (umol/m²) | 管路供热 (J/m²) | CO₂剂量 (kg/m²) | 灌溉到根区 (kg/m²) | 雾化水汽 (kg/m²) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| roof_leeward | roof_leeward_opening_pct | True | 0.497523 | 40500 | 0 | 1.76601e-05 | 0 | 0 |
| roof_windward | roof_windward_opening_pct | True | 0.746074 | 40500 | 0 | 1.76594e-05 | 0 | 0 |
| energy_screen | energy_screen_position_pct | True | 0.000626068 | 40500 | 0 | 1.76242e-05 | 0 | 0 |
| blackout_screen | blackout_screen_position_pct | True | 7.97141e-06 | 40500 | 0 | 1.76863e-05 | 0 | 0 |
| led | led_activation_pct | True | -0.00221083 | 27000 | 0 | 1.88796e-05 | 0 | 0 |
| heating | heating_valve_position_pct | True | 2.8496e-05 | 40500 | 96347.8 | 1.76635e-05 | 0 | 0 |
| co2 | co2_applied_request | True | 3.12823e-09 | 40500 | 0 | 9.74723e-05 | 0 | 0 |
| irrigation | irrigation_flow_kg_m2_s | True | 0 | 40500 | 0 | 1.76617e-05 | 0.0012 | 0 |
| fogging_scenario | fogging_pulse_fraction | True | -0.0103299 | 40500 | 0 | 1.76136e-05 | 0 | 0.009039 |

## 证据边界

每个动作均从相同观测初态独立运行，并与无动作基线比较；结果记录在相邻 JSON 中。执行器变化优先按区间末端实现值判断；灌溉和雾化是脉冲动作，另以非零积分输送量判断区间内是否实际发生，末端回到零不视为失败。幕位单动作主要由实际幕位置及其热/辐射通量记录审查；其他通量以 source/target 和资源账本区分。
有效空气体积、管路供水温度、隐藏状态、设备速率和雾化时序均含显式场景假设。通过只能说明本配置的命令—执行器—通量路径可运行，不能升级模型状态。

## 本次文件来源说明

本次机器结果于 2026-10-01 18:13 UTC 生成。此前误将 `--help` 传给无 CLI 的旧脚本，导致旧固定名 `agc_b1_single_action_effect_matrix_v1` 结果被当前重跑写入；本日期版是本次重跑的冻结副本，不应被当作旧版原始字节。当前工作区快照与 B8 哈希清单未包含旧 JSON 的原始摘要，故无法从这些证据恢复旧 JSON。为避免再次覆盖，审计脚本现已改为提供 CLI 帮助并在发现已有输出时 fail closed。此次历史保全偏差记为 B0 基线完整性风险，不据此声称原始历史文件保持未变。
