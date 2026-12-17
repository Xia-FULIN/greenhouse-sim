# AGC V2：控制意图 setpoint/VIP 适配与六队覆盖审计

日期：2026-09-17  
状态：V2 语义适配候选；`experimental / hold`  
V1：原 `targets_from_agc_observation` 行为未改

## 目的与边界

为 V2 闭环建立一条可复用的 AGC 原始行→`ControlIntent` 入口，避免把只读 VIP 用作 setpoint 回退。V1 既有适配仍维持历史行为；V2 入口单独映射官方可写通道到 `ControlIntent.setpoints`、只读回读到 `ControlIntent.vip`。

AGC 发布表有行时间戳，但本地证据未提供每个设定字段的真实接收/生效可用时间。适配器要求调用者显式传入可用时间情景；传 `None` 时保留未知。适配审计不会把记录时间当成零延迟，也不会自行选择 5 或 10 分钟。

## 实现

- `v2_control_intent_from_agc_observation` 映射官方 setpoint 和 VIP 到各自字典，并在 `strategy` 记录原始列名来源及无效值列。
- VIP 即使与 setpoint 属于同一控制量，也仍保持在独立 `vip` 映射中，不能覆盖缺失 setpoint。
- 对百分比设定做物理范围限制；管温下限、CO₂目标、湿度亏缺目标和灌溉间隔做非负限制；非有限/不可转换数值不进入控制目标并留下来源诊断。
- 气候计算机继续执行 available-time 门控。未知或未来可用时间下，setpoint 不参与当前动作决定。
- `ControlIntent` 已补充 `setpoint_available_times`：各字段时间独立门控；显式 `None` 保持未知；未列出的字段兼容回退至原有整组 `available_time`。决策输出逐字段报告实际采用的可用时间。此契约支持延迟情景表达，但不提供真实逐字段时延证据。
- 现有 V1 适配及默认路径未变。该入口不等于重建 Priva 逻辑；灌溉间隔仍需明确脉冲时长/调度候选才能转成设备动作。

## 六团队数据审计

可复跑命令：

```powershell
C:\Users\xfl\anaconda\python.exe experiments\run_v2_agc_control_intent_adapter_audit.py
```

机器结果：[六队逐通道计数](../results/agc_v2_control_intent_adapter_audit_20260917.json)。只读扫描 6 个团队 CSV，共 129,966 行；观察到 10 种 setpoint 源列和 10 种 VIP 源列，映射列未发现非有限值。每队恰有 13 行没有映射 setpoint/VIP；全体 12,683 行包含 VIP 但没有映射 writable setpoint，这是不能用 VIP 回退的直接数据例证。MuGrow 只出现 8/10 种已登记 setpoint 源列，IDEAS 出现 9/10；字段可用性必须按队/时段处理，不能假设所有团队字段完整。

因为数据审计把所有字段的可用时间留空，117,205 个含可写设定的行在该审计策略下仍被明确视为“暂不可送入控制器”。这不是说所有设定实际上都不可用，而是说明原始发布数据不足以确定其逐行可用时刻。新契约允许在显式情景中为不同字段指定不同时间；应使用零、5、10、20、30 分钟等情景分别运行闭环，不得把情景结果称作真实网络延迟验证。

## 闭环接线与验收

共用该通用适配器的双窗集成测试已贯通：AGC 行→`ControlIntent`→观测门控气候代理→约束/逐窗命令→独立窗步进器→共享通风热、水汽、CO₂通量→中央求解器。测试仅用合成可用时间和设备动态参数；它验证代码契约，不验证 AGC 命令响应或温室预测。

逐字段可用时间扩展新增混合已知/未知门控及 JSON 序列化测试。定向测试 48 项通过；完整回归 392 项通过；`compileall`、固定参考知识库校验（`VERIFY OK`）及结果 JSON 解析均通过。

所有映射继续标记为候选。整体模型仍为 `experimental`、`promotion_status=hold`。
