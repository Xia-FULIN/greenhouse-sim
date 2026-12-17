# B1 当前源码六队整日完整运行快照恢复审计 r1

日期：2026-10-03  
状态：本固定条件回放的恢复一致性通过；B1 总体验收仍开放；模型 `experimental` / `promotion_status=hold`。

## 范围与结果

六个团队在 2024-10-21 14:20 UTC 至 2024-10-22 14:20 UTC 的同一 24 小时窗口，各回放 288 个连续五分钟区间。内部步长 5 秒，天气与执行器输入为时间对齐的历史实测值。每队先完成连续运行，再从首个 6 小时分块后的序列化完整 `V2SimulationSnapshot` 恢复，直至全日结束。

| 团队 | 状态 | 区间 | 最终 PhysicalState 精确一致 | 完整 runtime snapshot 精确一致 | 过程累计与诊断比较 |
|---|---|---:|---|---|---|
| Agrifusion | PASS | 288 | 是 | 是 | 1e-12 容差内 |
| IDEAS | PASS | 288 | 是 | 是 | 1e-12 容差内 |
| Mugrow | PASS | 288 | 是 | 是 | 1e-12 容差内 |
| Reference | PASS | 288 | 是 | 是 | 1e-12 容差内 |
| Tomatonuts | PASS | 288 | 是 | 是 | 1e-12 容差内 |
| Trigger | PASS | 288 | 是 | 是 | 1e-12 容差内 |

六项全局检查均通过：六队完成、最终物理状态精确一致、完整运行快照精确一致、积分过程总量在 `1e-12` 内一致、最大通量诊断在 `1e-12` 内一致、各队均实际完成“首个 6 小时 checkpoint → 恢复”流程。全队最大热/水/CO₂通量平衡残差为 `6.13e-10`；短波分配残差最大为 `1.71e-13 W m⁻²`。这些残差反映数值账本，不证明方程或 AGC 参数真实。

## 快照字段激活范围

审计比较并序列化 `PhysicalState`、实际执行器、保持命令、天气扰动、控制器状态、观测队列、事件队列、随机状态、资源累计和传感器响应记忆。该模式是实测执行器条件回放：物理状态、实测执行器、历史天气和资源累计处于活动状态；控制器与传感器模型未启用，命令、观测、事件及随机字段在本场景为元数据、空队列或不适用。因此，本结果不能替代控制器开启和传感器/延迟状态激活时的恢复测试。

## 来源指纹与可复跑入口

- 新机器结果：[`agc_b1_six_team_full_day_runtime_snapshot_resume_20261003_r1.json`](../results/agc_b1_six_team_full_day_runtime_snapshot_resume_20261003_r1.json)，SHA-256：`244486eb7839631b86be654b4377c9833c799b9f3e6bd615879c22efab60e271`。
- 审计入口：`experiments/audit_v2_six_team_full_day_snapshot_resume.py`。
- JSON 中四个外层源码哈希在核验时与当前工作树一致；分块续跑 checkpoint 还将整个 `greenhouse_digital_twin/**/*.py` 与 V2 回放入口纳入运行指纹。
- 旧 r4 保留为历史产物，没有覆盖。

复跑命令：

```text
python experiments/audit_v2_six_team_full_day_snapshot_resume.py --output docs/results/agc_b1_six_team_full_day_runtime_snapshot_resume_20261003_r1.json --resume
```

## 证据边界

该结果支持：此固定 retrospective、conditional、measured-actual-actuator replay 配置下，六队 24 小时连续分支与 checkpoint-resumed 分支确定性一致。

该结果不支持：物理机理充分性、AGC 参数校准、Priva 控制逻辑复原、实际控制器/传感器模型的全状态激活恢复、未触碰时间或隔间留出、自由运行预测技能或模型晋级。B1 总体验收仍开放。

全局状态继续为 `model_status=experimental`、`promotion_status=hold`。
