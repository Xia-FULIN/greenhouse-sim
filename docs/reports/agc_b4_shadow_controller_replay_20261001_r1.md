# B4 候选气候计算机 Shadow Replay 可复现性审计（2026-10-01）

## 结论

本轮使用当前工作树重新运行了 B4 shadow controller replay。新结果与 2026-09-19 既有结果 SHA-256 完全一致，说明该实验在当前源码和输入下可复现；没有新的数值差异，也不能据此声称控制器或温室物理模型已通过验证。

| 项目 | 本轮核查结果 |
|---|---|
| 当前运行结果 | `docs/results/agc_v2_shadow_controller_replay_20261001_r1.json` |
| 历史对照结果 | `docs/results/agc_v2_shadow_controller_replay_20260919.json` |
| 两个结果 SHA-256 | `dca2810786dcc87e57ee6a0e46cf81591af9e73bbb382d4e568e368bed89c562`（相同） |
| 矩阵 | 6 个团队 × 0/5/10/20/30 分钟输入延迟情景 = 30 个案例 |
| 单案例决策数 | 20,016–22,896；矩阵合计 649,440 |
| 时间戳对齐天气缺行 | 合计 390；单案例最多 13 行，未静默填补 |
| 被代理控制器忽略的 VIP 字段记录 | 合计 6,492,840 |
| 状态 | `model_status=experimental`；`promotion_status=hold` |

## 可支持的判断

- 在所定义的 0/5/10/20/30 分钟延迟情景下，shadow replay 可由当前源码重现；这些延迟是情景，不是逐记录测得的 AGC 延迟。
- 代理控制器输出保留了控制意图、回路状态、动作原因与输入可用性诊断；VIP 没有作为策略阈值被该 surrogate 消费。
- 数据缺少时间戳对齐天气的记录被显式计数，没有静默插补。

## 不可支持的判断

真实逐记录 `available_time` 未发布，因此不能从本实验识别传感器或执行器因果延迟。该实验不推进 V2 物理状态、不运行执行器动态、也不识别命令到设备输出的响应；同一时间行的命令—输出差异仅是描述性对照。控制器是透明规则候选 `ClimateComputerSurrogate`，不是 Priva 内部算法复原。以上结果不能证明控制性能、预测性能或对作物生产的收益。

## 复跑信息

- 当前结果 SHA-256：`dca2810786dcc87e57ee6a0e46cf81591af9e73bbb382d4e568e368bed89c562`
- 历史结果 SHA-256：`dca2810786dcc87e57ee6a0e46cf81591af9e73bbb382d4e568e368bed89c562`
- 当前运行脚本 SHA-256：`d901a36ae28766b44f3a3c53e1fa0810350437e79ef92f0a4a4292a40482370e`
- 机器结果：[agc_v2_shadow_controller_replay_20261001_r1.json](../results/agc_v2_shadow_controller_replay_20261001_r1.json)
- 历史审计：[agc_b4_shadow_controller_replay_20260919.md](agc_b4_shadow_controller_replay_20260919.md)

