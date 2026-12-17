# B4：VIP 只读边界修正审计

## 变更

旧版 `RuleBasedController._targets_from_intent` 在没有同名 `setpoint` 时，会把 `vip` 中的 LED、节能幕、遮光幕和灌溉字段回退为控制目标。该路径会让只读反馈进入物理命令链，与 V2 字段语义约束冲突。

现版本删除该回退：控制器只从 `ControlIntent.setpoints` 读取团队/规则目标；若只有 VIP，则继续使用明确配置的本地 `ControlTargets`，VIP 本身不生成动作。`V2ClimateComputerSurrogate` 原有的 VIP 忽略与逐字段审计保持不变。

## 验证

- 新增 VIP-only 回归用例，覆盖 LED、两类幕布及灌溉字段；确认生成动作来自控制器配置而不是 VIP。
- 控制器、V2 代理、模拟器和回放定向测试：48 项通过。
- V2 中央守恒、运行时/快照及闭环定向测试：109 项通过。
- B8 构建器和 V1 回放审计测试：76 项通过；随后连同 B8 gate 测试合计 82 项通过。
- 六队 V1 当前回放 r15 与冻结结果逐字段 bitwise exact；冻结结果文件未被写入。

## 证据边界

这是语义隔离和软件回归证据，不证明 AGC 团队实际 VIP 的完整语义，也不验证 Priva 控制逻辑或命令—执行器响应。由于历史导出没有记录可写权限，本地控制器仍是 `ClimateComputerSurrogate`/规则候选。B4 外部命令回读、独立命令响应留出和 Priva 行为验证仍开放；整体模型保持 `experimental`，晋级状态保持 `hold`。
