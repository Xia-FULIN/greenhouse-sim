# B3 管道凝结候选边界审计（2026-09-20）

当前版本已经实现可选的管道凝结候选：室内空气水分可通过显式水通量进入凝结边界，同时以相同相变标识产生管道潜热通量，并由中央守恒求解器更新。该候选默认关闭，系数为 `None` 时不推断凝结量。

管道节点是等效热节点，不是 AGC 已发布的管壁温度；凝结系数是本地候选方程，不是 GreenLight 或 Greenhouses Library 提供的 AGC 参数。当前没有管壁温度、凝结量或湿润证据，因此不能校准或晋级。

机器结果：[agc_b3_pipe_condensation_boundary_audit_20260920.json](../results/agc_b3_pipe_condensation_boundary_audit_20260920.json)

模型保持 `experimental / hold`。
