# B1 V2 中央内核路径与定向验收 r1

## 结论

当前代码已存在独立 V2 状态更新主链，不能再把“V2 仍走 V1 `update_climate_state`”当作整个 V2 runtime 的事实。`V2Runtime.step_interval` 的每个子步先推进执行器，再由 `FluxGenerator` 生成 `FluxBundle`，随后调用 `CentralConservationSolver.advance` 更新 `PhysicalState`；V1 兼容门面是另一条独立路径。旧 `climate/typed_update.py` 仍是独立实验性兼容更新器，不应与此中央求解器混称。

## 当前执行证据

完成 10 个核心测试模块的定向运行：V2 守恒内核、固定子步与快照、闭环链、复合通量所有权、运行闭合审计、传感器模型、步长收敛，以及集成边审计/全状态容差，共 **185 项通过，0 项失败**。

首轮执行中 179 项通过、6 项闭环测试失败；根因是 Windows Python 环境缺少 IANA 时区库，无法解析 `Europe/Amsterdam`。仓库原先未声明依赖，但夜间幕布约束依赖该时区数据。已在项目依赖和锁文件中加入 `tzdata`（锁定 2026.5），同一组测试重跑后 185 项全部通过。该修正处理的是运行可移植性，不是物理模型变化。

V1 当前回放审计 r22 为 `passed_current_v1_replay_with_floating_point_roundoff`，六队差异列表为空；容差内的浮点舍入明确保留为非 bitwise-exact 状态。V1 历史输出未覆盖。

## 尚未关闭的边界

这组结果证明软件路径和选定工程合同，不证明完整 B1 验收。B1 当前仍有 10 项开放问题，包括独立时空留出、六队 Reference 近饱和 RH 边界失败、隐藏顶层空气/表面状态的独立证据、候选通量物理充分性，以及预测验收。全部测试通过不能代替现场可观测性、参数可辨识性或自由运行预测验证。

权威机器记录：[agc_b1_v2_kernel_path_review_20261007_r1.json](../results/agc_b1_v2_kernel_path_review_20261007_r1.json)。当前全局状态仍为 `experimental / hold`；完整测试套件未运行。
