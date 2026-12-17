# V2 双屋顶窗命令分配器候选

状态：`candidate / experimental / hold`  
默认：关闭；仅由 `V2ClosedLoopRuntime(roof_window_allocator=...)` 显式启用。

## 证据与问题

AGC 语义矩阵和发布数据分别提供背风、迎风屋顶窗的实际位置通道 `compartment/window_position_lee_side` 与 `compartment/window_position_wind_side`，两者被登记为只读 `physical_output`。控制通道包括通风温度设定值及 `compartment/minimum_window_position_lee_side_setpoint`；后者是单独的下限设定值，不能当作两扇窗逐窗位置命令。当前发布数据未提供逐条独立的屋顶窗写入命令。证据位置：`docs/results/agc_p0_confirmation_matrix.json` 的语义注册字段及六团队通道覆盖；`greenhouse_digital_twin/data/schema_map.json` 的两个窗位测量映射；`docs/reports/agc_greenhouse_b0_spec_baseline_20260917.md` 的权限审计。

本地 V2 控制代理/兼容规则产生聚合 `ventilation_opening_pct`，而 V2 双窗执行器和共享通风模型需要两个独立实际位置。这是控制输出与设备状态接口之间的结构断点。GreenLight 固定版本以单屋顶通风开度作为相邻计算参考；Greenhouses Modelica Library 的组件/端口设计支持分开的设备与物理流，但二者均不能证明 AGC 将聚合命令等分到两扇窗，也不能提供此处的 AGC 分配参数。

## 候选映射

`RoofWindowCommandAllocator` 只在显式启用时、且控制器没有产生逐窗命令时，把约束后的聚合候选开度 `u ∈ [%]` 映射为：

```text
roof_leeward_opening_pct = clip(u, 0, 100)
roof_windward_opening_pct = clip(u, 0, 100)
```

原始请求仍保存在 `CommandAfterConstraints.requested`；两个物理目标写入 `applied`，并记录 equal-position 假设和任何饱和。执行器速率限制、实际位置和通风物理流仍由各自 V2 模块计算。直接双窗命令可原样通过；只给一扇窗或同时提交聚合与逐窗命令会拒绝，避免歧义。未知或无效单位、非有限命令会拒绝。组件配置指纹包含分配器策略、来源和证据等级。若控制器已给出完整逐窗命令对，分配器保持原命令，不覆盖。

等位置是便于闭合旧聚合接口的最低自由度情景，不是 AGC 默认、不是 GreenLight 方程，也不是 Priva 控制策略复原。新增 V2 专用 AGC 意图适配器把 `minimum_window_position_lee_side_setpoint` 映射为 `minimum_leeward_window_position_pct`，并把同名 VIP 单独保存在只读 `ControlIntent.vip` 中；VIP 不作为 setpoint 回退。代理在通风观测回路可用时采用 `lee=max(aggregate demand, lee minimum)`、`wind=aggregate demand`。因此官方 lee-side 下限只作用于背风窗；迎风窗目标仍是透明规则代理候选，不是现场命令或 Priva 控制算法。缺失逐条可用时间时，控制器拒绝使用该 setpoint。

## 局部验收

- 关闭分配器时闭环行为不变；默认 V1/V2配置不启用它。
- 使能时约束前聚合命令在请求账本保留，在 applied 字段生成两路开度目标；两个窗的速率状态仍可不同。
- 边界输入被裁剪并记录；缺单位、非有限值、混合聚合/逐窗命令、部分逐窗命令均拒绝。
- 检查点运行指纹因启用状态或来源配置变化而变化。
- 端到端合成测试从湿度观测和候选规则产生聚合通风命令，经过等开度假设与双窗独立速率动态，再以两个实际开度驱动同一共享通风质量流及热、水汽、CO₂通量。

本模块不验证 AGC 真实开度分配。晋级前需获取并审计真实逐窗命令/写入日志或明确的上游分配规则，对连续时间和隔间留出段比较两窗实际位置，并检查双窗不对称、动作限位、时延和联锁。现有历史实际开度回放不能单独辨识命令分配或因果执行器响应。
