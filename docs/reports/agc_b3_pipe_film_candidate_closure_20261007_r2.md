# B3 管路表面湿膜候选运行时闭合 r2

## 结果与边界

在 r1 独立组件测试之上，新增 opt-in V2Runtime 场景：合成加热意图经限速阀门候选变为实际阀位，驱动 HydronicPipeFluxGenerator；管路表面候选在同一子步读取管节点与主空气库存，输出冷凝水、管路潜热和湿膜库存通量；CompositeFluxGenerator 合并后交由 CentralConservationSolver 单次推进。

运行时测试显式初始化 pipe_film=0，并声明固定水库存拓扑节点；冷热状态、湿度库存、阀门速率、供水温度、管道几何及传热参数都是合成场景值，不是 AGC 观测或校准值。新组件仍需显式装配；默认 V2 配置与 AGC pilot runner 均未启用，V1 默认路径不变。

## 新增验收

独立组件定向测试现为 5 passed。新增测试检查实际阀位从加热命令推进、供热通量和管膜冷凝记录存在、管膜库存进入状态、连续运行与 10 s 检查点/恢复后的 20 s 运行逐字段一致，以及每个中央求解子步守恒残差小于 1e-9。

可复跑命令：

```powershell
uv run --extra test python -m pytest tests/test_pipe_surface_water_candidate.py -q
```

以上只证明接口组装、运行时状态所有权、快照恢复与合成案例守恒。它不证明管壁代理温度、湿膜形成/排水过程或任何参数适用于 AGC，也不证明自由运行预测性能。GreenLight 与 Greenhouses-Library 的引用方程描述温室表面传质；其对管路湿膜的应用仍是本地结构假设。B3 管壁/凝结现场证据保持 open；model_status=experimental，promotion_status=hold。
