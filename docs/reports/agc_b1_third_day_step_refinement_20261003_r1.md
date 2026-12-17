# B1 第三日步长细化诊断

生成时间（UTC）：2026-10-02T20:40:19.059667+00:00

## 问题与方法

原 0.5/1.0 s 全日审计中，Mugrow、IDEAS、Trigger 在 13:20 UTC 的 indoor-air 最大差异超过 0.05 °C。此诊断在完全相同的起始索引、天气、实测执行器和候选参数下，对失败三队运行 0.25 s，并与原有 0.5 s 及 1.0 s 检查点比较。该诊断不替代六队原始验收，也不是预测/留出检验。

| 队伍 | max |0.25−0.5| indoor-air (°C) | max |0.5−1.0| (°C) | 比值 | 0.25/0.5 阈值 |
|---|---:|---:|---:|---|
| mugrow | 0.025999606 | 0.056833784 | 0.45747 | PASS |
| ideas | 0.025926285 | 0.056683982 | 0.45738 | PASS |
| trigger | 0.024822677 | 0.054167264 | 0.45826 | PASS |

检查结果：{"all_three_refined_runs_completed": true, "all_three_indoor_air_differences_within_registered_limit": true, "refinement_reduces_indoor_air_step_difference_for_all_three": true}。

若细化差异持续下降，只支持显式积分的一致性趋势；不证明 0.25 s 足够准确，也不弥补缺失物理过程。若仍超过注册阈值，应评估更小步长或另立自适应求解器决策。模型晋级状态不变。
