# B1-D 六团队跨时段组合动作—通量与守恒矩阵

生成时间 UTC：2026-09-29T02:04:48.339394+00:00；3 个共同时间窗 × 6 队 × 6 个组合。
每条轨迹 300 s，内部步长 5 s；无新增命令基线保留同一记录的其余 AGC 实测执行器状态。
所有合成命令均在约束仲裁后注入；本矩阵只验证组合执行器/物理通量软件路径，不等于现场同时动作或控制逻辑辨识。

| 组合 | 运行/18 | 执行器变化 | 预期通量差异 | 所有权完整 | 全局热/干空气/水/CO₂平衡 | 相变配对 |
|---|---:|---:|---:|---:|---:|---:|
| independent_roof_windows | 18/18 | 18/18 | 18/18 | 18/18 | 18/18 | 18/18 |
| two_independent_screens | 18/18 | 18/18 | 18/18 | 18/18 | 18/18 | 18/18 |
| roof_ventilation_plus_hydronic_heating | 18/18 | 18/18 | 18/18 | 18/18 | 18/18 | 18/18 |
| led_plus_blackout_screen | 18/18 | 18/18 | 18/18 | 18/18 | 18/18 | 18/18 |
| ventilation_plus_fogging_pulses | 18/18 | 18/18 | 18/18 | 18/18 | 18/18 | 18/18 |
| ventilation_co2_and_irrigation | 18/18 | 18/18 | 18/18 | 18/18 | 18/18 | 18/18 |

## 独立全局闭合残差

108 条组合轨迹中的最大绝对残差：热能 `4.97×10⁻⁹ J/m²`；干空气 `0 kg/m²`；水 `1.77×10⁻¹⁶ kg/m²`；CO₂ `2.12×10⁻¹⁸ kg/m²`。最大相变水量—潜热错配为 `0 W/m²`。这些是审计器由初末状态及逐子步通量重算的浮点闭合量，不代表物理过程或外边界已完整。

## 组合定义与边界

- `independent_roof_windows`：roof_leeward + roof_windward。
- `two_independent_screens`：energy_screen + blackout_screen。
- `roof_ventilation_plus_hydronic_heating`：roof_leeward + roof_windward + heating。
- `led_plus_blackout_screen`：led + blackout_screen。
- `ventilation_plus_fogging_pulses`：roof_leeward + roof_windward + fogging_scenario。
- `ventilation_co2_and_irrigation`：roof_leeward + roof_windward + co2 + irrigation。
- 时间窗：2024-09-11 的清晨、正午、傍晚；均为六队共同 UTC 对齐的五分钟区间。
- 连续位置命令在每个区间根据观测执行器值选相反端点，减少零激励；加热/CO₂为明确候选请求，灌溉为 30 s 候选脉冲。
- 雾化只在对应组合中启用 analyst pulse scenario，不是 AGC 发布实测执行器。
- 全局平衡由本地审计器独立比较初末库存与每个子步的边界净通量积分；热、干空气、水和 CO₂分别按各自单位报告，容差只用于浮点舍入一致性检查。它仍不证明边界过程完整或方程物理正确。
- 相变审计逐子步复算水质量率×潜热与潜热通量，并检查每个相变 ID 均具有唯一配对；不能把通过的软件配对当作现场凝结/蒸发已验证。
- 对动作组合的通过只说明给定状态、参数和步长下通量可同时进入中央求解器、全局账目与相变合同闭合；不证明组合参数校准或策略安全有效。
- 5 s 子步是覆盖设置，不是数值收敛门槛。`model_status=experimental`，`promotion_status=hold`。

运行错误数：0；组合矩阵通过：True。
