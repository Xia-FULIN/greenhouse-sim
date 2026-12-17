# AGC B4 控制模式与状态合同核验 r1

日期：2026-10-02  
核验对象：当前工作树 `V2ClimateComputerSurrogate`、`V2ClosedLoopRuntime` 及其针对性测试。  
状态：`candidate/experimental`；`promotion_status=hold`。

## 工程实现事实

- `ClimateComputerMode` 明确列出 `auto`、`manual`、`limited`、`fault`。`SurrogateDecision` 记录本次/上次模式、切换理由、命令、逐字段理由、环路状态、采用与拒绝的观测/设定、约束理由和限值来源。
- `auto` 根据可用观测与接受的 `ControlIntent` 运行透明规则候选。控制器拒绝未知可用时间、晚于 read time 的测量及未来设定；VIP 不回填为可写设定值。
- `manual` 与显式故障策略 `fault + hold_last_command` 均只保持上一次代理命令，并记录未消费的新反馈/设定；这不是 AGC 团队手动写设备权限的声明。
- `limited` 要求限值覆盖恰好全部输出命令，并校验单位、来源和证据等级；裁剪结果逐字段写入决策记录。
- 控制器快照保存规则控制器状态、模式和最后命令；闭环快照还核对控制器/联锁配置与运行模式指纹。独立窗命令、时间可用性、自由运行禁止实测输出覆盖等合同也有专门回归。

## 当前验证

本次执行：

```text
uv run pytest -q tests/test_v2_climate_computer_surrogate.py tests/test_v2_closed_loop_runtime.py
48 passed
```

这些测试覆盖目标元数据、未知/未来可用时间拒绝、VIP 分离、迎风/背风命令、manual/limited/fault 策略、灌溉事件快照恢复、闭环快照、四类运行模式边界及自由运行观测/执行器限制。测试证明的是本地软件合同，不证明规则等价于 Priva，也不是历史命令响应辨识或气候预测验证。

## 未关闭的 B4 科学/数据门

1. 缺少可独立核验的完整 AGC 设定写入—计算机回读—约束后命令—执行器反馈因果链，不能以相关性声称恢复了内部逻辑。
2. 尚无独立时间/隔间命令响应留出，可以辨别不同候选规则、比例带/迟滞/优先级或设备动态。
3. `manual`、`fault` 与 `limited` 是明确的研究情景策略，不代表官方气候计算机的实际模式语义；控制参数仍不是 AGC 校准值。

因此应把 B4 状态表述为“模式与可用性合同已实现并有工程回归；AGC 行为验证未通过”，而非“气候计算机已重建”。本报告不更改运行代码、参数、模型默认值或 `experimental/hold` 晋级状态。
