# AGC 玻璃温室 B0–B8 执行状态增补 r48

日期：2026-10-02。承接 r47；目标文件已重读。本轮继续推进 B1 第二日六队、双步长整日收敛证据，并核实 B1/B6 软件合同测试。

## B1 当前长跑

- r2 结果与 checkpoint 使用独立版本路径；进程仍活动，未中断或重启。
- 当前已落盘 6/12 个队伍/步长 checkpoint：TomatoNuts、MuGrow、AgriFusion 均完成 0.5 s 和 1.0 s，每个 288/288 区间。
- 新增只读审计器 experiments/audit_b1_second_day_checkpoint_integrity.py 对已落盘 6 项逐一检查：状态完成、24 小时 UTC 边界、每区间轨迹/有效观测分数数量、opt-in 签名、当前源码哈希全部通过；无格式错误。矩阵仍不完整，Reference、Ideas、Trigger 尚待结果。
- Reference 窗口异常行按 opt-in 保留有效执行器读回，不把异常温度用于物理状态初始化或评分。窗口级异常起始状态数量为 Reference=1、其余团队=0。
- checkpoint 中 invalid_start_state_actuator_only_row_count 实际报告全数据集排除总数（各队 13，Reference 14），不是所选窗口计数。已由单独审计发现 agc_b1_replay_counter_scope_finding_20261002.md 登记；窗口数由适配器切片独立计算。修复运行字段需等 r2 完成后进行，避免改变活动长跑后续 checkpoint 的源码哈希。
- 旧 r1 被中断的原因、文件状态与不可复现边界见 agc_b1_second_day_r1_interrupted_audit_20261002.md。其 checkpoint 不与 r2 混用。

## 软件合同验证

- tests/test_v2_conservation_kernel.py：48 passed，覆盖中央守恒求解器的库存边界、未知节点、绝对零、通量单位与拓扑检查。
- B6 传感器、延迟、EKF/UKF 与迟到观测重传播相关测试组：45 passed。
- B1 checkpoint 完整性审计器作用域测试：1 passed。

这些测试证明代码合同，不证明外部方程充分、AGC 参数已辨识、状态估计准确或自由运行预测有效。当前 B1 第二日结果只属于实测执行器/天气条件回放的步长一致性检查。

## 整体状态

B0–B8 九个批次仍有开放项；预测门未通过。V1 冻结对照继续保留；模型状态 experimental，晋级 hold。本记录不把测试通过或当前 6/12 个部分 checkpoint 解释为整日矩阵或整体目标完成。
