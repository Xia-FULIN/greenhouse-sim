# AGC B4 候选命令—执行器—物理运行链审计（2026-09-19）

## 结论

基于六团队、连续 1 小时、每队 12 个五分钟区间的 V2 自由运行结果，候选运行链已通过结构审计：

```text
ClimateComputerSurrogate
  → CommandAfterConstraints
  → candidate actuator dynamics
  → RealizedActuatorState
  → FluxBundle / conservation runtime
```

这关闭的是“当前候选软件链能否完整运行并保留状态所有权”的工程问题，不是 AGC 实际命令链验证。`RealizedActuatorState` 由候选动态生成，不是逐记录 AGC 实测设备回读。

## 审计覆盖

- 团队：`tomatonuts`、`mugrow`、`agrifusion`、`reference`、`ideas`、`trigger`。
- 每队：12 个连续五分钟区间，共 72 个区间。
- 检查内容：命令起始时间、请求/约束后命令、命令字段和单位、执行器状态唯一性、状态时间戳、`physical_output` 类型、命令—状态所有权、候选证据标签、通量/守恒运行记录。
- 双窗命令保留为迎风和背风两个独立字段；不因执行器审计而聚合丢失。

## 关键边界

1. 加热、通风/双窗、幕布、LED、CO₂和灌溉命令均能进入候选执行器链；雾化状态作为明确的情景状态保留。
2. 执行器状态在区间结束时产生，具有唯一设备名、物理输出类型、来源、证据等级、限速/饱和诊断。
3. 物理运行继续通过 `FluxBundle` 和中央守恒求解器；该审计没有发现将执行器直接写入温室状态的旁路。
4. 现有约束/窗分配阶段可以生成派生命令字段，因此不能简单要求 applied command 是 requested command 的字段子集；审计改为检查字段声明、单位和执行器所有权。

## 未关闭事项

- 当前执行器动态参数是分析者候选情景，不是 AGC 设备辨识结果。
- 尚无“团队真实写入命令—真实执行器响应”的逐记录原始链，因此无法验证真实延迟、饱和、联锁和动作因果响应。
- 尚无独立命令响应留出集；当前自由运行窗口是集成 smoke，不是预测性能验收。
- 不能据此声称复原 Priva 内部算法。

机器结果：[agc_b4_candidate_command_actuator_chain_audit_20260919.json](../results/agc_b4_candidate_command_actuator_chain_audit_20260919.json)。

模型状态继续为 `experimental`，`promotion_status=hold`。
