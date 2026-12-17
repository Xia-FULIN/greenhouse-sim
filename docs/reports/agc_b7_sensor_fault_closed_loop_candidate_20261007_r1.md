# B7 传感器故障闭环传播候选 r1

## 目的与结论

把已有的观测层合成故障检查延伸到实际闭环路径：`V2SensorModel` → 观测记录 → ClimateComputerSurrogate → 加热命令 → 水力阀门执行器 → 管路热通量 → 中央守恒求解器。测试使用 `pipe_temperature_c` 传感器输出和 HydronicPipeFluxGenerator；故障只改变观测记录，不直接写入物理状态。

接入时发现并修复一个局部字段映射缺口：传感器模型允许输出 `pipe_temperature_c`，但控制代理此前只识别 `pipe_temperature`、`heating_pipe_temperature_c` 和官方路径别名。现在 canonical `pipe_temperature_c` 可被代理消费。该修复只打通本地 V2 合同，不证明 AGC 发布字段就是同一传感器或具备相同读取权限。

该路径在当前 V2 候选架构中可运行，状态仍为 `experimental`，晋级仍为 `hold`。这项工作是软件集成检查，不是 AGC 传感器故障识别、参数校准或预测验证。

## 合成情景

| 观测情景 | 控制代理结果 | 物理路径结果 |
|---|---|---|
| 正常管温读数 35°C，候选最低管温目标 45°C | 发出 `heating_request = 10/45` | 阀门输出驱动供热—管节点通量，并积分到管路及空气状态 |
| +10°C 合成偏置 | 读数达到目标，控制请求为 0 | 不产生供热输入通量；管路仍可通过初始储热与其他已有边界换热 |
| 缺失读数 | 管温反馈环被禁用，不生成加热请求 | 阀门保持其显式初始状态，不由缺失观测产生供热 |
| 300 秒延迟读数，在 t=0 控制读取 | 记录被判为尚不可用，不生成加热请求 | 不产生供热输入通量 |

温室候选状态初始化、最低管温目标、阀门速率、管路容量/几何和供热水温均为合成夹具，不代表 AGC 实测或已校准参数。300 秒积分仅用于让隐藏管路储热对空气状态的作用可观测于软件测试；其时间范围不对应留出预测评估。

## 验收

定向命令（SensorModel、控制代理、闭环、执行器、通量、B8 捕获器相关回归）：

```powershell
uv run python -m pytest -q tests/test_b7_sensor_fault_closed_loop.py tests/test_b7_actuator_fault_runtime.py tests/test_b7_sensor_fault_scenarios.py tests/test_v2_closed_loop_runtime.py tests/test_v2_multinode_thermal_flux.py tests/test_v2_climate_computer_surrogate.py tests/test_v2_sensor_model.py tests/test_b8_authoritative_state_gate.py tests/test_b8_capture_builder.py
```

预捕获相关回归为 `235 passed, 1 deselected`；安装 r223 后，包含当前 B8 指针与捕获源码哈希一致性断言的完整相关回归为 `236 passed`。这不是全仓测试，也不表示模型方程、参数或自由运行轨迹通过预测验证。

## 证据边界与未闭合事项

- 故障类型、幅度和发生方式均为人工指定情景；AGC 数据没有相应传感器故障标签。
- 缺少逐记录观测可用时间和经验证的现场延迟分布；即时和 300 秒可用性均是人工设定的边界情景。
- 测试证明命令由观测变化影响，并经实际执行器输出和通量到达中央状态更新；不证明现实气候计算机采用同一控制律。
- 不推断故障概率、发生率、传感器噪声分布、设备安全降级策略或控制损失。
- 不改变默认试验路径，不改 V1；B7 的现场命令/回读和独立响应验证仍开放，B8 `ready=false`。
