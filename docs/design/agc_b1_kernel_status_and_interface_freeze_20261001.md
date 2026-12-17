# AGC B1 内核现状审计与接口冻结稿

日期：2026-10-01  
状态：工程审计稿；V2 仍为 `experimental`，`promotion_status=hold`。  
范围：校正 B1 起点、冻结模块边界、列出尚未通过的验收项；不宣称完整模型已完成或验证。

## 1. 本次工程问题

根据当前工作树和 B0–B8 目标，确定：

1. 仓库是否已有独立于 V1 的 V2 通量更新内核；
2. 已有接口分别由谁拥有状态、生成通量、积分和封存快照；
3. 哪些事项是“尚未实现”，哪些是“实现了但尚未通过验证”；
4. 如何把 B7 已完成的多起点筛查与后续 B1 验收分开归档，避免把完成状态误写成预测通过。

## 2. 结论摘要

“V2 是包裹 V1 的编排层”不符合当前代码现状。仓库目前同时有两条不同路径：

- `UnifiedGreenhouseModel` 是 **V1 兼容门面**，其物理状态更新委托旧 `GreenhouseSimulator`。
- `V2UnifiedGreenhouseModel` 是独立的 **V2 模式门面**，委托 `V2Runtime` 和模式专属 runner；没有把 V1 状态转换成 V2 状态来执行每一步。

V2 已具有类型化物理状态、固定拓扑、显式事件边界、执行器步进、通量生成、中央守恒更新、通量账本和快照/恢复。因而 B1 的准确表述应是：

> B1 核心架构与主要接口已存在，并用于若干 V2 回放/候选实验；B1 的完整验收尚未关闭。当前主要风险是物理边界和长时数值验证、各模式覆盖及与冻结 V1 对照的成套证据，而不是“缺少 V2 中央更新器”。

本结论仅针对本次检查到的工作树和文件。它不表示 V2 已成为默认运行路径、所有 B2/B3 设备均已闭合，也不表示预测性能已验证。

## 3. 当前接口与职责（代码事实）

| 边界 | 当前实现 | 当前职责 / 状态 |
|---|---|---|
| 配置与固定拓扑 | `core/v2_config.py::V2RuntimeConfig`、`climate/conservation_solver.py::ControlVolumeTopology` | 显式内部步长、积分方法、节点/热容量、几何、参数、模型与晋级状态；固定步长目前为 forward Euler。 |
| 物理状态所有权 | `data/physical_state.py::PhysicalState` | V2 权威温度、空气/水/CO₂/root-zone 库存及节点状态；V1 `GreenhouseState` 保留在兼容路径。 |
| 动作与执行器 | `core/v2_runtime.py::CompositeActuatorStepper` 及各 actuator stepper | 约束后的命令通过显式所有权映射为实现状态；未建模的实测输出可作为回读保持；无 owner 的命令按合同报错。 |
| 候选物理模块 | `climate/conservation_solver.py::FluxGenerator` 协议及 `CompositeFluxGenerator` | 读取子步状态、天气/扰动、几何、实现后的执行器状态和候选参数，返回 `FluxBundle`。 |
| 唯一 V2 状态更新边界 | `climate/conservation_solver.py::CentralConservationSolver.advance` | 校验拓扑与通量，建立逐子步 `FluxLedger`，一次更新热状态、空气/水/CO₂库存、地表水、根区水及作物状态。 |
| 离散事件与积分调度 | `core/v2_runtime.py::V2Runtime.step_interval` | 在控制事件、观测采样与内部小步边界处分段；每子步依次执行器推进→通量生成→中央积分。 |
| 运行模式 | `core/v2_modes.py`、`core/v2_closed_loop.py`、`core/v2_unified.py` | 区分实际执行器回放、控制器行为回放、端到端自由运行、同化运行；V2 门面要求明确 runner/mode。 |
| 快照与恢复 | `core/v2_snapshot.py`、`V2Runtime` / mode runner | 以 V2 状态、拓扑/配置/内部步长和运行指纹校验恢复；控制器等外部状态由相应闭环 runner 管理。 |
| V1 兼容路径 | `core/unified.py::UnifiedGreenhouseModel`、`core/closed_loop.py` | V1 仍调用旧物理核。`climate/typed_update.py` 的 `advance_state_from_flux_bundle` 是另一条实验性 typed updater，不应与 V2 中央求解器混称。 |

关键调用关系：

```text
V2 input events + PhysicalState
  → actuator stepper
  → FluxGenerator.compute(FluxContext)
  → FluxBundle
  → CentralConservationSolver.advance(...)
  → next PhysicalState + FluxLedger
```

V1 则独立保持：

```text
UnifiedGreenhouseModel → GreenhouseSimulator → GreenhouseState
```

## 4. 证据、解释与建议分开

### 代码事实

- V2 runtime 直接持有 `PhysicalState`、`ControlVolumeTopology`、通量生成器和中央求解器；V2 子步调用顺序可在 `V2Runtime.step_interval` 中核查。
- V2 求解器从 `FluxBundle` 的 typed records 建账并统一更新，不是调用旧 `update_climate_state` 来冒充 V2 积分。
- V2 `V2UnifiedGreenhouseModel` 是显式模式门面；旧 `UnifiedGreenhouseModel` 在代码文档中明确标为 V1 兼容门面。
- `typed_update.py` 仍通过 `GreenhouseState` / `ClimateParameters` 接口工作，且自身说明为 experimental；它与 `CentralConservationSolver` 是两个不同边界。
- 配置初始默认仍是 `model_status=experimental`、`promotion_status=hold`；V2 配置目前声明的求解法为固定 forward Euler。

### 上游来源事实

- 固定 GreenLight 快照在 `greenlight/_solve/core.py` 中把模型状态定义/加载与求解器分开；求解器可选 `solve_ivp` 或字符串求解路径。它可供模型组合、状态方程和求解器接口设计参考，但不能证明 AGC 观测语义、参数或控制策略。
- 固定 Greenhouses Library 快照的 `Greenhouses/Examples/Greenhouse_2.mo` 将组件与热质流连接；其文档说明幕布关闭时将空气划分为下方和 `air_Top` 两个均匀区，并说明示例采用 Venlo 型番茄温室典型参数、比利时气象/策略输入。这些是参考模型假设，不是 AGC 的直接事实。
- 本稿依据 registry 固定的 GreenLight commit `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f` 和 Greenhouses Library commit `89ae0e8097eb0751abce2013d304fa5f9c09b885` 的本地归档；未复制上游实现。

### 本地判断（推论）

- B1 的主体工程架构已实现；“B1 尚未开始”会导致重复建模和接口分叉。
- B1 最重要的剩余工作是验收和边界收紧：尤其是长时/多步长收敛、所有状态边界的显式处理、内部转移守恒、快照后续确定性、V1 冻结回放一致性，以及不同模式是否都走同一 V2 核心。
- 单次候选轨迹更好、单元测试通过、或某个一日窗口运行成功，均不能单独关闭 B1 或晋级模型。

## 5. 需要纳入 B1 验收的具体缺口

下列项是验收清单，不表示每一项都已证明为缺陷；需由专门测试或运行结果判定。

| 验收项 | 当前可确认 | 关闭门槛 |
|---|---|---|
| V1 与 V2 物理路径隔离 | 两套 state/runtime/facade 存在 | 用导入/调用边界测试证明 V2 stepping 不调用 V1 updater；V1 固定回放仍可独立复现。 |
| 内部热/质量通量符号与守恒 | 有 source/target ledger 与 solver 检查 | 两节点手算、近抵消大数顺序置换、空气区交换和整棚库存闭合用例通过。 |
| 空气体积与干空气库存 | 固定拓扑并检查干空气库存正值/交换约束 | 开窗进出流、幕上下交换的整棚干空气闭合与固定体积假设显式一致；异常输入 fail closed。 |
| 物理边界 | 本次确认并修复温度边界缺口：合成探针（空气初温 0°C、热容量 1000 J m⁻² K⁻¹、1 s 流出热 274000 W m⁻²）此前曾被 solver 接受为 −274°C。现在初态 `T <= −273.15°C` 与积分越界均报 `StateBoundaryError`；输出错误含节点、前/后温度、净热流、容量和步长，不裁剪。合成极端探针只证明边界检查，不表示 AGC 工况。 | 该绝对零度项由 `tests/test_v2_conservation_kernel.py` 回归测试覆盖；B1 仍需对其他温度别名、库存、凝结水、root-zone、作物池等状态域继续审计，并做 V2 runtime preflight 与长时边界测试。 |
| 积分与事件边界 | 固定 Euler 子步、事件/观测边界已存在 | 多内部步长、控制跳变恰在边界/子步内、长时积分及步长收敛门槛通过。不能把更小步长自动等同物理准确。 |
| 快照恢复 | V2 snapshot 有拓扑/配置/运行指纹和恢复测试 | 各四种模式在 checkpoint 后恢复并继续，逐事件和最终状态、ledger、队列、执行器状态确定性一致。 |
| 配置/来源登记 | V2 payload 及多份参数证据登记存在 | 设备/状态/参数覆盖率审计：单位、面积基准、来源版本、先验范围、可校准性、失配回退与 license 均有显式字段。 |
| 默认与晋级门 | 配置默认实验性/hold | 默认配置回归、候选开关隔离及 promotion guard 均有测试；B1 通过不能自动把物理模型升级为 validated/default。 |

### 本轮新增状态不变量审计

PhysicalState 同时保留兼容字段 pipe_temperature_c 和节点状态 thermal_node_temperatures_c["pipe"]。此前仅室内空气别名有一致性检查；当两种管温同时存在且不一致时，中央求解器会以热节点状态推进，并在返回状态时把兼容字段同步到节点值，造成一次静默状态跳变。现已在 PhysicalState.__post_init__ 拒绝不一致的双重表示，同时保留“节点尚未初始化、仅有测得/兼容管温”的合法情形。序列化恢复也经同一构造校验。

另一个字段审计也已完成：旧 thermal_storage_temperature_c 在 V1 方程与实验性 typed updater 中参与低阶储热更新，但 V2 中央求解器没有相应积分项，只在绝对零度检查时读取它。现将其明确限定为 V1 兼容字段；V2 求解器遇到未映射字段时 fail closed。V1→V2 adapter 在提供拓扑时要求调用者显式给出目标 V2 热节点，验证目标节点容量与初始冲突，记录映射诊断，并清除兼容标量；未给拓扑的纯状态往返仍可保留原字段，不代表它可进入 V2 积分。

### 本轮新增库存边界审计

`InventoryState.advance` 是 V2-A 迁移期的独立 shadow/typed-update 入口，并非 V2Runtime 的中央求解器。此前该方法对 CO₂、水汽和根区水质量库存使用 `max(0, projected_mass)`；当净通量与步长使库存越过零时，它会静默截断，导致状态变化与通量账本不再守恒。现改为校验有限正步长、有限通量率，并在任一投影库存为负或非有限时抛出 `ValueError`；不改变中央求解器已采用的 fail-closed 边界策略，也不触碰 V1 默认路径。新增测试分别覆盖三类库存的越界和非有限输入。该补丁只关闭了迁移期辅助路径上的裁剪缺口，不替代后续完整库存/长时守恒验收。

## 6. B1 接口冻结建议

本阶段先冻结现有 V2 主合同，避免新建第二套 `V2Kernel` 或重新包一层 V1：

```python
V2Runtime.step_interval(
    state: PhysicalState,
    end_time: datetime,
    *,
    input_events: tuple[V2InputEvent, ...],
    realized_actuators: tuple[RealizedActuatorState, ...],
    ...,
) -> V2StepResult

FluxGenerator.compute(context: FluxContext) -> FluxBundle

CentralConservationSolver.advance(
    state: PhysicalState,
    bundle: FluxBundle,
    *, dt_s: float,
    topology: ControlVolumeTopology,
) -> StateAdvanceResult
```

接口约束：

1. 设备/过程模型不直接改 `PhysicalState`；只输出带 source、target、unit、area basis、component/mechanism provenance 的 typed records。
2. 每个内部节点间边流由 solver 根据 source/target 在两端以相反符号记账；边的单位必须与类别匹配，过程率、资源累积和相变记录不能伪装成节点边流。
3. 同一空气质量流派生的显热、水汽和 CO₂交换共享同一 provenance/mechanism ID，且对某一类交换只登记一次。
4. 节点集合在一个 episode 中固定；幕布位置改变通量或耦合强度，不改变空气控制体库存而制造跳变。
5. 调度器负责事件保持和子步边界；solver 只消费一个子步的状态和通量。控制器只能读取当时 available 的 observation/estimate。
6. Snapshot 必须包含恢复下一步所需的全部状态；构造时拒绝拓扑、配置、求解器步长或组件指纹不一致。
7. 仅在实验证据通过后考虑替换 Euler；新的求解方法需独立 ADR、基准和回退路径，不与物理结构改动同批混淆。

## 7. 当前运行约束与安全下一步

六队各四个预定窗口的 B7 续跑已完成，共 24/24 origins。最终产物为 `docs/results/agc_v2_b7_multi_origin_free_run_20260930_r1.json` 和 `docs/reports/agc_v2_b7_multi_origin_free_run_20260930_r1.md`。条件自由运行采用未来实测天气与历史设定、1 秒内部步长、初始隐藏管温取室温先验；切分在全季检查后冻结，所以不是 untouched test，也不是当时可操作天气预报条件下的自由预测。结果显示候选短时表现大多劣于 persistence；24h 温度 MAE 1.640°C 对 1.371°C、RH 23.66 对 5.642 个百分点、CO₂ 256.5 对 67.58 ppm。6h 温度/CO₂优于 persistence，但不能抵消 RH 与其他时距退化。该结果支持保持 `experimental/hold`，不支持模型晋级。绝对零度和管温别名两项代码修复均发生在 B7 完成之后，因此 B7 源指纹仍描述其历史运行源码；新版本运行若用于结果比较，必须使用新的 fingerprint。

建议顺序：

1. 将 B7 24/24 结果存为失败/退化证据，不调参追逐该窗口；为后续真正的独立留出另行冻结日期与天气可用性定义。
2. 继续运行 B1 acceptance matrix：V1 冻结复跑、两节点手算、质量/能量 ledger、近抵消顺序置换、snapshot fork/resume、全状态边界、多步长稳定性；绝对零度和管温别名不变量虽已补测，但不代表全部通过。
3. 对每个新实现刷新 B0/B8 不可变审计快照与源指纹，并重跑受影响测试；不重写已成立的 V2 调度/solver 接口。
4. B1 工程门槛通过后，再闭合 B2/B3 中尚未覆盖的真实设备拓扑与热湿通量；所有外部参数保持候选先验并明确 AGC 可观测性限制。

本审计本身不是 B1 通过报告。B1 状态在上述测试与冻结基线证据产生前保持 `in_progress`；整体模型维持 `experimental/hold`。

## 8. 来源索引

- 本地代码：`greenhouse_digital_twin/core/v2_runtime.py`、`core/v2_unified.py`、`core/v2_modes.py`、`core/v2_config.py`、`climate/conservation_solver.py`、`climate/typed_update.py`、`data/physical_state.py`。
- 本地参考 registry/card：`docs/knowledge_base/source_registry.yaml`、`docs/knowledge_base/cards/subsystems/architecture.md`、`physical-flows.md`、`numerics.md`、`docs/knowledge_base/cards/sources/greenlight.md`、`greenhouses-library.md`。
- 固定上游归档：GreenLight `greenlight/_solve/core.py`；Greenhouses Library `Greenhouses/Examples/Greenhouse_2.mo` 与 `Greenhouses/package.mo`。
- 本地权威边界仍由 AGC 技术文档、数据 manifest、schema map 和已发布数据验证报告确定；本稿不以外部默认值覆盖它们。
