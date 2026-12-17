# B1/B2 单动作端到端通量路径矩阵

时间窗：2024-09-11T05:50:00+00:00 至 2024-09-11T05:55:00+00:00（mugrow）；
固定内步长 1 s；模式为 V2 synthetic post-arbitration action wiring audit。
本审计不是控制器识别、参数校准或预测验证。验收同时要求目标执行器在区间内发生变化、预期通量相对基线非零变化，且逐子步通量所有权完整。

| 单动作 | 目标执行器 | 执行器变化 | 共享通风入流 Δ (kg/m²) | LED PAR (umol/m²) | 管路供热 (J/m²) | CO₂剂量 (kg/m²) | 灌溉到根区 (kg/m²) | 雾化水汽 (kg/m²) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| roof_leeward | roof_leeward_opening_pct | True | 0.416121 | 40500 | 0 | 1.76288e-05 | 0 | 0 |
| roof_windward | roof_windward_opening_pct | True | 0.624016 | 40500 | 0 | 1.76276e-05 | 0 | 0 |
| energy_screen | energy_screen_position_pct | True | -5.02156e-06 | 40500 | 0 | 1.75943e-05 | 0 | 0 |
| blackout_screen | blackout_screen_position_pct | True | 1.22212e-06 | 40500 | 0 | 1.76562e-05 | 0 | 0 |
| led | led_activation_pct | True | -0.00252781 | 27000 | 0 | 1.88621e-05 | 0 | 0 |
| heating | heating_valve_position_pct | True | 4.60482e-05 | 40500 | 96348.8 | 1.76331e-05 | 0 | 0 |
| co2 | co2_applied_request | True | 8.08663e-09 | 40500 | 0 | 9.74441e-05 | 0 | 0 |
| irrigation | irrigation_flow_kg_m2_s | True | 0 | 40500 | 0 | 1.76313e-05 | 0.0012 | 0 |
| fogging_scenario | fogging_pulse_fraction | True | -0.0121896 | 40500 | 0 | 1.75827e-05 | 0 | 0.00942914 |

## 证据边界

每个动作均从相同观测初态独立运行，并与无动作基线比较；结果记录在相邻 JSON 中。执行器变化优先按区间末端实现值判断；灌溉和雾化是脉冲动作，另以非零积分输送量判断区间内是否实际发生，末端回到零不视为失败。幕位单动作主要由实际幕位置及其热/辐射通量记录审查；其他通量以 source/target 和资源账本区分。
有效空气体积、管路供水温度、隐藏状态、设备速率和雾化时序均含显式场景假设。通过只能说明本配置的命令—执行器—通量路径可运行，不能升级模型状态。
