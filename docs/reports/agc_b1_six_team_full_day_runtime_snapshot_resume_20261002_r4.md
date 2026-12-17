# B1 当前源码六队整日快照恢复审计 r4

日期：2026-10-02  
状态：软件恢复合同本情景通过；B1 总体验收仍开放；模型仍为 `experimental / hold`。

## 场景与结果

当前源码下六个 AGC 团队 `agrifusion`、`ideas`、`mugrow`、`reference`、`tomatonuts`、`trigger` 均完成 288 个五分钟区间。窗口为 2024-10-21 14:20 UTC 至 2024-10-22 14:20 UTC；内部积分步长 5 s；天气和执行器均回放历史实测值。每队在首个 6 小时分块后序列化完整 `V2SimulationSnapshot`，恢复并继续至整日结束。

机器结果中的六项总断言全部为 `true`：六队完成；最终 `PhysicalState` 完全相同；完整 runtime snapshot 完全相同；积分过程总量在 `1e-12` 容差内一致；最大通量诊断在 `1e-12` 容差内一致；每队均实际经历 partial checkpoint → resume。六队逐项均为 `passed`。

快照字段覆盖检查包含物理状态、已实现执行器、保持命令、扰动、控制器状态、观测队列、事件队列、随机状态、资源账本和传感器响应记忆。该实际执行器回放场景未启用候选控制器和传感器模型；这些字段的序列化覆盖不表示本场景都参与动力学。

## 证据边界

这证明的是：该固定 retrospective conditional actual-actuator replay 配置下，六队一日运行的直接分支与 checkpoint-resumed 分支确定性一致。它不证明物理方程正确、AGC 参数已校准、Priva 控制逻辑已恢复、未触碰时间/隔间留出预测有效，或自由运行预测能力通过；也不单独关闭 B1。

机器可读结果：[agc_b1_six_team_full_day_runtime_snapshot_resume_20261002_r4.json](../results/agc_b1_six_team_full_day_runtime_snapshot_resume_20261002_r4.json)。
