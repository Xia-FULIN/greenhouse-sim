# B3 六团队跨时段表面水膜候选闭合审计

范围：6 队 × 3 个共同时段，完成 18/18 个五分钟 V2 端到端候选运行，共 5400 个 1 秒子步。表面膜模式显式开启；五个膜初值均为 0 kg/m² analyst 情景，排水常数也是未校准的本地情景。

这项审计只核对已声明通量与库存的账本闭合，不等于验证膜面机理。18 个回放全部没有发生凝结、膜面蒸发或排水，因此机理覆盖状态为 `not_exercised`；零初始膜也只是 analyst 情景，不是 AGC 事实。

| 团队 | 时段 | 子步 | 玻璃/幕/冠层/地面凝结量 (kg/m²) | 各膜最大库存总和 (kg/m²) | 热率最大残差 (W/m²) | 水库存最大残差 (kg/m²/s) | 相变最大残差 (W/m²) | 状态 |
|---|---|---:|---:|---:|---:|---:|---:|---|
| tomatonuts | morning | 300 | 0 | 0 | 3.55e-10 | 1.86e-17 | 0 | pass |
| tomatonuts | midday | 300 | 0 | 0 | 3.55e-10 | 1.99e-17 | 0 | pass |
| tomatonuts | evening | 300 | 0 | 0 | 3.55e-10 | 1.96e-17 | 0 | pass |
| mugrow | morning | 300 | 0 | 0 | 3.55e-10 | 1.96e-17 | 0 | pass |
| mugrow | midday | 300 | 0 | 0 | 3.54e-10 | 1.56e-17 | 0 | pass |
| mugrow | evening | 300 | 0 | 0 | 3.55e-10 | 1.99e-17 | 0 | pass |
| agrifusion | morning | 300 | 0 | 0 | 3.52e-10 | 2.04e-17 | 0 | pass |
| agrifusion | midday | 300 | 0 | 0 | 3.54e-10 | 1.61e-17 | 0 | pass |
| agrifusion | evening | 300 | 0 | 0 | 3.52e-10 | 1.93e-17 | 0 | pass |
| reference | morning | 300 | 0 | 0 | 3.55e-10 | 1.96e-17 | 0 | pass |
| reference | midday | 300 | 0 | 0 | 3.53e-10 | 1.73e-17 | 0 | pass |
| reference | evening | 300 | 0 | 0 | 3.55e-10 | 1.9e-17 | 0 | pass |
| ideas | morning | 300 | 0 | 0 | 3.55e-10 | 2.22e-17 | 0 | pass |
| ideas | midday | 300 | 0 | 0 | 3.54e-10 | 1.73e-17 | 0 | pass |
| ideas | evening | 300 | 0 | 0 | 3.54e-10 | 1.87e-17 | 0 | pass |
| trigger | morning | 300 | 0 | 0 | 3.55e-10 | 2.07e-17 | 0 | pass |
| trigger | midday | 300 | 0 | 0 | 3.55e-10 | 1.89e-17 | 0 | pass |
| trigger | evening | 300 | 0 | 0 | 3.55e-10 | 1.99e-17 | 0 | pass |

账本审计状态：`pass`；机理覆盖状态：`not_exercised`。按账本重算通过只说明已声明通量与已声明库存一致；本次因所有换水总量为零，不证明凝结、蒸发或排水计算被实际执行。膜面换水汇总：

| 表面 | 凝结进入膜 (kg/m²) | 蒸发返回空气 (kg/m²) | 排水至 condensate (kg/m²) |
|---|---:|---:|---:|
| glass | 0 | 0 | 0 |
| thermal_screen | 0 | 0 | 0 |
| blackout_screen | 0 | 0 | 0 |
| canopy | 0 | 0 | 0 |
| floor | 0 | 0 | 0 |

该窗口为历史天气/候选闭环条件运行；模型维持 `experimental / hold`。新增的合成压力测试已触发各类表面凝结、热幕湿膜蒸发与排水并通过中央守恒检查，但其人工状态/边界仅证明代码路径，不代表 AGC 工况或参数验证。

机器结果：[`agc_b3_surface_film_multicondition_closure_20260929_r1.json`](../results/agc_b3_surface_film_multicondition_closure_20260929_r1.json)
