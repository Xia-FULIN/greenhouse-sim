# B1 Oct-15 r4 已完成团队双步长轨迹比较 r1

捕获时间：`2026-10-06T13:01:04.961874+00:00`。复用已保存检查点；未重新计算轨迹。状态：`passed_selected_team_multinode_component_trajectory_convergence_open`。

| 团队 | 最大节点温差差异 (°C) | 室内湿度比差异 (kg/kg) | 幕上湿度比差异 (kg/kg) | CO₂差异 (ppm) | 预注册数值检查 |
|---|---:|---:|---:|---:|---|
| agrifusion | 0.0123531 | 1.11608e-05 | 1.00105e-05 | 0.0245207 | 通过 |
| mugrow | 0.0112442 | 1.02316e-05 | 7.42309e-06 | 0.039625 | 通过 |
| tomatonuts | 0.0180792 | 7.35744e-06 | 6.48331e-06 | 0.226273 | 通过 |

三团队的双步长轨迹通过注册的组件级数值阈值；这只说明该日、该参数先验及实测执行器回放下的步长一致性。
Reference 两步长边界失败，IDEAS/Trigger 未完成，因此不代表六团队矩阵收敛。它也不证明物理闭合、隐藏状态真实、参数已校准或自由运行预测有效。
全局状态保持 `experimental` / `hold`。

机器结果：[agc_b1_oct15_r4_completed_team_pairs_20261006_r1.json](../results/agc_b1_oct15_r4_completed_team_pairs_20261006_r1.json)
