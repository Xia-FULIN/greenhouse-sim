# AGC 温室 V2 B1：中央守恒内核接口设计

## 目的与边界

B1 的目标是建立真正的 V2 状态更新路径。当前工作树中该核心路径已经存在：V1 `GreenhouseSimulator.step` 保持单独、可运行、默认配置不变；V2 由类型化物理通量推进，不调用 V1 `update_climate_state` 来更新同一份状态。本设计稿以下接口定义是现有实现契约与剩余验收标准，不应再将中央求解路径描述为尚未实现的影子路径。

B1 只建立状态、通量生成、中央固定小步积分、事件保持和快照恢复的稳定边界。完整设备物理模型依 B2/B3 分批接入；本阶段禁止把未知通风几何、管路参数或作物参数伪装成实测值。

## 单子步数据流

```text
V2PhysicalState + Disturbance + held RealizedActuatorState + GeometryConfig
    → FluxGenerator.compute(context) -> FluxBundle
    → FluxBundle.validate_against(topology, state, config)
    → CentralConservationSolver.advance(state, bundle, dt_s)
    → next V2PhysicalState + per-node balance ledger
```

组件不得更改状态；每个外部区间按确定性固定子步推进。设定值/控制事件在其事件时间更新，子步内部保持零阶保持；子步结束后才可让控制器读取当时已可用的观测。

## 公共接口

### `PhysicalState`

作为 V2 的权威状态，不再以 `GreenhouseState` 作为库存主状态。最小字段：

- 时间戳、固定 `topology_id`、各控制体的显热库存或温度及热容量。
- 空气干空气质量、水质量、CO2 质量；RH、含湿比、CO2 ppm 为给定状态与配置推导出的视图。
- B1 兼容库存 `root_zone_water_kg_m2`、PAR 与已有作物状态；B2/B3 再扩展管路水体、表面、幕、冠层、土壤和生长状态。
- 每个状态/参数保留来源与证据等级；缺失保持 unknown，不以 0 代替。

### `FluxGenerator`

```python
class FluxGenerator(Protocol):
    def compute(self, context: FluxContext) -> FluxBundle: ...
```

`FluxContext` 是不可变输入，包含子步起止时间、`PhysicalState`、固定拓扑 ID、配置 ID、显式 `GeometryAndControlVolume`、气象边界、当步实际执行器状态和参数集。顶层映射以只读视图传递；嵌套参数对象仍需由配置层提供不可变值。输出记录沿用现有 `FluxBundle` 类别；每条通量必须具有明确 source/target node、SI 单位、面积基准、正方向、计算来源和证据等级。

### `CentralConservationSolver`

```python
class CentralConservationSolver(Protocol):
    def advance(
        self, state: PhysicalState, bundle: FluxBundle, *, dt_s: float,
        topology: ControlVolumeTopology, parameters: StateCapacities,
    ) -> StateAdvanceResult: ...
```

对每个节点统一计算：`dInventory_i/dt = Σ(流入_i) - Σ(流出_i) + 边界源/汇_i`。同一条内部通量由 source/target 一次记账、两端反号；边界通量只作用于内部节点一侧。由于当前拓扑为空气固定体积/恒压控制体，一个子步内所有空气节点的干空气净边界流率必须为零；换气 gross flow 用等量进/出记录表达，否则中央求解器拒绝通量包。显热、潜热、长波、干空气、水、CO2、光子和资源不能跨类型混加。

`StateAdvanceResult` 返回下一状态、按节点/类别的前态库存、净通量、后态库存、守恒残差和数值事件；不得静默 clip。发生非有限值、无容量节点、拓扑引用未知节点、单位不符或显式边界越界时抛出带变量和子步上下文的 `FluxContractError` / `StateBoundaryError`。允许的物理边界限制必须由明确边界通量表达，不能通过截断隐藏质量/能量差额。

### `V2Runtime` 与适配器

`V2Runtime.step_interval(state, intent, disturbances, config)` 负责事件切分、执行器推进、每子步调用 FluxGenerator 和中央求解器、汇总账本。另设 `V1CompatibilityAdapter` 在运行边界转换旧 `Action` / `GreenhouseState` 与 V2 类型；V1 默认路径不经过该适配器，也不被 V2 写回。

当前代码另提供显式 `V2RuntimeConfig`（固定拓扑、几何、步长、积分器及候选状态）和 `V1StateCompatibilityAdapter`。V1 到 V2 的库存转换必须调用者提供 CO2/干空气/根区换算假设及来源；若拓扑要求 V1 中不存在的热节点或多空气分区，适配器拒绝转换，不以空气温度复制或按体积分配库存。此适配器仅转换状态视图，不调用 V1 求解器，也不将 V2 状态自动写回 V1。

V2 快照同时保存运行配置指纹。指纹覆盖规范化后的拓扑、几何、模型参数、积分器，以及通量生成器、执行器步进器和中央求解器的 `configuration_payload()`；恢复时任一内容不同即拒绝。运行组件若不能提供可序列化的配置载荷，则不能生成可恢复检查点。该指纹用于防止相同人工 ID 下悄然替换速率/方程参数，不替代来源登记或实验版本管理。

### `SimulationSnapshot`

新增版本化 V2 快照，必须包含 V2 `PhysicalState`、拓扑/参数配置 ID、执行器内部动态、控制器状态、观测队列、事件队列、模拟时钟、随机状态和积分器设置。当前 schema v2 还核验运行配置内容指纹；恢复时拒绝未知 schema、缺失指纹或不匹配运行组件配置；不得默认为缺失隐藏状态填 0。

## 固定积分与事件语义

- 固定内部步长由配置指定；最后一个子步可缩短以精确到达外部区间或事件边界。
- 输入设定/命令/天气按各自时间戳零阶保持；仅在有明确插值策略且有源数据时插值，不推断未记录的命令时刻。
- 外部约束后命令/天气按事件时刻零阶保持；执行器步进器先按其动态方程推进一个子步，得到该步区间代表的实际输出（首版固定定义为本子步推进后的实现状态）。物理通量使用子步起点的环境状态、该子步实际执行器输出及区间保持的气象边界计算，再由显式前向 Euler 更新环境状态。该顺序固定并写入结果元数据，不允许各模块自行选择采样时刻。当前运行器必须注入执行器步进器；`HeldActuatorStepper` 仅适用于保持已实现输出，并会拒绝未实现命令。
- 每个子步仅生成、消费一份 FluxBundle；aggregate bundle 只用于报告，不能再次参与状态更新。
- V2 参数默认 `model_status=experimental`、`promotion_status=hold`；默认 simulator 仍指向 V1。

## B1 验收测试

1. 单热节点受恒定边界热流的解析解/手算步进；同一节点间热流两端能量严格相消。
2. 两空气节点水/CO2交换的闭系统总质量不变；开边界源/汇等于库存增量。
3. 资源账本累计不反向改变物理库存；PAR 不进入热量方程。
4. 改变 bundle 记录顺序不改变结果；重复消费同一 bundle 有调用边界保护，避免双积分。
5. 缺 node、错单位、NaN、容量缺失、负库存/越界均有明确异常或显式边界交换，不静默截断。
6. 同一输入下 10/15/30/60 秒积分的收敛诊断可复现；固定步长不稳定必须失败并报告，不靠裁剪通过。
7. 保存—恢复后 V2 下一步逐字段一致；拓扑 ID、配置 ID、版本不匹配必须拒绝恢复。
8. V1 默认轨迹与冻结基线一致；V2 影子计算不得改变 V1 返回值、原始数据或历史验收文件。

当前新增的 `experiments/run_v2_b1_timestep_convergence.py` 以单热节点解析解实现了首个 V2 固定步长诊断，报告存于 `docs/results/v2_b1_fixed_step_convergence_20260917.json`。它只覆盖线性单节点、已知容量/导热系数的合成问题；不能替代耦合多节点与实际候选通量下的步长/刚性检验，也不构成 AGC 校准或预测验证。

## 与后续批次的契约

B2/B3 新模块只实现 `FluxGenerator` 或按物理组件拆分后通过同一 `FluxBundle` 汇总；禁止模块间直接改写温室状态。B4 控制器只能产生 `ControlIntent`/`PhysicalCommand`，观测仅经 `ObservationQueue` 提供。B5 的参数绑定不得修改已冻结的数据划分或基线阈值。B6 滤波修正单独记账，不能混入物理通量。B7/B8 必须能从快照复现对应模式。

## 当前接口补充：已实现的可执行契约与保证边界

本节是对当前实现的版本化补充。它记录已经存在的接口约束，不把接口/单元测试通过等同于 B1 全部验收通过。

### 1. 状态、拓扑和配置所有权

- `PhysicalState` 是 V2 权威状态。空气、水和 CO2 以质量库存为准；浓度、含湿比和 RH 是从状态及配置派生的视图。节点热状态保存在 `thermal_node_temperatures_c`，干空气、水汽、CO2 和表面水库存分别保存在按节点映射中。V1 `GreenhouseState` 不能表达的多节点库存、表面水膜或作物状态必须由兼容适配器拒绝转换，不能丢弃后继续。
- `ControlVolumeTopology` 是单次运行固定拓扑：节点集合和热容量在构造后不可被调用方别名修改；内部空气、根区、其他内部节点、表面水节点和边界节点不能发生不允许的角色重叠。每个启用热节点必须同时有状态和正的有限热容量。固定节点拓扑不代表 AGC 全拓扑及每个节点容量已被数据确认。
- `FluxContext` 的时间、状态起点、实际执行器状态、几何、扰动和参数属于本子步只读输入；参数必须有限且 JSON 可序列化。缺失值要显式表达，不能用零代替未知的几何或隐藏状态。
- 快照的配置指纹用于发现配置内容变化，不会自动证明参数来源正确、配置已完整登记或其数值适用于 AGC。

### 2. 通量组合、所有权和单次消费

- `FluxBundle` 按物理意义区分空气输运、显热、潜热、水质量、CO2、短波光子、短波能量、长波辐射、作物过程和资源账本；每种通量具有固定 SI 单位。资源账本不进入物理库存更新，PAR 光子通量不作为热量通量。
- `CompositeFluxGenerator` 对实际输出物理通量的组件要求非空 `exclusive_flux_domains` 声明，并拒绝重复声明同一域、重复注册同一生成器实例、无效诊断依赖或循环依赖。所有权声明进入组件配置指纹。
- 域声明只能发现“声明层”的遗漏或冲突；它不能静态证明一个组件内部没有重复计算，也不能证明两个不同域的方程不存在物理重叠。组合审查仍须逐项检查方程和通量记录，并用单动作/组合测试验证。
- 每个运行子步执行器推进后只生成一个组合 `FluxBundle`，中央求解器消费该包一次。为汇总而生成的区间/报告包不是额外状态更新输入。输入记录顺序不是物理量，净通量使用顺序稳定的求和；仍应通过顺序置换测试维护该性质。

### 3. 空气、水汽与 CO2 守恒边界

- 内部空气节点间的 `AirTransportFlux` 同时更新两端干空气库存；节点间水汽和 CO2 必须分别以对应的 `WaterMassFlux`、`CO2MassFlux` 更新物种库存。
- 当前固定体积拓扑要求所有空气节点的干空气**净**变化为零。室外换气的 gross turnover 必须以等量流入/流出表示；若声明流率不平衡，中央求解器拒绝该包。此约束不代表真实换气率已知，也不包含显式变化空气体积的模型。
- 在共享通风模型中，同一物理质量流应驱动显热、水汽及 CO2 交换；但目前通量类型系统并不自动证明这三类通量由同一个质量流计算。该性质必须由生成器诊断量、可追踪的派生关系和集成测试共同验证，不能仅凭 `FluxBundle` 可构造就宣称满足。
- 对蒸腾、蒸发、凝结等相变，若过程需要相变潜热配对，水质量和潜热通量必须使用同一 `phase_change_id`，并有唯一 `PhaseChangeCoupling` 声明。耦合项核验单位质量潜热关系，并要求水通量、潜热通量和耦合声明的来源及证据等级一致。该约束不适用于普通显热或不发生相变的通风水汽输运，也不证明潜热参数本身已经校准。

### 4. 中央更新的失败语义和剩余风险

- 求解器按固定拓扑核对状态节点和通量节点，拒绝未知节点、缺失状态/容量、单位或语义不符、非有限值、负库存越界及固定体积空气流不平衡；不以静默裁剪伪造守恒。显式 Euler 在给定步长越界时报告失败；当前不自动细分失败子步或暗中切换积分器。
- 热节点按 `C_i dT_i/dt = Q_i` 更新；空气、根区和表面水库存按对应类型通量更新。中央求解器返回节点热、水、CO2 和空气输运余额及残差。每条内部通量必须经 source/target 两端反号，外边界只影响内部端。
- 当前热库存表示为节点温度加拓扑热容量，而气体/水库存是显式质量；接口尚未形成对所有能源载体都统一的广义库存基类。扩展水路、根区、作物和新热节点时必须继续明确状态字段、容量/派生关系、初始化证据、快照序列化和 V1 转换是否可逆。
- 上述契约的工程验收仍须分开报告：解析/手算、节点闭合、通量顺序不变、单子步唯一消费、快照确定性恢复、多组件真实候选组合、固定步长范围、V1 冻结对照、连续时间及隔间留出。前几项通过不能替代后几项。

## B0 与 B1 当前判定（2026-09-18）

- B0：基线、官方文档差异、初版差距矩阵和参数来源索引已存在；基线中原始数据 24/24 哈希可复核。`schema_map.json` 与 2026-09-17 冻结哈希不一致，必须保留为冻结后变更待登记，不能改写旧 manifest 使其匹配。设备/候选参数统一注册与运行值逐项稳定 ID 绑定仍未闭合，B0 维持 `partial`。
- B1：V2 独立通量驱动路径、中央求解器、固定拓扑、快照/指纹和部分耦合契约已经实现；V1 默认路径仍独立。完整 AGC 拓扑初始化、真实候选组件的守恒闭合、跨参数/天气/节点状态步长稳定范围、长时段以及 V1/V2 并行差异解释仍未全部验收，B1 维持 `acceptance_open`。
- 因此，此设计稿定义的是可执行接口和证据边界，不是“B1 已完成”证明。所有候选继续标记 `experimental`，`promotion_status=hold`；外部 GreenLight/Greenhouses 参数继续作为带来源的文献先验或合成情景，不得标成 AGC 校准值。

## 2026-09-28 B1-A 候选配置闭合门禁增量

`V2RuntimeConfig.closure_policy` 现在除 `report_only` 和 `require_parameter_evidence` 外，另支持显式 opt-in 的 `require_candidate_closure`。该策略不要求每个参数都是 AGC 测量：来源清楚的 `scenario_assumption` 和 `documented_prior` 可进入候选运行，但模型仍为 `experimental/hold`。它会在组件执行前拒绝缺失/空的 composite flux manifest、未闭合的组件/机制域声明、未登记活动参数、缺少容量来源或初始化来源的热节点，以及组件已声明为必需但值/单位/面积基准/来源缺失的几何输入。

`FluxGeneratorBinding.required_geometry_fields` 将组件实际依赖的几何字段纳入组合合同。目前读取 `geometry.floor_area_m2` 与 `geometry.air_volume_m3` 的多节点热模块、读取 `geometry.floor_area_m2` 的共享通风组件已声明其需求。未知且未声明为必需的其它几何字段继续留在审计记录中，不能被此门禁误读为已验证。

组合器的 `flux_domain_ownership_status` 现在允许有效的 context-only 组件（无物理通量域，但声明上下文 provider/consumer edges）；它们不需要伪造 exclusive physical domain。实际 B7 的 base LED、灌溉、雾化、surface-film、pipe-condensation 五种候选配置均通过结构门禁，但 closure report 仍为 `review_required`，且审计没有推进状态。完整报告见 `docs/reports/agc_b0_b3_candidate_runtime_closure_gate_20260928_r3.md`。该结果只证明配置合同可审计、门禁行为可执行，不证明物理边界完整、参数适用或预测性能。

本轮完整仓库回归 `716 passed in 629.29 s`；B1 closure、组合器、快照及初始状态定向测试 `58 passed`。V1 默认路径、默认 closure policy 和 `experimental/hold` 状态没有改变。
