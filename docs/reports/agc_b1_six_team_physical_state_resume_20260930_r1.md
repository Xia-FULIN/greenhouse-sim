# AGC B1 六队整日 PhysicalState 恢复一致性审计 r1

日期：2026-09-30  
状态：本项固定场景恢复审计通过；B1 总体验收仍开放  
机器结果：[`agc_b1_six_team_full_day_snapshot_resume_20260930_r1.json`](../results/agc_b1_six_team_full_day_snapshot_resume_20260930_r1.json)  
机器结果 SHA-256：`BCA77CF92A9A329A0390A186C55788CE0C7C4E88668336A4B9F87BFCA8B1BBB5`

## 验收设置

运行命令：

```text
python -m experiments.audit_v2_six_team_full_day_snapshot_resume --output docs/results/agc_b1_six_team_full_day_snapshot_resume_20260930_r1.json
```

- 团队：AgriFusion、IDEAS、Mugrow、Reference、TomatoNuts、Trigger；
- 每队日历窗：2024-10-21 22:20 至 2024-10-22 22:20（Asia/Shanghai），288 个五分钟区间；
- 候选内部步长：5 秒；每队分四个 72 区间块，首个六小时块后写 checkpoint 并恢复；
- 输入：时间对齐的历史天气和实测执行器输出；这是 retrospective conditional actual-actuator replay，不是自由运行。

## 结果

六队全部通过：

| 团队 | 区间 | 块数 | 末态 PhysicalState 精确匹配 | 积分过程量在 1e-12 内 | 最大诊断在 1e-12 内 |
|---|---:|---:|---|---|---|
| AgriFusion | 288 | 4 | 是 | 是 | 是 |
| IDEAS | 288 | 4 | 是 | 是 | 是 |
| Mugrow | 288 | 4 | 是 | 是 | 是 |
| Reference | 288 | 4 | 是 | 是 | 是 |
| TomatoNuts | 288 | 4 | 是 | 是 | 是 |
| Trigger | 288 | 4 | 是 | 是 | 是 |

机器结果汇总检查均为 true：六队完成、最终物理状态精确相同、指定累计过程诊断与最大通量诊断匹配、首块 checkpoint 后恢复确实执行。每队 `first_difference=null`。JSON 中记录的四个审计/运行/恢复/汇总脚本 SHA-256 已对当前工作树逐个重算，全部匹配。

## 证据边界与未通过的更广门槛

这是**六队、固定一天、固定 5 秒内部步长和固定候选配置**下的条件回放恢复一致性证据。它支持该路径中从序列化 `PhysicalState` 继续运行能够复现直接运行的末态与选定累计诊断。

它**不是完整 `V2SimulationSnapshot` 六队长时恢复测试**：长时 resumable checkpoint 仅序列化 `PhysicalState` 与块索引/身份，不包含控制器状态、held command/disturbances、执行器 stepper 状态、观测队列、待处理事件、随机状态、传感器响应记忆或资源 ledger 的完整运行时 snapshot。短时完整状态和组合候选恢复已有单元/集成测试，但不能外推成这些状态在六队整日连续运行中也已验证。

此外，本审计不验证：

- 物理方程或隐藏节点状态的真实正确性；
- AGC 参数校准、自由运行预测能力或 untouched temporal/compartment holdout；
- 控制器行为预测、命令响应因果性或执行器动态辨识；
- 六队任意日期/天气/参数条件下的固定步长稳定性；
- V1/V2 轨迹等价或模型晋级。

因此 `model_status=experimental`、`promotion_status=hold` 不变；B1 配置级边闭合、完整运行态长时恢复、多场景固定步长稳定性、单动作/组合覆盖和 V1 差异分解仍需分别验收。
