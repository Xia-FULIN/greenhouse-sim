# V2 双屋顶窗执行器候选

状态：`candidate / experimental`；晋级：`hold`。这是 B2 单设备链的首个 V2 实现，不替换 V1 执行器，也不代表 AGC 执行器速率已识别。

## 状态链

```text
CommandAfterConstraints.applied
  → RoofWindowActuatorStepper
  → 两个独立 RealizedActuatorState（物理输出，%）
  → SharedAirflowFluxGenerator
  → AirTransport + 显热 + 水汽 + CO2 的 FluxBundle
  → CentralConservationSolver
```

步进器是纯输入输出函数：前一时刻的实际窗位是其全部动态状态；每窗分别配置最大开度变化率和初始开度。它只消费 `applied` 命令，不把 requested/setpoint 当作实际输出。速率参数与初始状态必须显式提供并带来源；代码没有 AGC 默认速率。缺少单个窗命令时，该窗保持上一步实际状态；命令越界会饱和到 0–100%，单位错误、非有限值、重复状态和无效先验会显式失败。

目前适用于该步进器的快照状态已在 `RealizedActuatorState` 中，因而不存在未序列化的内部记忆。完整运行配置仍须把该步进器参数纳入调用方的配置/来源记录；未来若增加执行器内部隐状态，必须扩展快照契约。

## 方程与证据边界

位置推进为：

```text
target = clip(applied_command, 0, 100)
delta  = clip(target - prior_realized, -rate_max * dt, +rate_max * dt)
realized_next = prior_realized + delta
```

这是透明的速率限制候选，不宣称拟合了温室窗机电惯性、死区、回差或 Priva 联锁。参数量纲为 `% s-1`，来自本地显式配置；AGC 当前缺少充分的逐窗开度命令—实际响应序列时，参数必须标为 unknown/prior。测试中的速率值仅为合成接口夹具，严禁用于生产配置或作为文献先验。

## 本地测试与剩余工作

- 已验证迎风/背风窗具有不同速率时可分别响应；速率限制标志和实际位置可见。
- 已通过 V2Runtime 的事件命令、执行器推进、共享通风 FluxBundle、中央求解器端到端测试。
- 每个子步通风诊断记录两窗实际输出；显热、水汽、CO2通量采用非负值和方向正确的 source/target 节点。
- 未验证真实电机滞后、开闭非对称、死区、卡滞/故障、约束仲裁逻辑或 AGC 逐窗动态；这些仍需 B2/B4 数据和实现支持。

参考项目提供方程/组件边界设计思路，不提供 AGC 窗机速率。该模块没有复制上游代码或采用上游默认参数。
