# AGC B2/B7：未来时间戳执行器状态防泄漏审计 r1

日期：2026-09-30  
状态：运行时契约修正并通过定向回归；不代表 B2/B7 全部验收  
模型状态：`experimental`；`promotion_status=hold`

## 发现与修正

此前 `V2Runtime.step_interval` 会验证输入 `RealizedActuatorState.timestamp` 带有时区，但不验证它是否晚于当前 `PhysicalState.timestamp`。这使通用运行时理论上可接受未来实测窗位、管温或其他设备输出作为区间起点状态；单独的实际执行器回放包装器有更严格检查，但不能替代核心运行时边界。

现已增加 fail-closed 检查：区间初始的实际执行器状态时间戳必须 `<= PhysicalState.timestamp`。未来时间戳会在 actuator stepper 和 flux generator 执行前拒绝。与当前状态同一时刻的读数允许进入下一积分区间；已知过去的 held state 仍允许传入。

回归测试使用计数 stepper/generator 证明未来时间戳输入被拒绝，且两者均未执行。实现位于 `greenhouse_digital_twin/core/v2_runtime.py`，测试位于 `tests/test_v2_runtime_and_snapshot.py`。

## 验证

使用项目环境临时提供 `pytest` 和 `tzdata`，未更改项目运行依赖：

- 运行时、快照、闭环、AGC 多节点实际执行器回放及屋顶窗/加热执行器测试：`63 passed`。
- B7 自由运行试点、时间边界及天气持续情景测试：`15 passed`。

这覆盖既有实际执行器 replay、checkpoint/resume 和候选自由运行调用路径；没有发现合法状态时间戳晚于当前物理状态的既有路径。

## 边界

- 本检查只约束 `RealizedActuatorState.timestamp` 的物理时间先后，不证明该数据在当时已经可供控制器读取；字段级 `available_time`、通信延迟与控制器读取时间仍需单独建模。
- 旧时间戳状态仍可被允许；若其间发生数据缺口，需要调用方按 stale-data 规则审查，当前 guard 不代表“旧即有效”。
- 该改动只防止一类未来执行器状态泄漏，不证明自由运行预测准确，也不构成模型晋级依据。
