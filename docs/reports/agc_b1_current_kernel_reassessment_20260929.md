# AGC B1 当前内核接线与验收状态复核（2026-09-29）

## 目的与结论

本复核检查 B1“V2 守恒内核”是否仍处于未接线状态，并区分 V1 对照路径与 V2 候选执行路径。依据当前工作树源码和本轮定向回归，原目标资料中的“常规状态更新仍走 `update_climate_state`”是对 V1 `Simulator` 的准确描述，但若将其理解为 V2 中央内核尚未接线，则与当前源码不符。

**当前事实：** `V2Runtime.step_interval` 在每个固定内部子步创建 `FluxContext`、调用配置的 `FluxGenerator`，然后直接调用 `CentralConservationSolver.advance` 更新权威 `PhysicalState`。事件、传感器采样边界和内部步长共同切分时间步。V2 快照保存运行指纹、状态、执行器、控制器状态、队列和资源累计量；恢复前校验拓扑、配置、步长、组件指纹和状态闭合审计。`V2UnifiedGreenhouseModel` 只路由到明确的 V2 执行模式，不持有第二份物理状态。

**兼容边界：** `GreenhouseSimulator.step` 与观测输出回放仍调用 V1 `update_climate_state`，应继续作为冻结对照。其 `step_typed_flux` / `step_observed_output_typed_flux` 是诊断迁移路径：先运行 V1 流程取得实际执行器轨迹和子步通量，再以 typed updater 重算气候状态；它不等价于由 V2 `PhysicalState` 驱动组件、每个子步再由 `CentralConservationSolver` 更新的 V2 自由运行。因此不可把这两个入口当作 B1 V2 主内核的证明。

## 源码证据

- [`v2_runtime.py`](../../greenhouse_digital_twin/core/v2_runtime.py)：`step_interval` 的逐子步顺序为执行器状态推进 → `FluxContext` → `flux_generator.compute` → `solver.advance` → 传感器响应状态推进；默认 solver 是 `CentralConservationSolver`。
- [`conservation_solver.py`](../../greenhouse_digital_twin/climate/conservation_solver.py)：中央更新先验证状态、拓扑、通量和固定体积空气交换，再按类型化热/空气/水汽/CO₂/表面水等通量更新状态并生成账本。
- [`v2_snapshot.py`](../../greenhouse_digital_twin/core/v2_snapshot.py) 与 `V2Runtime.checkpoint/resume`：V2 快照有显式配置身份和恢复校验；不是 V1 `SimulationSnapshot` 的隐式共用。
- [`simulator.py`](../../greenhouse_digital_twin/core/simulator.py)：V1 主路径仍用 `update_climate_state`；typed-flux 方法属于上述并行诊断路径。
- [`v2_unified.py`](../../greenhouse_digital_twin/core/v2_unified.py) 与 [`v2_modes.py`](../../greenhouse_digital_twin/core/v2_modes.py)：实际执行器回放和闭环模式均显式指向 V2 runtime；V1 适配是单独状态转换边界。

Greenhouses Modelica Library 的连接器/组件边界与 GreenLight 的状态—方程溯源，在此仅作为架构参照；本轮没有从外部仓库引入方程、代码或参数。AGC 本地证据仍优先，所有 V2 物理候选保持 `experimental / hold`。

## 本轮可复核证据

定向运行以下 B1 相关测试模块：

```text
tests/test_v2_runtime_and_snapshot.py
tests/test_v2_closed_loop_runtime.py
tests/test_v2a_contracts.py
tests/test_v2_multinode_thermal_flux.py
tests/test_v2_config_and_v1_adapter.py
```

结果为 **147 passed in 2.62 s**。该测试集覆盖固定子步/事件边界、typed solver、节点与通量契约、多节点状态预检、快照/恢复、闭环模式和 V1 状态适配。它是工程实现证据，不是全仓回归、现场预测验证或 B1 系统验收。

## B1 状态：实现存在，系统验收仍开放

| B1 门槛 | 当前判断 | 仍需的强证据 |
|---|---|---|
| V2 固定小步内核及事件保持 | 已接入并有定向测试 | 对正式选定的完整物理组件配置复核事件/控制/传感器共同边界与长期运行 |
| 类型化通量单次消费、节点守恒和账本 | 实现存在，部分组件/合成场景通过 | 对每个启用组件组合核实唯一所有权、跨域质量/能量闭合及边界库存账 |
| 固定拓扑与初态 | 多节点闭合审计和 fail-closed 检查存在 | 形成可审计的正式配置清单；逐配置验证所有热节点、空气分区、库存初值来源，不把未知值补零 |
| 快照/恢复确定性 | 有组件与快照专项测试 | 对正式候选完整组合做跨检查点逐字段续跑等价和失败恢复测试 |
| 数值稳定与步长收敛 | 有局部矩阵和失败诊断 | 多团队、时段、动作、边界与组件组合的预先固定矩阵仍须联合通过；不能放宽既有门槛 |
| V1 冻结对照与回滚 | V1 路径仍独立保留，已有冻结基线 | 对同一明确回放输入输出、数据哈希和正式 V1 结果做当前源码复核；typed diagnostic 结果不能替代此项 |

### 六团队初态/拓扑复核补充

将 [`初始状态所有权清单生成器`](../../experiments/audit_b0_b1_initial_state_manifest.py) 扩展为 v2：对每队实际执行器回放的初始 `PhysicalState` 调用中央求解器 `validate_state` 预检；要求热状态键、热容量节点、空气库存节点及表面液水节点与固定拓扑一致；并对总干空气/水汽/CO₂库存与分节点之和计算独立闭合残差。清单 [`r2 JSON`](../results/agc_b0_b1_initial_state_manifest_20260929_r2.json) 六队全部通过预检，拓扑同为 8 个热节点、2 个空气节点、无表面液膜节点，库存最大绝对闭合残差 `4.44e-16 kg/m²`。审计不推进状态，根区库存的 `0.2 kg/m²` 仍是明确的分析者情景先验而非 AGC 测量；玻璃、冠层、幕布和顶部空气温度仍是从主空气温度复制的隐藏初值先验。

这一增量把“六队、一个实际执行器回放拓扑”的初始化闭合从静态记录变为中央求解器同源预检，但**不覆盖**自由运行、同化、带表面膜或其它候选组件组合，因此不能将其外推为全部 V2 配置均已初始化验收。

新增 [`test_b0_b1_initial_state_manifest.py`](../../tests/test_b0_b1_initial_state_manifest.py) 作为回归保护，检查单队实时构造的中央预检、节点/总量库存闭合，以及根区与隐藏温度仍正确标记为先验而非观测。该测试与 V2 runtime/snapshot、V1 adapter 定向回归合计 `28 passed in 2.34 s`；全仓测试未运行。

所以本复核**不把 B1 标为完成**。下一步应围绕一份可复现的 V2 配置清单运行上述完整组合门槛，并对照冻结 V1 结果；若出现失败，保留失败工况与候选状态，不先切换 V1 默认物理模型。

## 验收边界

本结论证明 V2 中央更新路径在软件架构上已存在且被 V2 runtime 调用；不证明所有物理通量已完整、参数可辨识、AGC 预测门槛通过、隐藏状态真实，或 Priva 控制逻辑已复原。模型状态保持 `experimental`，`promotion_status=hold`；B0–B8 总体目标继续开放。
