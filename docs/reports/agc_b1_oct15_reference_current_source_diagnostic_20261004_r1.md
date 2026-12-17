# B1 10 月 15 日 Reference 隔间：当前源码 RH 边界复核

生成时间（UTC）：2026-10-04T15:00:55.560185+00:00

## 范围

只复核 Reference 隔间，从 2024-10-15T00:00:00+00:00 起的预登记 24 小时窗口，按 0.25 s 和 0.5 s 固定内步长、历史天气与实际执行器记录运行。完整运行因状态边界失败可能提前终止；这不是六队通过/失败汇总，也不是独立留出或预测验证。

本复核绑定当前源码、Reference 数据、天气数据、容差注册表和两个步长检查点的 SHA-256。历史六队审计 `agc_b1_oct15_six_team_fine_step_convergence_20261004_r1` 保持不变。

## 当前源码运行

| 步长 (s) | 状态 | 已处理五分钟区间 | 失败时间 UTC | 边界 / 节点 | RH | 上限 |
|---:|---|---:|---|---|---:|---:|
| 0.25 | StateBoundaryError | 10 | 2024-10-15T00:50:00+00:00 | relative_humidity / top_air | 1.050004013 | 1.050 |
| 0.5 | StateBoundaryError | 10 | 2024-10-15T00:50:00+00:00 | relative_humidity / top_air | 1.050014187 | 1.050 |

两步长均完成登记比较：False；当前审计状态：`completed_with_check_failures_selected_team_multinode_component_trajectory_convergence_open`。

## 解释边界

若当前源码仍触发该边界，只能说明 105% RH 安全边界拒绝在此条件下可重现；不能仅据此断定唯一原因是玻璃凝结系数、幕间水汽交换或积分步长。应沿失败时刻检查各水汽源/汇、冷表面相变通量、潜热配对与库存更新。禁止静默裁剪水汽或放宽 RH 上限。若 0.25 s 与 0.5 s 都在相同状态边界停止，则该运行不构成步长收敛通过。

本实验只为定位当前源码下的首个边界事件；失败保留，模型保持 `experimental`、晋级保持 `hold`。

复现命令：`python experiments/run_b1_oct15_reference_current_source_diagnostic.py`。

机器结果：[agc_b1_oct15_reference_current_source_diagnostic_20261004_r1.json](../results/agc_b1_oct15_reference_current_source_diagnostic_20261004_r1.json)。
