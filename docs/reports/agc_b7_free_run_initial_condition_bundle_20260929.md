# B7 自由运行起始条件包与复现边界（2026-09-29）

## 变更

B7 三间隔自由运行 pilot 此前记录了各间隔结束状态和组件/参数注册表，但没有在结果文件中保存开始运行时的完整 `PhysicalState`，也没有导出正式 V2 检查点。现有 `PhysicalState.to_dict/from_dict` 与 V2 checkpoint contract 已支持完整状态往返，因此 pilot 输出 schema 升为 `agc-b7-end-to-end-free-run-pilot-v2`，新增起始条件包和末端正式快照。

`initial_condition_bundle` 含：

- 起始 AGC 观测身份（队伍、文件、行号、时间、窗口索引）和完整序列化 `PhysicalState`；
- 窗口开始时已发布的实际执行器输出及显式雾化初值；
- `ClimateComputerSurrogate` 初态、运行模式、状态估计器是否启用；
- V2 runtime 与闭环配置指纹、入口时的空传感器队列/事件队列/资源累计量、传感器初次采样策略；
- 明确限制：此为起始条件包，不是可直接交给 `resume()` 的 `V2SimulationSnapshot`。

另外 `final_snapshot` 来自正式 `V2ClosedLoopRuntime.checkpoint()`，包含末端 `PhysicalState`、执行器、保持命令/扰动、控制器状态、观察队列、待处理事件、资源账、传感器响应记忆、runtime 指纹和闭合审计指纹，schema 为 `agc-greenhouse-v2-snapshot-v2`。基础物理配置 ID 与实际闭环 runtime ID 分字段保存；快照校验使用后者，防止将配置谱系 ID 误作可恢复 runtime 身份。

这一新增只记录仿真开始时已存在的状态，不改变实际执行器初值选择、传感器首样本策略、控制输入、物理通量或状态更新。窗口内后续实际设备输出仍由候选动态生成；天气/setpoint 的可用性假设和隐藏状态先验维持原声明。

## 复核证据

机器产物为 [`Mugrow 三间隔 pilot r7`](../results/agc_v2_b7_free_run_pilot_mugrow_20260929_r7.json)。完整初始 `PhysicalState` 共 21 个顶层字段，可经 `PhysicalState.from_dict` 往返恢复；末端 `V2SimulationSnapshot.from_dict` 在预期拓扑、实际 runtime 配置 ID、步长和 runtime 指纹下成功加载，并原样重序列化。快照时间等于 pilot 终点 `2024-09-11T06:05:00+00:00`，closure fingerprint 存在。pilot/configuration coverage、闭环和通用 checkpoint-resume 回归合计 `10 passed in 10.28 s`。

与先前 r5 对比，同时移除 `initial_condition_bundle` 和 `final_snapshot` 并将 schema 版本回映后，其余顶层配置、全部三间隔控制输入、实际执行器、状态、通量、守恒和诊断字段逐项完全相同。这支持“只增加状态/快照记录、不改变轨迹”的判断，但不是预测验证。重跑的 [B0–B7 配置/参数覆盖审计 r7](../results/agc_b0_b7_configuration_parameter_coverage_20260929_r7.json)会引用对应当前工作区快照；11 个活动组件共 182 项参数绑定，控制意图单位/来源/可用时间覆盖仍为 48/48。可用时间仍按该回放的显式同时间情景策略处理，不能解释为 AGC 实测延迟。

## 限制与状态

起始条件包仍不能独立重建 Python runtime 对象；末端正式快照通过 schema、身份和 fingerprint 校验，但本轮没有从该 Mugrow 快照重建 B7 组件图并运行后续自由控制区间，因此不能宣称 B7 跨进程端到端恢复已验证。通用 runtime 的 checkpoint/resume 确定性回归通过。天气被当作时刻可用的场景假设，玻璃、冠层、幕、顶部空气、根区和等效管路状态仍含候选/先验成分，未被观测数据完整辨识。`model_status=experimental`、`promotion_status=hold`，B7 预测门槛和 B0–B8 总目标均未通过。
