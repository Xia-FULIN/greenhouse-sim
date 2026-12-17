# AGC B0/B1 现状增量复核

### 2026-09-29 动态加热管参数回退元数据小切片

**范围纠正：** 前述 140 个直接参数绑定来自 B0 的参考队伍“实测执行器回放”代表配置，其中加热组件是 `measured_pipe_temperature_heat`；它不是完整运行系统的全部活动参数，也不包含 B7 自由运行试验的 `candidate_hydronic_pipe`。本轮重跑该 140 绑定审计仍显示 `initialization_policy=0/140`、`fallback_policy=0/140`，这反映的是该特定配置，不能用来评价未装配进此配置的动态管路候选。新结果见 [`参数元数据完整性 r4`](../results/agc_b0_parameter_metadata_completeness_20260929_r4.json)。

**实现：** 为 [`HydronicPipeParameters.configuration_payload`](../../greenhouse_digital_twin/climate/hydronic_pipe.py) 中的 16 个参数绑定登记了逐参数初始化/回退语义：固定候选配置参数的初始化标记为 `not_applicable`；必需的管容量、供水耦合、几何、发射率、幕长波透射率、对流系数及六个辐射目标因子缺失或非法时拒绝配置，且不替换外部仓库默认值；可选管道凝结系数保持默认关闭、缺参时省略对应水和潜热通量；凝结模型选择默认关闭并拒绝未知选择器。参数值、先验、方程和运行默认均未改变，也没有把这些参数计入 AGC 校准。

定向验证：`tests/test_v2_multinode_thermal_flux.py` **54 passed**；新跑的三步 Mugrow 自由运行 pilot 输出 [`B7 动态管路配置 r1`](../results/agc_v2_b7_free_run_pilot_mugrow_20260929_r1.json) 中包含该 16 项绑定，逐项检查均有 `initialization_policy` 与 `fallback_policy`，状态仍为 `experimental / hold`。此 pilot 只是三段短期集成/配置审计，不是预测验证。随后发现共享通风 12 项绑定在原配置中仍缺参数级来源版本、可辨识性和回退信息，因此继续扩展审计与登记，详见下节。当前源码快照已推进到 r118，24/24 数据 manifest 哈希匹配；全仓测试仍未重跑。

### 2026-09-29 B7 通量组件配置参数覆盖审计 r2

新增[`B7 配置参数覆盖审计器`](../../experiments/audit_b0_b7_configuration_parameter_coverage.py)与[机器结果 r2](../results/agc_b0_b7_configuration_parameter_coverage_20260929_r2.json)，输入为新生成的三段 Mugrow 端到端自由运行配置[`pilot r2`](../results/agc_v2_b7_free_run_pilot_mugrow_20260929_r2.json)，并绑定源码/数据快照[r118](../results/agc_b0_current_snapshot_20260929_r118.json)。范围严格限定在该 pilot 实际装配的 11 个通量组件的 parameter bindings（182 项）；不把其他回放模式或设备/控制器/观测器设置并入分母。

| 字段 | 已登记 | 显式未知/不可用 | 显式不适用 | 缺失 |
|---|---:|---:|---:|---:|
| 单位 | 182 | 0 | 0 | 0 |
| 面积基准 | 80 | 0 | 102 | 0 |
| 值来源 | 182 | 0 | 0 | 0 |
| 参数级来源版本 | 138 | 0 | 0 | 44 |
| 证据等级 / 校准状态 | 182 / 182 | 0 / 0 | 0 / 0 | 0 / 0 |
| 可辨识性 | 65 | 0 | 0 | 117 |
| prior low/high | 16 / 16 | 0 / 0 | 0 / 0 | 166 / 166 |
| 先验范围状态 | 25 | 3 | 0 | 154 |
| 运行默认策略 | 65 | 0 | 0 | 117 |
| 初始化策略 | 2 | 0 | 28 | 152 |
| fallback 策略 | 32 | 0 | 0 | 150 |

字段覆盖只表示该绑定的运行配置已写出相应元数据，不表示来源/数值已独立核真、参数已辨识或模型已验证。尤其不能把 16 条 `prior_low/high` 都视作统计先验；各绑定保留其 `value_origin` 和先验范围语义。

本轮补齐：动态管路 16/16 有固定参数初始化 `not_applicable` 及逐项 fallback；共享通风 12/12 有参数级 source version、identifiability、prior-range status、runtime-default、初始化和 fallback 说明。共享通风的真实错误策略是：缺少独立迎风/背风有效窗面积、有效高度/空气体积或量纲正确的 `leakage_velocity_factor` 时拒绝该候选步，**不会自动回退 V1**；旧 `leakage_coefficient_m_s` 不可替代无量纲泄漏因子。此点由 [`SharedAirflowFluxGenerator.compute`](../../greenhouse_digital_twin/climate/shared_ventilation.py) 代码与对应测试核实。它只说明接口策略被明确，不能说明现有 AGC 几何已经齐备。

覆盖审计单测、共享通风和多节点热流回归合计 **74 passed**；三段 pilot 成功生成，但不是长时预测或留出验证。局限仍包括：审计没有统计控制器、执行器、传感器、几何、状态初始化和场景输入；182 项也只对应 Mugrow 当前这一配置。全局仍有 44 个来源版本、117 个可辨识性、154 个先验范围状态及 150 个 fallback 元数据缺项；B0/B1 不关闭，模型保持 `experimental / hold`。

### 2026-09-29 B7 全运行配置溯源扩展 r3

前一节 r2 只覆盖 11 个通量组件的 182 条 `parameter_bindings`，且 B7 结果未序列化实际闭环控制器和命令分配器。本轮修复该可审计性缺口：pilot 新版 [`r3`](../results/agc_v2_b7_free_run_pilot_mugrow_20260929_r3.json) 额外保存 `V2ClosedLoopRuntime.configuration_payload()`；其审计结果见[配置覆盖 r3](../results/agc_b0_b7_configuration_parameter_coverage_20260929_r3.json)。闭环配置能追溯规则代理 ID、运行模式、输入权限、全局来源/证据、目标集、屋顶窗分配策略及天气/初始观测策略；它仍明确是透明规则代理，不是 Priva 内部控制器重建。

扩展清单按对象分开，**不并入原 182 条 flux 参数分母**：15 个控制目标、5 条执行器参数绑定、28 个数值执行器动态配置项、4 个传感通道、8 个结构化几何字段、7 个初始化配置记录及 4 个场景/边界记录。15/15 个控制目标缺逐目标单位、来源和证据字段；其上层控制器来源与证据已单列保留，审计不向每个目标静默继承。4/4 个传感通道有明确单位、来源、零偏/零噪声/零延迟及零响应时间场景值，但 4/4 均缺校准状态，因此只是集成测试传感器配置。8 个结构化几何值中 5 个（覆盖层、冠层、管路换热、幕布有效面积及通风有效面积）明确为空；8/8 个几何记录均没有不确定性上下界。屋顶/侧窗有效面积仍不可用，故这份审计没有让共享通风候选因“有配置记录”而显得几何闭合。

初始化审计只涵盖 pilot 明确输出的 7 个起始配置项目，不把区间终态误作初态；场景审计包含注册的灌溉假设、天气边界、管路凝结候选开关和雾化场景。执行器的 5 条逐参数元数据绑定来自灌溉脉冲 stepper；其余动态设置仍在独立数值清单中保留，不能把这 5 条误读成全体执行器已完成逐参数追溯。覆盖值代表“配置字段是否被显式记录”，不是方程正确性、参数辨识或 AGC 校准结论。

定向测试：B7 配置审计 **6 passed**；B7 free-run 集成与配置审计合计 **16 passed in 58.11 s**。全仓测试未运行。pilot 仍为三段集成配置而非预测验证，模型继续 `experimental / hold`；V1 默认路径、方程和历史结果未变。

### 2026-09-29 B7 控制目标语义登记 r4（修订 r3 缺项）

r3 明确暴露了 15 个控制目标缺逐目标单位/来源。本轮针对该缺口新增只读 `target_semantics_payload()`，并把它作为 B7 配置 registry 独立字段输出；**不并入** `V2ClimateComputerSurrogate.configuration_payload()`、闭环指纹或快照身份，不改变目标数值、控制决策、接口权限或物理方程。新的[`pilot r4`](../results/agc_v2_b7_free_run_pilot_mugrow_20260929_r4.json)和[覆盖审计 r4](../results/agc_b0_b7_configuration_parameter_coverage_20260929_r4.json)取代 r3 作为当前覆盖证据；r3 原结果保留，反映补登记前真实发现。

15/15 个目标现在逐项记录内部单位、面积基准、运行配置值来源、证据等级、本地字段位置、值覆盖策略和 `not_AGC_calibrated` 状态。10 个可映射目标逐项链接至已发布的 setpoint-like channel，源单位与 `channel_info.json` 精确保留；测试将每一条映射和单位直接对照发布元数据。另 5 个（CO₂ deadband、最大湿度规则阈值、最小通风开度、灌溉时长及单次灌溉时长）明确标为本地控制/调度参数，没有伪造 AGC 通道。十个发布通道的 channel_info 类型为 `parameter`、发布可读；**这不能证明团队具备写权限**，其 `official_channel_write_authority` 仍明确为 `not_established_from_published_export`。发布设定值仅可通过现有接受且按时可用的 `ControlIntent` 覆盖代理配置目标；策略/VIP未提升为写入命令。metadata-only registry 不进入 runtime fingerprint，避免审计增补改变运行身份。

新增的控制目标 registry 单测验证 15 个 `ControlTargets` 字段均有映射、10 个官方字段与 AGC 适配器一一对应且单位匹配发布 `channel_info.json`；单独断言登记调用前后 runtime configuration payload 完全相同。该测试发现并修正了一处测试期望的映射方向错误（适配器是 source-channel→local-target）；该首轮失败是测试夹具方向问题，不是运行模型行为失败。最终气候计算机、B7 配置审计和 B7 free-run 定向回归 **37 passed in 65.87 s**。对应工作区快照[`r120`](../results/agc_b0_current_snapshot_20260929_r120.json)哈希了 683 个运行/测试/实验源文件，24/24 发布数据哈希匹配。控制目标值仍是候选配置，AGC 发布数据不能证明规则控制器参数或 Priva 内部算法；模型仍 `experimental / hold`。

### 2026-09-29 加热输入路径与参考模型差距复核

本次把加热相关代码拆成三种不可混称的运行边界：

| 路径 | 当前实现 | 可支持的结论 | 主要缺口/约束 |
|---|---|---|---|
| V1 实测输出回放 | `GreenhouseSimulator._effective_heating` 默认优先把 `energy/energy_use.heating` 作为区间热量输入；该字段按已核验公式具有每温室面积区间能量语义。只有计量缺失或显式关闭优先级时，才使用管温—空气温差代理。 | 适用于观测输出驱动的气候回放；默认分支在计量与管温代理之间是择一输入，不把两者相加。 | 有效传入温室的热量比例仍是情景参数；这是输出回放，不是设定值到热量的因果辨识。参见 [`heating_energy_semantics_audit_v1.json`](../results/heating_energy_semantics_audit_v1.json) 与 [`simulator.py`](../../greenhouse_digital_twin/core/simulator.py)。 |
| V2 实测管温候选 | `PipeHeatTransferFluxGenerator` 从带测量证据的实际管温计算管道对流显热；缺测适配器省略通量，不零填、不保持上一值。 | 可检验已测管温到环境显热通量的候选映射。 | 其输出只含管—空气对流项；不能从它推回供水流量、混水阀、管路储能或完整管—冠层/地面/玻璃长波网络。若与动态管路组件同时装配，应由独占物理域冲突检查拒绝，而不是把两种模式叠加。参见 [`pipe_heat.py`](../../greenhouse_digital_twin/climate/pipe_heat.py) 与 [`composite_flux.py`](../../greenhouse_digital_twin/climate/composite_flux.py)。 |
| V2 动态管路候选 | `HydronicPipeFluxGenerator` 将显式候选供水温度和阀位作用于管节点，再由该节点向空气及表面传热/辐射；V2 B7 pilot 使用 60°C 分析者边界及分析者给定容量、几何和换热参数，并移除基础配置中的实测管温热通量组件。 | 可检验“供热边界→管路热库存→环境通量”的架构和账本闭合。 | 60°C、供水导热系数、管长/直径和管容量均不是 AGC 校准值；AGC 发布的混水阀后 `pipe_temperature` 是实测输出，不能自动等同于模型所需的供水温度或管壁温度。完整供回水/流量/混水阀水力模型仍未建立。参见 [`hydronic_pipe.py`](../../greenhouse_digital_twin/climate/hydronic_pipe.py)、[`run_v2_b7_free_run_agc_pilot.py`](../../experiments/run_v2_b7_free_run_agc_pilot.py) 和[热流闭合审计](agc_b1_heat_flow_energy_closure_20260928_r6.md)。 |

参考差距（GreenLight / Greenhouses Modelica Library）：本地动态候选已经具备单个管节点容量、供热输入、对流、长波及中央积分的骨架；Greenhouses 的管组件进一步表达流体能量动态与按管路/水力配置确定的传热，GreenLight 则为管路热容量和表面换热方程提供出处。当前本地模型仍是 floor-area 等效的候选简化，未复现真实水路分段/流量/混水过程，也没有 AGC 管壁温度与管路流量可供校准。因此“结构上借鉴成熟模型”成立，“与上游完整模型等价”或“AGC 加热机理已验证”均不成立。Greenhouses 组件边界参见[官方组件文档](https://github.com/queraltab/Greenhouses-Library/blob/89ae0e8097eb0751abce2013d304fa5f9c09b885/docs/greenhouse.rst)；本地固定版本与来源登记以 [`source_registry.yaml`](../knowledge_base/source_registry.yaml) 为准。

**审计判断：** 现有三条加热路径本身没有证据表明默认在同一物理路径内重复注入热量；V1 计量输入与代理择一，V2 实测管温和动态管路通过排他热流域建模。但仍须在每个活动 V2 配置清单中核对组件是否互斥，并把计量资源账本与物理热输入分开。六队逐节点热能闭合审计只证明已发射通量与状态增量的算术一致，不证明热源边界完整或参数正确。模型继续 `experimental / hold`。

### 2026-09-29 V2 自由运行首采样与加热路径复核

**代码修正：** V2 `END_TO_END_FREE_RUN` 现在在首次控制读数前，从当前 `PhysicalState` 经配置的传感器模型生成一次初始模拟观测；首采样仍服从通道 `latency_s`，未知可用时间和正延迟不会被提前消费；外部观测仍被自由运行模式拒绝。该修正只影响 V2 初始化，不改 V1。新增覆盖 0 s、5 s 和未知延迟的测试。

**直接证据：** 对 TomatoNuts 2024-09-11 05:50 UTC 起始窗口（AGC 行内气温 18.9°C，气候计算机可写 heating setpoint 缺失），候选规则代理使用其配置默认目标 19°C，在模拟传感器零延迟场景下发出 0.02 heating request，候选阀门到达 2%，管路供热输入为 16.44 W/m²；`heating.hydronic_supply_to_pipe` 在 300/300 个子步非零。相同控制读数也触发候选 CO₂请求。这是“默认候选目标 + 起始状态 + 零延迟传感器场景”的自由运行结果，**不是 AGC 的供热/CO₂实际动作或 Priva 控制规律证据**。原始行还含 pipe temperature 0.0、heating energy `1e-10` 与 minimum-pipe VIP 25°C；这些数值的传感/计量语义需要 B0 证据审查，不得直接当作物理真值或供热能量。

**规格审计：** 新运行首次激活供水边后，独立 expected-edge 对账发现旧规格把供水→管路边误标成 `heating.pipe_to_indoor_air`，而运行 FluxLedger 的域是 `heating.supply_to_pipe`。已修正规格并重算：基础 V2 候选自由运行图谱 r6 为 87 条唯一边，expected-edge 为 61 条非零、1 条仅零值、3 条未证明激活、0 条未登记；基础联合审计 r4 对 18/18 配置精确匹配，拓扑/状态结构覆盖完整，运行闭合仍为 18/18 `review_required`，含 288 个 unknown。

**雾化候选对照：** 同一修正代码下，5 s/min 雾化假设图谱 r5 经严格联结同样 18/18 指纹匹配；子集 expected-edge r10 的三条注册路径均观测到非零，未蒸发液体排液边为 18/18 运行、450 个非零子步。多域闭合 r6 为 18/18 运行、5,400 子步通过，内部热/水/CO₂边抵消和相变潜热配对残差为 0；这只验证声明软件情景的记账闭合。最新综合对账 r5 保留基础候选自由运行状态标签不变，AGC 动作响应验证仍为 false。模型继续 `experimental / hold`。

定向回归 **62 passed**。全仓 pytest 的最近一次完整运行是 **835 passed、2 failed**；两项失败是历史雾化 reconciliation 固定读取旧图谱，旧 SHA 被当前脚本正确拒绝。刷新证据路径后相关定向用例通过，但完整套件尚未重跑。参考知识库 `VERIFY OK`。B0 当前源码与数据快照更新为 [r114](../results/agc_b0_current_snapshot_20260929_r114.json)：681 个运行/测试/审计 Python 源及项目配置文件、24/24 数据文件 SHA-256 与现有 manifest 一致；快照生成器为[可复跑脚本](../../tools/audit_b0_workspace_snapshot.py)。尚未关闭参数未知项，也未通过预测验收。

新产物：[基础边图 r6](../results/agc_b1_multidomain_edge_graph_20260929_r6_baseline.json)、[基础预期边 r8](../results/agc_b1_expected_edge_spec_audit_20260929_r8_baseline.json)、[基础联合审计 r4](../results/agc_b1_integrated_configuration_edge_audit_20260929_r4_baseline.json)、[雾化边图 r5](../results/agc_b1_multidomain_edge_graph_20260929_r5_fogging_candidate.json)、[雾化多域闭合 r6](../results/agc_b1_multidomain_flux_closure_20260929_r6_fogging_candidate.json)、[雾化综合审计 r5](../results/agc_b1_activation_evidence_reconciliation_20260929_r5_fogging_candidate.json)。

### 2026-09-29 B1 显式雾化候选动作联合审计

将基础回放的严格配置—拓扑—通量边对账扩展到显式假设雾化情景（5 s/min）。新图谱使用完整运行包源码 SHA-256 清单；独立 expected-edge 审计发现 62 条非零边、2 条仅零值边、1 条激活尚未证明边，0 条未登记边。假设动作令唯一观测边从基线 86 增至 87，但这只说明候选代码路径发出了对应通量记录，不代表 AGC 实际雾化输出或真实设备响应。

基础情景与雾化情景各自完成 18/18 配置指纹、队伍和时间区间精确连接；两者拓扑结构覆盖均完整，但 18/18 参数/运行闭合结果仍为 `review_required`。雾化情景仍有 16 项未知、167 项情景假设、66 项登记先验及 25 项已闭合项/配置（各队伍窗口一致）；不得将假设触发结果写回实测证据。定向回归 37 passed，参考知识库 VERIFY OK；全仓测试未运行。结果见[假设雾化边图](../results/agc_b1_multidomain_edge_graph_20260929_r4_fogging_candidate.json)、[预期边审计](../results/agc_b1_expected_edge_spec_audit_20260929_r5_fogging_candidate.json)、[严格联合审计](../results/agc_b1_integrated_configuration_edge_audit_20260929_r3_fogging_candidate.json)及[同版基础对照联合审计](../results/agc_b1_integrated_configuration_edge_audit_20260929_r3_baseline.json)。当前推进的是接口和证据链验证，未构成模型预测验证；状态继续 `experimental / hold`。

### 2026-09-29 B1 配置—边图同指纹联合审计

新增[联合审计器](../../experiments/audit_b1_integrated_configuration_edges.py)、[配置—拓扑—边图报告 r2](agc_b1_integrated_configuration_edge_audit_20260929_r2.md)及[机器结果](../results/agc_b1_integrated_configuration_edge_audit_20260929_r2.json)。首次尝试将闭合审计接到旧边图 r2 时，发现 TomatoNuts/time_window_1 的重构配置指纹为 `68de191c…`，旧图记录为 `92ec91bde…`，因此严格拒绝连接；旧边图的 7 项 source manifest 虽与当前相符，但只覆盖 7 项，而本地运行包有 120 个 Python 源文件（旧清单遗漏 117 项），不能证明组件实现身份完整。保留旧 r2 文件，不覆盖。

已把边图生成器源码清单扩展至整个 `greenhouse_digital_twin` Python 包及关键审计脚本、预期边规格和数据 manifest，重跑基础边图 r3 与 expected-edge r3。联合审计确认 18/18 个队伍×时段配置的重构 configuration fingerprint、队伍和区间起止时间都与各自实际通量边图精确匹配；未推进状态。18/18 拓扑/状态结构覆盖完整。expected-edge 结果仍为 59 条非零、2 条仅零值、4 条未观察到激活，未登记边为 0。运行闭合仍是 18/18 `review_required`：汇总 finding 含 288 个 unknown、3,006 个情景假设、1,188 个 documented prior 和 450 个 closed。故本轮证明了审计证据可逐运行连接，但不证明四条条件边已物理激活、参数适用、全拓扑方程完备或预测有效。

定向回归 `37 passed`，参考知识库 `VERIFY OK`；全仓测试未运行。边图 r3 的 128 项完整运行源码 SHA-256 manifest 与当前源码逐项一致，机器结果内全部配置指纹均已复核。工作区快照推进至 [r113](../results/agc_b0_current_snapshot_20260929_r113.json)：678 个运行/测试源码进入清单，24/24 发布数据 SHA-256 匹配。该发现把下一项 B1 工作收窄为：对 `not_observed_activation_unproven` 中的供热/雾化边分别用声明清楚的候选动作重跑同指纹联合审计，并对剩余 288 个 unknown 按活动配置逐项审计；基础 AGC replay 标签仍不得改成已观测激活。模型继续 `experimental / hold`。

### 2026-09-29 当前源码下的配置证据复核

为避免沿用旧闭合报告，按当前源码重新运行了只读 [B0/B3 配置闭合审计 r4](agc_b0_b3_candidate_runtime_closure_gate_20260929_r4.md) 和[完整目标拓扑覆盖 r4](agc_b1_full_topology_coverage_20260929_r4.md)。前者在 `require_candidate_closure` 下构造基础 LED、灌溉、雾化、表面膜水、管路凝结五种候选配置，均无 invalid finding、无 blocker，未推进状态；但审计状态仍为 `review_required`，每配置仍含 14–16 个 `unknown` 和 167–172 个情景假设 finding。策略无拒绝不等于参数/证据完整。后者确认两个 pilot 在节点角色层面具备目标热/空气拓扑、所需 PhysicalState 与活动 Chapter 9 作物状态均完整；基础配置的五个表面水库存是关闭/瞬时排液，而表面膜水候选才配置这些库存。此结果只证明结构覆盖，不证明方程、容量、表面积/参数、表面凝结或长期预测有效。

同时按当前代码重跑六团队参数追溯矩阵 [r3](../results/agc_b0_all_team_candidate_config_traceability_20260929_r3.json)：六个基础团队配置和 Reference LED opt-in 均为 0 个活动数值参数追溯缺项；六队共享同一参数签名，含 136 个组件参数 ID 与 16 个情景输入 ID。每队仍有 5 个几何 unknown。该证据将“配置已登记、团队参数一致”与“几何/数值适用于 AGC”分开；不是 B0 全局参数登记完成或参数已校准的证明。

本轮重新核对固定上游方程及本地实现：Greenhouses `NaturalVentilationRate_2` 是屋顶有效开口/地面积乘风压—热压项，按幕位把流量分给主空气/顶部空气并分配泄漏；GreenLight Vanthoor Eq. 8.65 的屋顶形式与复合 roof/side 形式并存。当前 AGC 候选将两个独立屋顶窗开度分别乘有效面积后相加，采用同一风速/风压系数和非负热压项，再由一个共享干空气流生成显热、水汽、CO₂。它是为 AGC 控制字段改写的候选，不是任一上游方程的原样复刻；没有显式风向—逐窗压差耦合，且窗面积、网阻、泄漏均未由 AGC 校准。该限制及参数边界已在[共享通风候选设计](../design/agc_v2_shared_airflow_candidate.md)和[上游参数核对](agc_b0_shared_airflow_reference_seed_reconciliation_20260929.md)登记；模型仍 candidate/experimental。

相关六队追溯、拓扑、运行闭合和 expected-edge 定向回归 `35 passed`；参考知识库 `VERIFY OK`。全仓测试未运行，24/24 数据哈希与当前工作区快照 [r112](../results/agc_b0_current_snapshot_20260929_r112.json)一致。配置审计输出：[r4 机器结果](../results/agc_b0_b3_candidate_runtime_closure_gate_20260929_r4.json)、[拓扑 r4 机器结果](../results/agc_b1_full_topology_coverage_20260929_r4.json)、[六队追溯 r3](../results/agc_b0_all_team_candidate_config_traceability_20260929_r3.json)。下一步应将配置级 expected-edge 对账与这些同一 configuration fingerprint 的状态/参数清单合并，针对被激活的候选动作验证边存在、未激活的基础回放继续标注 `not_activated`；不得把闭合报告的 `review_required` 或拓扑 `structurally_complete` 提升成 B1 通过。

当前 B0/B1 对齐、接口边界与下一批配置级验收门槛见[目标对齐 r2](agc_b0_b1_target_alignment_20260929_r2.md)；逐文件接口合同仍见[接口设计 r1](agc_b0_b1_file_level_interface_design_20260929_r1.md)。

### 2026-09-29 B1 雾化排液边证据对账修订

更新[综合对账报告](agc_b1_activation_evidence_reconciliation_20260929_r4.md)与[机器结果](../results/agc_b1_activation_evidence_reconciliation_20260929_r4.json)，修正先前对账表“雾化未蒸发液体排液边仍未证明”的过时结论：动作矩阵未覆盖该边，但独立的 `5 s/min` 假设雾化候选边图在 18/18 个情景运行出现该边，且多域账本闭合通过。此证据仅证明候选软件在声明的假设情景下生成并闭合该边；基础 AGC 实测执行器回放仍为 `not_observed_activation_unproven`，不构成雾化动作或响应的实测验证。此次保留原 r1/r2 对账产物及基础回放标签；模型仍 `experimental / hold`。定向回归 `5 passed`，全仓测试未运行。

### 2026-09-29 B0 V2 多节点热参考参数元数据补录

按固定 GreenLight / Greenhouses 版本把 9 条热结构参考参数记录连接到本地多节点参数字段，并明确列出参考数值与 AGC 几何、面积基准、LAI、材料和状态观测之间的未解决映射；幕布空气流系数的单位标注差异原样保留，管道凝结系数标为本地候选且默认关闭。没有将参考值写入运行配置，也没有创建概率先验。详见[审计报告](agc_b0_v2_thermal_prior_metadata_reconciliation_20260929_r1.md)和[热参数 overlay](../knowledge_base/parameter_evidence/v2_thermal_prior_metadata_reconciliation_20260929_r1.json)。缺口索引更新至 [r12](../results/agc_b0_parameter_metadata_gap_register_20260929_r12.json)：分类字段状态 2,525，仍有 862 个字段出现未登记、86 条记录含缺口、200 条记录无未登记字段。差异来自元数据登记，不代表物理参数已辨识。定向测试 `9 passed`，参考知识库 `VERIFY OK`；全仓测试未运行。源码快照 [r111](../results/agc_b0_current_snapshot_20260929_r111.json) 收录 674 个运行/测试源码文件，24/24 数据哈希匹配。模型仍为 `experimental / hold`。

### 2026-09-29 B0 V1 参数元数据映射补录

将 V1 注册表的 78 个运行参数与 78 个敏感性情景逐项映射到本地消费字段；78 个参数名对应 80 个字段绑定，其中 CO₂最大注入请求和节能幕热损失系数各有两个明确消费路径。元数据 overlay 标记这些值仅允许 V1 profile 使用，全部未校准、不是统计先验，也不作为 AGC 全局或 V2 默认。详见[审计报告](agc_b0_v1_parameter_metadata_reconciliation_20260929_r1.md)、[合并 overlay](../knowledge_base/parameter_evidence/v1_runtime_and_scenario_metadata_reconciliation_20260929_r1.json)与[缺口索引 r11](../results/agc_b0_parameter_metadata_gap_register_20260929_r11.json)：2,437 个字段状态已分类，仍有 950 个未登记字段出现、95 条记录含至少一项缺口、191 条记录无未登记字段。该状态是元数据覆盖，不是物理或预测验证。相关定向测试 `7 passed`；未运行全仓测试，V1 方程与默认行为未改，整体目标与 B0/B1 验收仍开放。当前源码快照为 [r110](../results/agc_b0_current_snapshot_20260929_r110.json)：672 个运行/测试源文件纳入哈希，24/24 发布数据文件与既有 manifest 匹配。

### 2026-09-29 B0 V1 场景范围越界修正

发现 78 个 V1 sensitivity range 中，遮光幕衰减参数的 high=`1.0625` 超过其登记上限 `1.0`；其余 77 项均在界限内。范围生成器先前只按倍率扩展，没有统一应用参数界限。现在 low/high 端点按 `ParameterDefinition` 边界裁剪，base 保持不动，并同步修正 [`parameter_scenarios_v1.json`](../../docs/parameter_scenarios_v1.json) 中该 high 值为 `1.0`。V1 遮光通量在高幕位下存在 `max(0, transmission)` 截断，越界情景会改变部分幕位响应、并在高位产生截断平台，因此该修正避免敏感性分析使用越界参数；它没有修改运行默认值或任何历史 V1 结果。

新增[边界审计报告](agc_b0_v1_scenario_bounds_20260929_r1.md)与[机器结果](../results/agc_b0_v1_parameter_scenario_bounds_20260929_r1.json)：参数注册和场景文档与运行时均 78/78 一致，当前 78/78 场景范围都在登记边界内；`6 passed`。范围依旧是工程情景、不是统计先验或 AGC 校准。场景 JSON 变更后重新生成全注册表元数据审计 r3 与差距索引 r10；数据字段缺口仍为 3,056 项、251 条记录不完整。工作区快照更新至 r109；24 个发布数据哈希仍与 manifest 一致。

### 2026-09-29 B0 Vanthoor 参数数值交叉核对续记

完成固定 GreenLight 定义文件对本地 Vanthoor/Katzin 作物候选 31 个参数的数值级 crosswalk：31/31 精确匹配。新增[交叉表](../knowledge_base/parameter_evidence/v2_vanthoor_numeric_reference_crosswalk_20260929_r2.json)、[更新 overlay r3](../knowledge_base/parameter_evidence/v2_vanthoor_parameter_metadata_reconciliation_20260929_r3.json)和[审计报告 r2](agc_b0_vanthoor_parameter_metadata_reconciliation_20260929_r2.md)。核查纠正叶片采收上限来源描述：`1e5` 对应 GreenLight 文件对 Katzin 2021 数据集的说明，不是 Eq. 7.45；参数数值和运行方程未变。

交叉表另外把果实状态 `cFruit`（上游单位 `mg{CH2O}`）与阈值 `cFruitMax`（上游单位 `mg{fruit}`）在同一平滑公式中直接比较的语义疑点明确标成未解决，没有凭空引入换算。缺口索引 r9 中 331 个字段状态得到分类，仍有 3,056 个未登记项、251 条记录有缺口。作物及 B0 定向回归结果见报告；当前工作区快照刷新至 r108，包含本轮源文件和审计产物，24 个发布数据文件均与 manifest 匹配。此次未运行全仓测试，模型保持 `experimental / hold`。

### 2026-09-29 B0 Vanthoor 参数元数据补录与 B1 六队恢复复核

新增[Vanthoor 参数证据补录报告](agc_b0_vanthoor_parameter_metadata_reconciliation_20260929_r1.md)：只为 31 条作物候选参数登记代码可证实的来源/状态，不补造文献先验范围或 AGC 默认值。差距登记 r7 将 300 个字段缺口状态分类为存在、明确未知或不适用，未登记项由 3335 降到 3087；仍有 282/286 条记录含未登记字段，逐项数值 reference crosswalk 未完成。定向测试 `3 passed`，未运行全仓测试。

六团队 24 小时实际执行器条件回放的快照/恢复审计 [`JSON`](../results/agc_b1_six_team_full_day_snapshot_resume_20260929_r1.json) 与[报告](agc_b1_six_team_full_day_snapshot_resume_20260929_r1.md)现已核验：6/6 团队各 288 区间，六小时检查点后均恢复完成；最终状态完全一致，累计过程量与最大诊断按 `1e-12` 相对/绝对容差通过。该结果只关闭固定候选配置下的确定性 checkpoint/resume 工程检查，不代表物理或自由运行预测验证。模型保持 `experimental / hold`。当前工作区快照更新为[`r107`](../results/agc_b0_current_snapshot_20260929_r107.json)：666 个运行/测试/实验源文件已哈希，24/24 发布数据哈希与既有 manifest 一致；本轮全仓测试未运行。

## 2026-09-29 增量：B0 字段语义注册表与 B1 合同

对 `channel_info.json`、发布 CSV 头及 `schema_map.json` 做当前只读复算，83 个字段及 20 mapped / 63 unmapped 与 2026-09-19 覆盖审计逐字段一致，没有发现发布数据或 canonical mapping 漂移。新增[字段语义审计说明](agc_b0_semantics_b1_contract_delta_20260929.md)和[机器注册表](../results/agc_b0_published_semantic_registry_20260929_v1.json)，补充官方显示名、描述、跨团队元数据、源文件哈希与明确未知的权限/时间/面积语义；没有修改 schema_map 或运行时。

83/83 字段均有显示名和单位，但只有 66/83 有官方描述。`compartment/mass.plant` 在 AgriFusion 元数据为 kg、Trigger 为 g，Trigger 的描述为 `Firefly Standing Scale`；注册表保留逐团队定义，并把聚合单位标为冲突未知。`relative_permittivity` 发布单位标签为 percent，但不据此推导基质含水率。63 个未映射字段继续 `kind=unknown`；可用时间、控制器读取时间、区间/累计语义、权限及面积基准仍未确认。八个源文件哈希均与数据 manifest 相符。

检查 `V2UnifiedGreenhouseModel`、`V2Runtime` 与 `V2RuntimeConfig` 后，确认统一模式门面、事件时间戳、执行器、typed flux 与中央 solver 的核心接口已存在；B1 不应另造第二套中央内核。当前仍待系统级验收的是配置拓扑/外边界闭合、全设备耦合、时间和观测隔离、参数与初态证据及自由运行预测。注册表/既有字段覆盖/候选分类定向测试 `4 passed`；未重跑全仓测试。当前快照为 [r74](../results/agc_b0_current_snapshot_20260929_r74.json)，632 个运行/测试/实验 Python 源文件、24/24 数据文件与 manifest 哈希一致；全量 `760 passed` 仍仅对应 r71。B0–B8 总目标仍开放，模型为 `experimental / hold`。

### 2026-09-29 增量：官方 setpoint/VIP 工作簿交叉核对

新增 measurements/setpoints/VIP 三个官方工作簿与六团队 CSV 逐字段 crosswalk。83 字段中 52 个仅在 measurements 工作簿、10 个仅在 setpoints、10 个仅在 VIP，11 个天气字段不在这三类团队工作簿；团队 CSV 与三工作簿字段并集逐队一致，无头字段缺漏。此证据支持把 20 个未映射 setpoint/VIP 字段标为“由对应官方工作簿归类”，但不证明 Priva 写权限、具体 VIP 控制含义或时间/区间语义；仍不改 `schema_map`。

候选语义审计 v2 已将 10 个 setpoint 和 10 个 VIP 分类依据从名称后缀提升为官方工作簿独有类别成员关系；authority/available-time 仍明确未知，未修改运行时 schema。见[增量审计报告](agc_b0_semantics_b1_contract_delta_20260929.md)、[工作簿交叉核对 JSON](../results/agc_b0_official_workbook_field_crosswalk_20260929_v1.json)和[候选语义 v2 JSON](../results/agc_b0_unmapped_field_candidate_semantics_audit_20260929_v2.json)。定向回归 `6 passed in 1.16s`；数据源未改。当前快照更新至 r76；全量测试仍未重跑。

日期：2026-09-28  
结论：B0 基线已刷新；B0 证据治理仍部分开放。B1 中央通量内核与 V2 统一运行入口已存在，系统级拓扑/通量/预测验收仍开放。`model_status=experimental`，`promotion_status=hold`。

## 本轮完成与证据

- 生成当前工作区清单 [`agc_b0_current_snapshot_20260928_r5.json`](../results/agc_b0_current_snapshot_20260928_r5.json)：590 个运行/测试源文件已哈希；24 个发布数据文件与既有 `docs/data_manifest.json` 全部匹配；官方 2024-06-14 与 2024-06-28 文档哈希与此前审计相同；全仓测试记录为 705 passed、652.40 秒。此清单是 2026-09-28 当前快照，不改写 2026-09-17 冻结的 V1 基线；r1–r4 为较早的同日快照，保留作时间序列，不覆盖。
- 本轮追加工作区清单 [`agc_b0_current_snapshot_20260928_r6.json`](../results/agc_b0_current_snapshot_20260928_r6.json)：591 个运行/测试源文件已哈希；24 个发布数据文件哈希仍全部匹配；全仓测试为 707 passed、672.83 秒。r6 是当前工作区快照，不覆盖 r5 或冻结 V1 基线。
- 纳入本轮体积语义审计脚本后的快照为 [`agc_b0_current_snapshot_20260928_r7.json`](../results/agc_b0_current_snapshot_20260928_r7.json)：592 个运行/测试源文件已哈希；24 个数据文件哈希匹配。全仓 `707 passed` 是本轮核心代码变更后的完整回归；新增体积语义审计另外对六团队构造运行并通过，最近一次闭合/拓扑定向测试 `20 passed`。
- 修正残差摘要的单位混合问题后生成 [`agc_b0_current_snapshot_20260928_r8.json`](../results/agc_b0_current_snapshot_20260928_r8.json)：592 个运行/测试源文件哈希、24 个数据哈希匹配；报告和脚本现在分别报告干空气、水汽及 CO₂残差，不再把不同单位压成一个“最大值”。
- 加入单区间热流闭合审计脚本后生成 [`agc_b0_current_snapshot_20260928_r9.json`](../results/agc_b0_current_snapshot_20260928_r9.json)：593 个运行/测试源文件已哈希；24 个发布数据哈希匹配。核心代码全仓回归仍为 707 passed；本轮新增的单区间热审计脚本和相关定向测试另行执行。
- 将热流审计扩展到六团队并完成脚本重构后，生成当前快照 [`agc_b0_current_snapshot_20260928_r10.json`](../results/agc_b0_current_snapshot_20260928_r10.json)：593 个运行/测试源文件已哈希；24 个发布数据文件哈希全部匹配。核心代码全仓回归为此前的 707 passed；本轮定向测试为 105 passed，六团队热账本审计通过。r10 是当前文件哈希快照，不覆盖冻结 V1 基线或此前快照。
- 新增可复跑的幕上空气全日步长敏感性诊断脚本及单元测试后，快照[`agc_b0_current_snapshot_20260928_r12.json`](../results/agc_b0_current_snapshot_20260928_r12.json)记录 595 个运行/测试源文件，24 个发布数据文件哈希匹配。该脚本将当前 10/20 秒全日筛查中未通过的两队单独比较，并把峰值时间关联到天气、实测执行器与幕间通量；相关四项定向测试通过。
- 纳入 2.5/5 秒全日诊断结果及阶段报告后刷新当前快照[`agc_b0_current_snapshot_20260928_r13.json`](../results/agc_b0_current_snapshot_20260928_r13.json)：595 个运行/测试源文件已哈希，24 个发布数据哈希匹配。最新 B1 定向测试 `4 passed`；完整核心回归 `707 passed` 是此前运行，不声称本轮重新执行。
- 将全日步长敏感性脚本扩展为支持显式团队子集并增加选择校验后，生成快照[`agc_b0_current_snapshot_20260928_r14.json`](../results/agc_b0_current_snapshot_20260928_r14.json)：595 个运行/测试源文件哈希、24 个发布数据哈希均确认。随后四支其余团队的 2.5/5 秒全日审计全部完成并通过；汇总产物和最新快照见下文。
- 新增六队 2.5/5 秒全日步长合并审计[`B1 六团队多节点收敛汇总 r1`](agc_b1_full_day_multiteam_convergence_20260928_r1.md)，机器结果[`JSON`](../results/agc_b1_full_day_multiteam_convergence_20260928_r1.json)。六队各自 288 个五分钟区间均完成；所有队的热节点、室内/幕上水汽、CO₂及通量守恒差异均在原预注册数值容差内。全队最大热节点差 `0.02558 °C`（Ideas/top_air），最大室内/幕上水汽比差 `3.43e-6`/`1.29e-6`，最大 CO₂差 `0.123 ppm`，最大通量残差 `1.29e-9`。该结果只证明选定回放情景下的候选轨迹数值步长一致性，不证明隐藏状态为真实、AGC 参数已校准或自由运行预测有效。
- 纳入合并脚本和测试后刷新当前快照[`agc_b0_current_snapshot_20260928_r15.json`](../results/agc_b0_current_snapshot_20260928_r15.json)：597 个运行/测试源文件已哈希，24 个发布数据文件哈希仍与清单全部匹配；本轮 B1 步长审计及汇总定向测试 `7 passed`。全仓 `707 passed` 为此前完整回归，不表示本轮重跑全套。
- 两版文档的设备和控制通道复核沿用原有视觉页审记录，并重新提取主文档第 6–7、14、16–17 页文字核实设备/传感器/接口边界。主文档确认屋顶迎风/背风两组窗、栽培台下加热管、通过湿度亏缺间接控制的脉冲雾化、阀控 CO₂、两层顶部幕和相邻隔间联动侧幕；第 16–17 页明确团队可写的是 setpoint，VIP 为只读回读，且记录通常滞后 5–10 分钟、偶尔可达 20–30 分钟。文档描述的延迟不能替代逐条 `available_time`。
- 当前 `schema_map.json` 已把 VIP 官方描述与旧本地解释分开；新快照记录的 schema 哈希与 9 月 17 日冻结清单不同。该差异是既存的冻结后变化，未回写旧哈希，也未据此推断原始数据被改。
- 代码路径复核：独立 `V2Runtime → FluxGenerator → FluxBundle → CentralConservationSolver → PhysicalState` 确实存在。旧 `UnifiedGreenhouseModel` 继续调用 `GreenhouseSimulator.step → update_climate_state`，并以 `V1CompatibilityFacade` 别名明确保留为 V1 对照；新增 `V2UnifiedGreenhouseModel` 仅作为薄路由层，复用既有 `V2ActuatorReplayRunner` 与显式配置的 `V2ClosedLoopRuntime`，覆盖实际执行器回放、控制器行为回放、端到端自由运行、同化运行四种模式，不拥有第二份状态或求解器。定向测试及全仓回归通过，但这只验证接口合同和已有软件行为，不代表过程闭合或预测验证。
- 新增 [`V2 完整温室目标拓扑覆盖审计 r3`](agc_b1_full_topology_coverage_20260928_r3.md) 与机器结果：两个 B7 pilot 配置均结构性包含目标主空气/幕上空气、玻璃、双幕、冠层、地面/土壤和管路热节点；表面水膜仅在显式 film 候选中配置。审计按活动作物模型选择状态包：当前 Vanthoor Chapter 9 profile 所需六个碳水库/温度状态与采收累计量均已初始化；不能要求低阶 biomass 模型的独立 `crop_biomass_kg_m2` 状态。r2 初版审计把两种作物状态表示混为一谈，已标记为 superseded，结论不再引用。节点和状态在场仍不证明容量来源、方程、收敛或预测性能。

- 新增 [`B1 热节点容量来源闭环审计 r1`](agc_b1_thermal_capacity_provenance_20260928_r1.md) 和机器结果。对 base LED 与 surface-film 两个 B7 配置，9 个热节点均有参数来源连接：室内/幕上空气热容量按 `dry_air_mass × air_heat_capacity` 复算，玻璃、冠层、地面、土壤、双幕和管路容量对应组件参数；两种配置均为 9 个 `scenario_assumption`。空气容量不匹配会报告 `invalid`，不会自动调整拓扑值。全部来源仍是情景/先验，不能称为 AGC 测量、校准或可辨识结果；审计不推进状态，也不验证热网络能量闭合。
- 新增 [`B1 有效混合体积与几何空气体积语义审计 r1`](agc_b1_air_volume_semantics_20260928_r1.md) 与六团队机器结果。B7 将 3.0 m³/m² 的有效混合体积用作主空气/幕上空气库存分配总包络，幕上空气体积采用 0.5 m³/m² 情景值；六团队库存拆分分项闭合：干空气最大绝对残差 `4.44e-16 kg/m²`，水汽 `6.94e-18 kg/m²`，CO₂ `0 kg/m²`。AGC 几何注册表记载檐下体积 4.13 m³/m²，而完整几何体积仍为图纸推算值。有效混合体积与实体几何体积不是同一量，数值差异不能直接判错；但把有效体积用于双空气节点分区是额外情景假设，顶部空气几何/状态仍未由数据验证。
- 新增 [`B1 多节点热流与储能闭合审计 r6`](agc_b1_heat_flow_energy_closure_20260928_r6.md) 与机器结果：六团队各一个五分钟区间、每区间 300 个 1 秒子步，合计 1800 子步、96,324 条通量记录、9 个热节点。独立按热通量边 source→target 重算后，最大节点储能率残差 `3.55e-10 W/m²`，最大积分能量残差 `6.95e-09 J/m²`，内部边相消残差为 0，内部净热率与边界净热率最大差 `4.26e-14 W/m²`；无缺失机制 ID、无缺失物理域 ID、无跨组件域冲突。六队均为审计 pass。该证据仅证明这些候选运行的账本、中央更新算术和内部边方向一致，不证明真实边界完整、方程正确或 AGC 参数已验证。r3–r5 为较早审计输出，r6 是当前六团队结果。
- 对当前代码重新进行六队完整日 `10 s`/`20 s` 多节点轨迹比较，报告为 [`B1 当前版本完整日收敛筛查 r1`](agc_b1_multinode_full_day_convergence_20260928_r1.md)，机器结果[`JSON`](../results/agc_b1_multinode_full_day_convergence_20260928_r1.json)：六队、每步长每队 288 个五分钟区间均完成；4/6 队通过原预注册容差。tomatoNuts 与 Ideas 的 `top_air` 最大温度差分别为 `0.14517 °C` 与 `0.14620 °C`，超过 `0.05 °C`；所有队的湿度、CO₂与通量平衡阈值均通过。旧 9 月 19 日全日正性边界失败在当前代码的本次 10/20 秒运行中未复现，但不能仅凭该对照归因于某项修复。该 10/20 秒粗步长筛查不替代 0.5/1 秒短步长全日验收，整体仍开放。
- 跟进两支未通过团队，以当前代码对完整日 `5 s`/`10 s` 步长做时间戳级诊断，报告[`B1 幕上空气步长敏感性 r1`](agc_b1_full_day_top_air_step_sensitivity_20260928_r1.md)，机器结果[`JSON`](../results/agc_b1_full_day_top_air_step_sensitivity_20260928_r1.json)：两队均完成，`top_air` 最大温差降至 tomatoNuts `0.05283 °C`、Ideas `0.05799 °C`，但仍分别高于 `0.05 °C`；其他热节点、水汽、CO₂与通量残差通过。峰值分别发生在 2024-09-03 14:05 UTC 与 10:15 UTC，均为顶部节能幕部分关闭、遮光幕近乎打开时；同一时刻 5/10 秒幕间质量流峰值不同。此共现是数值敏感性线索，不构成因果归因或隐藏幕上温度的观测证据。
- 将步长继续细化到 `2.5 s`/`5 s`，先对 tomatoNuts 和 Ideas 做各自完整 24 小时复跑，报告[`B1 幕上空气步长敏感性 r2`](agc_b1_full_day_top_air_step_sensitivity_20260928_r2.md)，机器结果[`JSON`](../results/agc_b1_full_day_top_air_step_sensitivity_20260928_r2.json)：两队均通过同一预注册阈值；`top_air` 最大差分别为 `0.02185 °C` 和 `0.02558 °C`，相较 10/20 秒与 5/10 秒差异继续下降。随后对另四队完成同一 2.5/5 秒全日比较并由六队汇总审计确认；该证据仍不是隐藏状态物理正确或预测有效的证明。

## 当前实现—目标边界差距

| 边界 | 已有接口或代码 | 仍未闭合的关键点 | 批次 |
|---|---|---|---|
| 官方语义与证据 | `schema_map.json`、P0 确认矩阵、数据/文档哈希清单、版本冲突审计 | 3 类文档差异仍待用户裁决；63 个已发布但未映射字段的语义/权限/时间/面积基准仍不能视为正式闭合；逐记录可用时间缺失 | B0 |
| V1/V2 状态所有权 | V1 `UnifiedGreenhouseModel`/`V1CompatibilityFacade`；独立 V2 `PhysicalState`、`FluxBundle`、中央 solver、版本化 snapshot、四模式 runner 与 `V2UnifiedGreenhouseModel`；当前 705 项软件测试通过 | V2 统一入口不替换 V1 facade，二者均保留；通量账本/跨组件闭合及预测验证仍开放 | B0/B1/B7 |
| 控制链 | setpoint/VIP/回读类型、`ControlIntent`、surrogate、仲裁和执行器接口 | 官方只确认团队写 setpoint 与 VIP 只读；Priva 内部比例带/联锁未知；完整命令发送/接收/逐条可用时间链不可用 | B0/B4 |
| 屋顶窗/空气交换 | 独立迎风/背风状态、执行器候选、共享热/水汽/CO₂通风流候选 | 有效面积、窗高、流量系数、压力系数、防虫网压降、泄漏未识别；现场独立命令链未验证 | B2/B5/B7 |
| 加热/管路 | 混水后实测管温接口、等效管路热节点/散热候选 | 无完整流量、供回水和几何；供热请求、管水储能与表面/空气受热的端到端唯一能量来源仍须组合审计 | B2/B3 |
| 双幕/表面/多节点 | 完整目标热/空气节点覆盖合同；当前 B7 pilot 节点和 Vanthoor crop 状态包通过结构审计；film 水状态有可选候选 | 隐藏表面状态不可观测；容量/几何来源及完整辐射/对流/传导/水膜/空气流逐节点闭合、收敛仍开放 | B3 |
| 雾化、CO₂、灌溉/根区 | 候选执行器、资源转换与根区组件分别存在 | 雾化实际输出未知；CO₂累计开阀分钟不是质量流；灌溉/排液文档冲突及根区水力参数未决。不能从环境残差反推隐含动作 | B0/B2/B3/B5 |
| 传感器/估计 | `ObservationQueue`、传感器响应、延迟重传播与 EKF/UKF 候选 | 正式逐条可用时间、传感器位置/响应校准、滤波修正账本全链条尚未达到验证门槛；不得让 controller 读隐藏真值 | B6 |

更完整的设备矩阵、所有权规则、参数要求和 B1 文件级合同见 [`agc_b0_full_target_gap_and_b1_next_slice_20260919.md`](agc_b0_full_target_gap_and_b1_next_slice_20260919.md)；本报告是日期增量，不替换该审计。

## 本轮接口决定与剩余切片

本轮不新增第二个中央求解器或状态所有者。双轨高层入口已落地，完整玻璃温室目标节点合同也已可机器审计；复用既有 `ControlVolumeTopology`，不向模型注入参数。审计按实际活动作物模型检查状态包，两个 B7 pilot profile 的热/空气拓扑及 Vanthoor Chapter 9 状态包结构完整；热容量审计已将 9 个节点逐一连接到参数或空气库存×cp派生式，所有值仍保留情景证据等级。全仓测试 `707 passed in 672.83s`（此前核心代码回归）；本轮定向测试 `105 passed`；六团队、1800 子步的热流闭合算术审计通过。剩余验收优先级：

1. 各热节点容量已有来源连接和空气节点复算；六团队各一个首个合格区间的节点能量账本算术均闭合。有效混合体积仍被用作两区库存分割包络。下一步要扩展到多动作、不同步长/拆分恢复，并审计边界能量完整性；随后明确虚拟有效体积分区是否可保留，或需有上下层几何/观测依据后改成物理分区。Vanthoor Chapter 9 初始状态仍是 pinned literature prior，不是 AGC 校准。
2. 对每个组件显式登记读状态、实际执行器字段、输出通量类别、source/target 节点、唯一机制 ID 和参数证据；对同一物理过程重复所有权做运行前拒绝。
3. 运行前闭合检查至少覆盖拓扑/库存/容量、活动参数来源、组件依赖和通量域；unknown 只能留在审计记录，不能变成数值输入。
4. 先用手算案例、单设备扰动和 checkpoint 拆分恢复验收接口，再运行跨组件合成矩阵；严格区分软件合同通过、数值稳定、AGC 预测验证三种状态。
5. 保持 V1 baseline 独立重跑；V2 默认/候选路径选择与所有候选参数保持显式，不因本轮稳定性测试或软件回归而默认启用。

## 未解决事项

- `20240614_2` 与 `20240628` 间的灌溉计量用语、排液单位/分母和 Table 4 控制通道冲突依旧待裁决。
- 正式 `available_time`、完整 AGC 命令链、窗/管/幕/冠层参数和部分设备实际输出仍缺失。
- 多节点热过程的步长证据是配置/步长范围限定的：六队 `10 s`/`20 s` 完整日筛查中两队 `top_air` 温差超过 0.05 °C；后续六队 `2.5 s`/`5 s` 全日同输入比较均通过原有轨迹阈值。后者支持所测配置与实测天气/执行器回放下的步长一致性，但不等于任意配置的全局收敛证明；合成案例既定 0.001 °C 门槛及 105 组幕间压力测试是不同证据范围，仍需单独报告，不能混为一个已关闭的 B1/B3 门槛。
- 该状态复核、707 项此前全仓测试、本轮 105 项定向测试及六团队账本算术审计，都不构成自由运行预测、控制器辨识、AGC 校准或模型晋级证据。

## 2026-09-28 B0/B1 下一切片设计增量

新增 [`B0 刷新审计与 B1 剩余接口切片`](agc_b0_b1_next_slice_design_20260928.md) 和机器可读矩阵[`JSON`](../results/agc_b0_b1_next_slice_design_20260928.json)。本次审查确认 V2 中央守恒路径和目标节点接口已经存在，因此不再新建第二求解器；下一切片定位为候选配置 fail-closed 闭合、可手算多类别通量网络、事件分段/快照恢复等价和多动作固定步长验收。本轮定向回归 `76 passed`，reference KB `VERIFY OK`。本结论仅是当前接口/差距审计；B0 语义仍部分开放，B1 组合验收、物理边界完整性及自由运行预测均未关闭。

## 2026-09-28 B1-A fail-closed 候选配置门禁实施

新增 opt-in `require_candidate_closure`，补充 `FluxGeneratorBinding.required_geometry_fields`，并修正 composite manifest 缺失/为空时的 fail-open 行为及 context-only 组件的域状态误报。五个实际 B7 pilot 配置（base LED、灌溉、雾化、surface-film、pipe-condensation）均通过结构合同门禁；五个 closure report 仍为 `review_required`，因为残余 unknown/情景证据不能被消去或冒称已验证。此审计不推进物理状态。

新增 [候选配置闭合门禁报告 r3](agc_b0_b3_candidate_runtime_closure_gate_20260928_r3.md) 和 [JSON](../results/agc_b0_b3_candidate_runtime_closure_gate_20260928_r3.json)。必需但缺值/无来源的几何输入和无效 composite component manifest 会在 flux generator 运行前被拒绝。V1 默认和旧 `report_only` 默认未改变。

全仓回归本轮 `716 passed in 629.29s`；B1 closure/composition/runtime 初始状态定向回归 `58 passed`。刷新快照 [`agc_b0_current_snapshot_20260928_r17.json`](../results/agc_b0_current_snapshot_20260928_r17.json)：598 个运行/测试/实验源文件已哈希，24 个发布数据哈希匹配。B0 语义冲突、B1 手算组合网络、分段/快照等价、多动作跨配置收敛与 B7 预测验收仍开放；模型保持 `experimental/hold`。

本轮继续完成 B1-B 组合合同测试：此前原子覆盖存在，但没有一个手算测试把双区空气交换、外部 gross 换气、显热、水汽、CO₂与一次凝结共同送入中央求解器并做通量顺序置换。本轮新增集成式合成网络测试；`tests/test_v2_conservation_kernel.py`、`tests/test_v2_multinode_thermal_flux.py`、`tests/test_v2_shared_ventilation_flux.py` 定向回归为 `92 passed in 1.03s`。新增快照 [`agc_b0_current_snapshot_20260928_r18.json`](../results/agc_b0_current_snapshot_20260928_r18.json) 保留 598 个源文件条目并刷新该测试文件哈希，24 个数据文件哈希仍与既有数据清单一致。该测试关闭的是一个软件合同切片，不代表边界完整性、AGC 参数或预测性能通过；V1 默认和晋级状态未变。

随后补强 B1-C 分段/恢复验收：连续运行、直接两段续跑、JSON 快照恢复三条路径现对比逐子步通量账本、事件队列、限速窗的实际状态、控制器与随机状态、观测队列、传感器响应记忆和资源累计。六个相关测试模块 `125 passed in 1.12s`。合成切分在事件边界，且三条路径得到相同子步序列；本结果不覆盖任意非对齐切分的显式积分差异。最新快照 [`agc_b0_current_snapshot_20260928_r19.json`](../results/agc_b0_current_snapshot_20260928_r19.json) 保留 598 个源文件条目、24 个数据哈希，并刷新恢复测试文件哈希。B1其余更大规模多配置/团队验收、B0未决语义及 B2–B8仍未完成；模型维持 `experimental/hold`。

B1-D 继续对 10 s / 20 s 粗步长筛查中超限的 tomatoNuts 与 Ideas 做完整 24 小时 5 s / 10 s 对照。审计入口支持团队子集且保留六队全量既有合同；相关审计测试 `5 passed`。两队四条轨迹均完成 288 个五分钟区间，但 `top_air` 峰值差分别为 0.05283°C（14:05 UTC）和 0.05799°C（10:15 UTC），仍略超登记 0.05°C；湿度、CO₂、通量残差均通过。峰值区间屋顶通风峰值几乎不变、幕间空气交换峰值随步长变化更多，只作为后续诊断线索。原失败 r1 和带峰值上下文的 r2 均保留，见[报告](agc_b1_multinode_full_day_targeted_5s_10s_20260928_r2.md)及[JSON](../results/agc_b1_multinode_full_day_targeted_5s_10s_20260928_r2.json)。r20 快照记录 600 个运行/测试/实验源文件、24 个未变数据哈希；5秒仅作为已测回放范围内候选步长，B1-D 动作事件矩阵和跨条件验证仍开放，模型仍为 `experimental/hold`。

在完整候选组合中新增 300 s 同步停机/复位事件，检查共享通风、多节点热过程、作物、LED、管路加热、CO₂和灌溉组合下，事件在分段边界进入 JSON 快照并于恢复后应用；连续、恢复、组件顺序置换三条路径逐字段一致。该测试还确认切分前存在加热/CO₂通量并累计灌溉剂量，切分后加热阀与 CO₂请求归零。由此发现并修复只读映射在 `PhysicalCommand.to_dict()` 中被 `dataclasses.asdict` 深拷贝时的序列化异常，现由该合同显式构造普通 `values/units` 字典。定向回归 `119 passed`，随后本轮全仓测试 `721 passed in 722.26 s`；快照 [`r21`](../results/agc_b0_current_snapshot_20260928_r21.json) 更新三个被改源码/测试文件哈希，24 个发布数据文件哈希仍与清单相符。该结果关闭的是一个软件事件边界合同切片，不代表所有动作类型覆盖、热物理闭合、AGC 参数辨识或自由运行预测通过。B1-D 的 5 s/10 s 两队对照仍超出 `top_air` 预登记容差，模型仍保持 `experimental/hold`，V1 默认路径不变。

## 2026-09-28 B2/B4 候选执行器命令所有权门禁

代码审查发现，B7 pilot 的专用 actuator stepper 会处理已知屋顶窗、双幕、LED、加热、CO₂及灌溉命令，但没有拒绝 `applied.values` 中其余未知字段；这与通用 `CompositeActuatorStepper` 的未注册命令 fail-closed 语义不一致，存在命令被接收但未产生执行器状态的静默丢失风险。现为 pilot 显式登记该 stepper 接管的八种命令字段，并在任何状态推进前拒绝未知字段；配置指纹载荷同时公开所有权清单。随后审查发现雾化步进器虽有拒绝逻辑，但原测试只覆盖错误命令来源、未覆盖无关设备字段；现补充无所有者字段拒绝测试。八类实际候选 actuator stepper（窗、幕、LED、加热、CO₂、灌溉、雾化情景及 B7 pilot）相关测试 `36 passed`；全仓回归 `722 passed in 687.09 s` 是本次运行时实现后的完整套件，之后只新增了测试断言、未改运行时代码。快照 [`r23`](../results/agc_b0_current_snapshot_20260928_r23.json) 保留 600 个源文件条目，刷新三处源码/测试哈希，24 个发布数据哈希无变化。Reference KB verifier 通过。这些结果仅加固本地候选接口合同：不代表 AGC 实际命令发送/回读链已取得，也不将配置级雾化情景提升为现场观测；模型保持 `experimental/hold`。

## 2026-09-28 B1 两队全日步长进一步细化

针对 tomatoNuts 和 Ideas 在 5 s / 10 s 全日复核中未通过的 `top_air` 温差门槛，再运行 1.25 s / 2.5 s 完整 24 小时实测天气与执行器输出回放。两队 288/288 区间均完成；最大节点温差为 0.009913 °C 和 0.012003 °C，室内/幕上水汽比差、CO₂差与通量残差也全部低于原登记阈值。相较同队 2.5 s / 5 s 的 0.02185 °C、0.02558 °C，差值约减半，支持步长继续细化时数值轨迹差收敛的判断。详见[完整报告](agc_b1_multinode_full_day_targeted_1p25s_2p5s_20260928_r1.md)和[机器结果](../results/agc_b1_multinode_full_day_targeted_1p25s_2p5s_20260928_r1.json)。该证据仅适用于两队、该候选配置和实测边界回放；不是连续真解误差界、隐藏状态验证或自由运行预测验收。六团队更低步长和更多候选组件/天气情景的全量收敛仍开放，模型仍为 `experimental/hold`。

为覆盖六团队的同一细步长范围，将上述审计入口扩展为可指定团队子集；命令行帮助通过检查。剩余 mugrow、agrifusion、reference、trigger 四队的 1.25 s / 2.5 s 全日实测天气/执行器回放已启动，进程仍活跃，最终汇总 JSON 尚未生成，因此本快照不对四队结果作通过/失败判断。可复跑入口仍为 [`audit_b1_multinode_full_day_targeted_1p25s_2p5s.py`](../../experiments/audit_b1_multinode_full_day_targeted_1p25s_2p5s.py)，本次运行参数为四队全日及 1.25/2.5 s；当前文件/数据哈希状态见快照 [`r25`](../results/agc_b0_current_snapshot_20260928_r25.json)。

之后的只读复核确认，`docs/data_manifest.json` 中 24/24 个发布数据文件 SHA-256 仍匹配。新增当前快照 [`r26`](../results/agc_b0_current_snapshot_20260928_r26.json) 对 601 个源文件和 24 个数据文件重新取证；快照中的全仓 `722 passed` 明确标为此前完整回归结果，并非本轮重跑。取证时四队计算进程仍活跃，四队结果继续记为未知；B0/B1 其余门槛和 B2–B8 仍开放，模型维持 `experimental/hold`。

本轮再次执行 V2 runtime/snapshot 与中央守恒内核定向回归，`tests/test_v2_runtime_and_snapshot.py` 和 `tests/test_v2_conservation_kernel.py` 共 `57 passed in 0.50 s`。快照 [`r27`](../results/agc_b0_current_snapshot_20260928_r27.json) 记录该精确结果及 24/24 数据哈希匹配；此前全仓 `722 passed` 仍标为未在本轮重跑。四队细步长全日作业仍运行中，尚无四队 JSON；因此该定向通过只加强 B1 软件合同证据，不替代六队全日步长、热质物理验证或 B0/B2–B8 未决验收。

继续复核 B1 候选组合/快照恢复、多节点时间步及 P1 集成时间步测试：`tests/test_v2_b1_candidate_composition_checkpoint.py`、`tests/test_v2_b1_multinode_timestep.py`、`tests/test_v2_p1_integrated_timestep.py` 共 `5 passed in 39.81 s`。快照 [`r28`](../results/agc_b0_current_snapshot_20260928_r28.json) 记录了两组本轮定向测试、此前全仓回归的时间边界及 24/24 数据哈希匹配。该结果进一步支持 B1 的组合续跑与步长软件合同；四队 1.25/2.5 s 全日作业仍活跃且输出未知，B0 语义/几何、B2–B8 外部证据和预测门槛仍未关闭。

另外复核 B8 当前状态/权威状态门禁、约束预测控制合同、运行时门禁一致性及 readiness gate：六个相关测试模块共 `10 passed in 0.35 s`。快照 [`r29`](../results/agc_b0_current_snapshot_20260928_r29.json) 记录该结果和数据哈希；这是“预测验收未通过时控制器保持 fail-closed”的软件合同证据，不是控制器已适合 AGC 部署的证据。四队 B1 作业尚未产出结果，B7 联合预测门槛仍未通过，故 B8 operational evaluation 继续开放。

随后复核 V1 独立管线和 V2/V1 兼容适配器，`tests/test_v1_pipeline.py` 与 `tests/test_v2_config_and_v1_adapter.py` 共 `9 passed in 0.75 s`。快照 [`r30`](../results/agc_b0_current_snapshot_20260928_r30.json) 记录该结果及 24/24 数据哈希。此测试确认被测 V1 入口仍可运行、V2 适配合同成立；并不等于历史 V1 轨迹逐字段全量复现，亦不关闭六队 V1 冻结基线重跑门槛。

本轮还复核 B2 屋顶窗、幕、管路加热、LED、CO₂、雾化、灌溉、组合执行器步进器及共享通风流测试，九个测试模块共 `43 passed in 0.52 s`。快照 [`r31`](../results/agc_b0_current_snapshot_20260928_r31.json) 记录该结果和 24/24 数据哈希。该证据覆盖候选模块/通量合同，不是现场设备命令—回读辨识，也不能填补 CO₂剂量、雾化实际输出、灌溉计量及侧幕权限等 B0/B2 证据缺口。

本轮还对 B6 的 EKF、UKF、延迟观测重传播、延迟情景、观测质量、可用时间边界及隐藏状态可观测性模块做定向回归：`21 passed in 0.45 s`。结果记录于快照 [`r32`](../results/agc_b0_current_snapshot_20260928_r32.json)。这验证研究代码的延迟/边界合同，不代表 AGC 逐记录 `available_time` 已知，也不证明玻璃、幕、冠层、地面或根区隐藏状态可观测；滤波性能不得替代自由运行预测验收。

本轮对 B7 自由运行、天气情景、日历时距、时间/隔间留出、天气预报边界、执行器/传感器故障及联合不确定性相关 19 个测试模块进行回归，`40 passed in 183.03 s`。快照 [`r33`](../results/agc_b0_current_snapshot_20260928_r33.json) 已记录该结果和 24/24 数据哈希。此结果验证运行模式与门禁代码合同，不证明 B7 对六团队的自由运行预测性能通过；原始 2026-09-19 联合留出门禁仍未通过，且它不是本轮新跑的留出评估。四队 B1 细步长作业仍活跃，结果未知。

本轮补做 B5 参数不确定性披露、参数可辨识性、先验包络、空气输运时滞/相关性与失效关闭门禁测试，`9 passed in 0.44 s`。具体测试确认当前数据不足以识别管路相关参数、不按残差排名挑选系数，且 B5 正式候选门禁的 180 项失败仍阻止 B8 晋级。结果记录于快照 [`r34`](../results/agc_b0_current_snapshot_20260928_r34.json)。这是防止过拟合/错误晋级的合同证据，不是参数已校准或后验已识别的证据。

继续复核 B3 多节点热湿、冠层蒸腾、根区/作物闭合、管路凝结边界和跨条件情景，13 个测试模块 `74 passed in 131.98 s`。快照 [`r35`](../results/agc_b0_current_snapshot_20260928_r35.json) 记录结果和数据哈希。该回归证明候选模块合同/既有审计可复现，不证明隐藏玻璃/幕/冠层状态可观测或网络已通过 AGC 现场验证；参数仍含先验/情景。四队 B1 细步长全日运行仍活跃且未产出结果。

本轮复核 B4 ClimateComputerSurrogate、AGC shadow-controller replay、闭环权限/约束、setpoint 采样和命令—执行器链审计五个模块，`39 passed in 11.65 s`。快照 [`r36`](../results/agc_b0_current_snapshot_20260928_r36.json) 记录精确回归及数据哈希。此结果只确认规则代理与本地权限/回放合同，不复原 Priva 内部算法，也不填补 AGC 原始命令发送、应用和实际设备回读覆盖缺口；跨独立留出时段的命令响应验证仍开放。

回到 B0 复核发布字段覆盖、未映射字段候选语义、文档冲突、官方几何证据及灌溉参数溯源六个测试模块，`7 passed in 0.42 s`。快照 [`r37`](../results/agc_b0_current_snapshot_20260928_r37.json) 记录结果和数据哈希。通过表示审计保留了 unknown/candidate 与版本冲突边界，不表示未映射字段已获得官方确认；三项用户/官方语义待确认、有效窗几何与设备计量缺口仍阻止 B0 关闭。

继续核对 B0 运行参数来源、灌溉参数溯源、通用数据 provenance 和热先验情景注册四个测试模块，`8 passed in 3.43 s`。快照 [`r38`](../results/agc_b0_current_snapshot_20260928_r38.json) 记录结果和 24/24 发布数据哈希；这确认注册/溯源合同可运行，不表示所有参数都已获得 AGC 观测或可辨识范围。三项字段语义和有效几何缺口继续开放；已请求用户补充 CO₂剂量、灌溉时长与排液量的官方元数据/确认，但在收到前不作语义裁决。

重新以当前工作树计算 V1 默认观测输出回放，并与冻结结果逐字段比较：六团队、42 个冻结字段均完全一致（`audit_pass=true`、无差异）；`tests/test_b1_v1_default_replay_current_audit.py` 为 `1 passed`。审计只读运行，没有覆盖或重写历史基线/审计文件。此结果确认当前 V1 回放兼容，不证明 V2 等价、命令驱动反事实有效或自由运行预测通过；`model_status=experimental`、`promotion_status=hold` 维持不变。四队 B1 多节点细步长全日任务仍在运行，本轮尚无新结果。

另对当前 B1 中央守恒求解器、运行时/快照恢复、多节点热通量及集成子步路径执行定向回归：`108 passed in 5.39 s`（4 个测试模块）。此结果支持当前代码的求解器合同、快照和通量路径测试；它不替代全日步长敏感性结果、真实温室验证或完整多场景长时稳定性验收。四队 `1.25 s / 2.5 s` 全日任务在该回归后仍存活，CPU 时间继续增加，结果文件未生成。

为避免把“六队均完成”误读成预测达标，重新汇总既有 B7 全六队 24 小时自由运行筛查[`机器结果`](../results/agc_v2_b7_all_six_team_free_run_screen_20260918_r1.json)。该结果是每队单一预测起点、六队等权汇总；输入使用未来逐时实测天气（完美天气条件情景）、历史 setpoint 行值及空气温度先验初始化管温，未来执行器由候选控制/执行器动态产生，未做留出段拟合，但分割在看过全季数据后冻结，故不是 untouched test，也不能代表实际可用的天气/setpoint 预报。相对 cutoff 持久性基线，候选 5 分钟温度 MAE/RMSE 为 `2.341/2.945 °C`，基线 `0.167/0.238 °C`；RH 为 `5.365/6.085` 对 `0.483/0.677` 个百分点；CO₂为 `127.446/176.629` 对 `10.333/11.547 ppm`；PAR 为 `73.962/109.885` 对 `5.000/5.292 μmol·m⁻²·s⁻¹`。24 小时端点上，候选温度 MAE 优于持久性（`1.568` 对 `3.033 °C`），但 RH 与 CO₂更差（`26.867` 对 `13.667` 个百分点；`205.106` 对 `126.667 ppm`），PAR MAE 较好（`77.704` 对 `94.333 μmol·m⁻²·s⁻¹`）。这是单起点条件筛查，不是多起点分布或独立泛化证明；它显示多变量性能并不一致，不能因温度或长时单项改善而晋级。B7 预测门槛仍未通过，模型维持 `experimental/hold`。

补齐四队 `1.25/2.5 s` 全日运行后，新增[`六团队合并机器审计`](../results/agc_b1_multinode_full_day_1p25s_2p5s_six_team_20260928_r1.json)、[`可读报告`](agc_b1_multinode_full_day_1p25s_2p5s_six_team_20260928_r1.md)及可复跑合并入口[`脚本`](../../experiments/combine_b1_multinode_targeted_step_pair.py)。两个分批原始审计的团队集合互不重叠，且运行模式、起点、间隔数、候选情景、步长和容差完全相同；六队各 288 个区间、两种步长全部完成并满足注册阈值。全队最大节点温差 `0.01200 °C`（Ideas），最大室内水汽比差 `1.72e-6`，幕上水汽比差 `6.64e-7`，CO₂差 `0.0612 ppm`，最大通量平衡残差 `2.32e-9`。合并器记录两份来源文件 SHA-256，并对缺队、重复队和配置不一致 fail-closed；其 4 项单元测试通过。该结果支持六队指定历史回放下固定步长轨迹一致性，不证明隐藏状态真实、模型参数正确、边界物理完整或自由运行预测能力；仍为 `experimental/hold`。本次更新快照为 [`r39`](../results/agc_b0_current_snapshot_20260928_r39.json)，含新增合并程序/测试源哈希及数据清单复核。

针对 B7 近时预测残差，新增[`六队首区间逐秒热湿账本筛查`](../results/agc_b7_first_interval_residual_mechanisms_20260928_r1.json)与[`可读报告`](agc_b7_first_interval_residual_mechanisms_20260928_r1.md)，并用当前代码按同一回顾性切分逐队重放 300 个 1 秒子步；数据 CSV SHA-256 与原六队筛查一致，最大报告能量残差均小于 `2.7e-9`。六队首个五分钟候选 CO₂误差全为负（约 `−5` 至 `−333 ppm`），PAR 五队偏低；温度五队偏低、一队偏高，方向并非完全一致。候选账本显示玻璃外侧对流积分损失约 `13.1–20.3 kJ/m²`；共享通风外流在 Ideas/Mugrow/Trigger 约 `27.9–31.2 kJ/m²`，在另外三队约 `1.2–6.6 kJ/m²`。这是模型自己的先验/情景边界通量，不是现场实测热损失，不能从共现直接推断因果。示例 AgriFusion 该时段室外/室内温度为 `14.6/21.5°C`，候选空气平均净热通量 `−12.52 W/m²`，首区间温度预测误差 `−1.08°C`，守恒账本闭合；这证明候选方程按给定通量更新，不证明先验通量正确。另该行发布的加热管温度字段为 `0.0°C`，本筛查按预注册策略将隐藏管节点初始化为室温；0 值能否代表真实测量仍属字段语义问题，不能当作已验证的加热边界。该筛查没有拟合或改模型，目的只是把需进一步检查的共享通风、玻璃边界、PAR分配和传感器/字段语义列为候选误差路径；`model_status=experimental`、`promotion_status=hold` 不变。

B7 首区间审计脚本和上述 `1 passed` 回归纳入当前哈希快照[`r40`](../results/agc_b0_current_snapshot_20260928_r40.json)：605 个运行/测试/实验源文件条目已哈希，24/24 发布数据哈希与既有清单匹配。此快照不重写冻结的 V1 基线。

进一步按 Greenhouses-Library 的 typed flow 边界思想和 GreenLight 的方程溯源边界审查共享通风路径（没有复制上游实现；两上游卡片仍为 `candidate`）。本地事实：`SharedAirflowFluxGenerator` 计算一次 `mass_flow`，以相同 `ventilation.shared_airflow.exchange` mechanism ID 输出两向干空气输运、显热、水汽和 CO₂通量；单元测试直接断言各通量使用同一空气质量流和来源 ID（共享通风与自由运行相关回归 `16 passed`，另 `6 passed` 覆盖当前 B7 pilot 账本路径）。AGC 可见的窗位、温湿度、CO₂及天气不足以直接测得该质量流，当前有效窗面积/压力和流量系数仍是工程情景。为把这一点落到逐队残差审查，B7 首区间账本扩展并生成 r2 [`机器结果`](../results/agc_b7_first_interval_residual_mechanisms_20260928_r2.json) 与 [`报告`](agc_b7_first_interval_residual_mechanisms_20260928_r2.md)，r2 补报同一共享流在水汽/CO₂的有符号积分，并保留 r1 作为未含物种账本的历史版本。六队首五分钟内 outdoor-to-indoor gross dry-air exchange 约 `0.131–9.968 kg/m²`，模型通风 CO₂净流入均为负（约 `−7.56e-5` 至 `−1.91e-3 kg/m²`）；通风水汽净流入也均为负。此共变使共享通风参数成为需要优先做先验范围敏感性测试的候选误差源，但温度/RH残差方向并非六队一致，玻璃边界、作物蒸腾、辐射分配、观测时序和执行器情景同时作用，因此不能据此单独归因或按拟合误差选择系数。建议的下一个本地实验是冻结参数注册范围与六队起点，对共享通风范围作单参数/联合敏感性扫描，记录热、水、CO₂的联动，而非只看温度。候选状态仍为 `experimental/hold`。本轮账本/测试代码已纳入[`r42`](../results/agc_b0_current_snapshot_20260928_r42.json)；冻结 V1 与原始数据均未改。

## 2026-09-28 共享通风参数轴敏感性

新增可复跑脚本[`run_v2_agc_shared_airflow_parameter_axis_sensitivity.py`](../../experiments/run_v2_agc_shared_airflow_parameter_axis_sensitivity.py)、六团队 24 小时机器结果[`JSON`](../results/agc_v2_shared_airflow_parameter_axis_sensitivity_20260928.json)及[`报告`](../results/agc_v2_shared_airflow_parameter_axis_sensitivity_20260928.md)。按单参数轴运行 8 个情景：有效窗面积分析者压力乘数 ×0.5/×1/×2、注册候选有效空气体积 3.0/4.13 m³·m⁻²、本地工程空气比热 900/1005/1200 J·kg⁻¹·K⁻¹；六队均完成每情景 288 个五分钟区间。三类通量按同一空气质量流生成；最大中央守恒残差约 `4.58e-12`。定向共享通风测试 `6 passed`，参考知识库验证 `VERIFY OK`。

参数范围审计结果仍然重要：有效窗面积没有 AGC 先验范围，因此 ×0.5–×2 只能称分析者压力情景；3.0/4.13 是候选有效体积情景，不是实测通风体积；比热范围是工程先验，不是 AGC 校准值。全量回放显示，在此“仅通风、固定室外 CO₂为 420 ppm”的组件试验里，比热轴改变累计显热，但温度轨迹几乎完全重合，这是因为通风热容量在热通量与空气节点容量中相消；因此此设置不能用来衡量比热对完整温室热惯性的作用。六队末端 CO₂均趋于 420 ppm 是固定边界下的结构结果，不是观测吻合证据。面积轴对平均空气流响应最大，但不能反推真实面积；遗漏玻璃、加热、幕、辐射、作物、雾化和 CO₂施放使温湿/CO₂残差仍不可归因。扫描为实测执行器条件回放，不是自由运行预测或校准，模型仍 `experimental/hold`。

新增源文件及实验状态纳入当前工作区快照[`r43`](../results/agc_b0_current_snapshot_20260928_r43.json)：606 个运行/测试/实验源文件哈希，发布数据 `24/24` 与既有清单匹配；冻结 V1 结果和原始数据未覆盖。该快照仅更新当前工作区清单，不改变冻结基线，也不代表 B0–B8 总体验收完成。

## 2026-09-28 B3 当前版本合成步长稳定性复核

复核发现，2026-09-17 的旧机器结果[`v2_b3_multinode_scenario_stability_20260917_r1.json`](../results/v2_b3_multinode_scenario_stability_20260917_r1.json)显示暖干大梯度情景在 2/4/5 秒步长出现 CO₂库存越界；但当前源码的回归已含 exact screen-mixing 修正，并有 2 秒、3600 秒专门测试通过。因此旧结果不能当作当前实现的失败结论。本轮未覆盖该旧文件，而把稳定性脚本改为接受步长/时长参数，并输出新的日期化 JSON 与 Markdown。

当前代码对三个定向合成场景（冷闭合湿润、暖开干燥浓度梯度、混合幕位冷表面）及 `0.5/2/4/5 s` 步长进行 3600 秒回放，12/12 全部完成；5 秒相对 0.5 秒最细已完成参考的最大节点温差分别为 `0.04529/0.001393/0.02994 °C`，水量和 CO₂总量残差接近浮点舍入量级。`tests/test_v2_b3_multinode_scenario_stability.py` 与 `tests/test_v2_multinode_thermal_flux.py` 定向回归 `51 passed`。新机器结果[`JSON`](../results/agc_b3_multinode_scenario_stability_20260928_r1.json)与[`报告`](../results/agc_b3_multinode_scenario_stability_20260928_r1.md)保留每种情景的步长误差与物种守恒信息。

解释边界：这是有限的一小时合成输入，不证明 5 秒对任意参数、耦合组件、24 小时 AGC 天气或所有事件边界全局稳定；粗步长只在这些已测情景/容差下数值可接受，不能晋级为全局默认。旧报告与新结果并列留存，差异由当前 exact-mixing 实现和复跑证据解释；模型继续 `experimental/hold`。

## 2026-09-28 B7 当前版本六团队条件自由运行复核

以当前源码对六团队从冻结回顾性截止点 `2024-10-21T14:20:00Z` 各运行连续 24 小时，新增机器结果[`JSON`](../results/agc_v2_b7_temporal_free_run_screen_20260928_r1.json)和[`可读报告`](agc_v2_b7_temporal_free_run_screen_20260928_r1.md)。六队均完成 288 个五分钟区间、每队 86,400 个一秒子步；按 5 分钟、30 分钟、1 小时、6 小时和 24 小时报告，所有指标每个时距的团队分母均为 `n=6`。该版本源代码及依赖指纹 8/8 与当前文件匹配；六队原始 CSV 哈希与发布数据清单一致。自由运行不回放未来实测执行器输出，但边界仍使用未来实测天气和历史设定值序列；数据未提供逐记录 `available_time`/控制器读取时间，分区也不是未触碰的最终测试集。因此这是补充性的回顾条件筛查，而非真实预报条件、因果命令响应辨识或独立隔间泛化验证。

相对截止点持久性基线，候选模型的短时气候表现明显偏弱：5 分钟温度/RH/CO₂/PAR MAE 分别为 `2.342°C / 5.364 个百分点 / 127.43 ppm / 73.96 μmol·m⁻²·s⁻¹`，持久性基线为 `0.167°C / 0.483 / 10.33 ppm / 5.00 μmol·m⁻²·s⁻¹`；30 分钟和 1 小时的四项候选 MAE 也均高于对应持久性基线。到 24 小时，候选温度与 PAR MAE 较低（`1.724°C` 对 `3.033°C`；`77.70` 对 `94.33 μmol·m⁻²·s⁻¹`），但 RH 与 CO₂更高（`26.50` 对 `13.67` 个百分点；`205.70` 对 `126.67 ppm`）。这是每队单一预测起点的六队等权描述性汇总，不是多起点误差分布；不能因长时两个指标较好就抵消短时多变量退化。

24 小时公开执行器输出对比也呈混合结果：候选相对持久性在迎风窗、节能幕和 LED 的 MAE 较低；背风窗和遮光幕则较高。加热阀、雾化实际输出和 CO₂质量流没有可评分的实测输出。新增 [`分层机器结果`](../results/agc_v2_b7_temporal_free_run_stratified_metrics_20260928_r3.json) 与[`分层报告`](agc_b7_temporal_free_run_stratified_metrics_20260928_r2.md)分别按六团队、日/夜和实际动作状态给出描述性误差；日夜每队各有 129/159 个天气匹配区间，温度、RH、CO₂和 PAR 无缺失。动作分层彼此重叠、状态与天气/团队策略混杂，且某些动作组可能没有样本，不能将其解释为执行器因果效应或把分层数相加当作唯一总样本数。此次修正了旧分层生成器把重叠动作分层计数相加、导致“对齐区间数”重复累计的问题；旧结果保留为历史产物，不再用于唯一区间计数。

新增[`B7 边界审计 r2`](../results/agc_b7_temporal_free_run_boundary_audit_20260928_r2.json)对六团队范围、时长、区间/子步数、五个时距、分母、未来执行器未回放、条件天气及状态门禁进行机器核验，并逐项核对本地团队数据哈希，审计通过。分层和边界定向测试 `6 passed`。全日自由运行计算成本较高（本次约 85 分钟）；产物不保存逐队中间检查点，因此后续复核应优先复用本次带哈希的完整结果，避免无必要的全量重算。

结论：本结果补充了当前源码下的六队条件自由运行证据，也暴露出短时温度、湿度、CO₂和 PAR 均不如简单持久性基线的问题。它不替代原正式联合留出门禁；连续时段/隔间独立留出、实际可用天气预报、不同起点分布及同化运行仍未通过完整验收。`model_status=experimental`、`promotion_status=hold`；B7 未通过，B0–B8 总目标继续开放。

## 2026-09-28 B1 复合候选步长失败的逐区间诊断

针对 r4 中三个未通过窗口，新增逐外层区间重放诊断脚本[`diagnose_b1_composite_step_failures.py`](../../experiments/diagnose_b1_composite_step_failures.py)，并生成[`逐区间报告`](agc_b1_composite_step_failure_diagnostics_20260928_r1.md)和[`机器结果`](../results/agc_b1_composite_step_failure_diagnostics_20260928_r1.json)。诊断先重验 r4 所引用的全部输入源码哈希，再只重跑失败的 TomatoNuts 白天、AgriFusion 设备事件、Ideas 白天窗口；不改变先验、容差或候选模型。

Ideas 白天在第一个五分钟区间末已出现 `0.06595°C` 最大热节点差，超过 `0.05°C`；该区间两种步长的外层应用命令一致，说明数值步长/子步状态更新差异本身足以先造成超限，不能归咎于控制器命令分叉。TomatoNuts 白天在区间 0 差 `0.01045°C` 且命令一致，区间 1 达到 `0.05681°C` 并在该区间观测到应用命令差异；AgriFusion 事件窗口区间 0/1 尚未超限（最大分别 `0.00324/0.00861°C`），区间 1 已有命令差异，区间 2 达到 `0.05089°C`。后两者与先前的小状态差经离散控制反馈放大相容，但区间级输出不能单独确定同一区间内命令选择和状态差的因果贡献。

三例均说明“通量守恒通过”不等于复合候选链对内部步长收敛。该审计只定位所选短窗的首个容差超限，并记录外层应用命令差异；不证明全局数值不稳定或控制器因果效应。新诊断与单元测试共 `6 passed`；模型仍 `experimental/hold`，1.25 秒也不能据此升级为充分步长。

将本轮诊断脚本、测试和报告纳入[`当前工作区快照 r48`](../results/agc_b0_current_snapshot_20260928_r48.json)：610 个运行/测试/实验源文件已哈希，24 个发布数据文件与既有清单全部匹配；完整测试套件未在本轮重跑。

## 2026-09-28 B1 失败窗口首区间细步长细化

为隔离跨区间控制反馈，对 r4 中三个失败窗口只重跑第一个五分钟区间，以 `0.3125/0.625/1.25 s` 三个步长逐级比较；各步长从相同初态、天气和控制器配置出发。可复跑脚本[`audit_b1_failure_window_fine_step_refinement.py`](../../experiments/audit_b1_failure_window_fine_step_refinement.py)、[`报告`](agc_b1_failure_window_fine_step_refinement_20260928_r1.md)与[`机器结果`](../results/agc_b1_failure_window_fine_step_refinement_20260928_r1.json)记录了逐节点差异、命令一致性和守恒残差。三例相邻步长比较的外层应用命令均一致，最大温节点差为 `0.00125–0.00828°C`，最大报告守恒残差不超过 `8.0×10⁻⁹`；这支持差异主要在首区间积分/耦合过程中生成，而非不同外层命令造成。

但差异不随步长细化严格单调：AgriFusion 的 `0.3125/0.625 s` 温差 `0.00828°C`，反而高于 `0.625/1.25 s` 的 `0.00623°C`；与 `1.25/2.5 s` 的 `0.00324°C` 一并看，也不是简单的逐级收敛序列。故细步长首区间当前均低于登记的 `0.05°C` 容差，不等于证明充分步长或全日收敛；需要更广的事件/条件矩阵和参考解研究。定向回归 `9 passed`，模型仍 `experimental/hold`。

新增实现、测试及产物计入[`当前工作区快照 r49`](../results/agc_b0_current_snapshot_20260928_r49.json)：612 个运行/测试/实验源文件已哈希，24/24 个发布数据文件与现有清单匹配；本轮未重跑全仓测试。

## 2026-09-28 B1 三个失败窗口的 15 分钟细步长复核

继续在完全候选复合链上，将 r4 的三个失败窗口各运行连续三个五分钟区间，比较 `0.3125 s` 与 `0.625 s`，见可复跑脚本[`audit_b1_failure_windows_three_interval_refinement.py`](../../experiments/audit_b1_failure_windows_three_interval_refinement.py)、[`报告`](agc_b1_failure_windows_three_interval_refinement_20260928_r1.md)及[`机器结果`](../results/agc_b1_failure_windows_three_interval_refinement_20260928_r1.json)。九个区间的温节点差均低于预登记 `0.05°C`，最大 `0.008284°C`（AgriFusion 设备事件首区间）；最大湿度比差 `4.68×10⁻⁶`，最大 CO₂差 `0.0881 ppm`，最大报告守恒残差 `8.32×10⁻⁹`。首区间应用命令一致；第二、三区间控制命令已经分叉，因此后续小差异仍包含闭环反馈贡献。

这比首区间复核更强地支持：在这三个特定窗口及指定分析先验下，`0.3125/0.625 s` 可把已登记的状态差控制在短窗容差内。但它仍仅覆盖三个失败窗口、一个参数/天气情景和 15 分钟，不证明六团队全日、多天气、事件边界或不同候选组件组合的充分收敛；因此不建立全局“最低充分步长”。相关单元和短窗审计测试 `11 passed`，全仓未重跑，模型保持 `experimental/hold`。

新增脚本与测试及结果计入[`当前工作区快照 r50`](../results/agc_b0_current_snapshot_20260928_r50.json)：614 个运行/测试/实验源文件哈希，24/24 个发布数据哈希匹配；未覆盖 V1 冻结结果。

## 2026-09-28 B2 V2 灌溉执行器响应滞后候选实现

代码审查发现 V2 灌溉执行器虽登记 `irrigation_response_time_constant_s` 参数，却对任何非零响应时常直接拒绝，无法表达执行器开闭响应。现为 V2 候选实现一阶阀开度状态，并在每个内部子步内解析积分“脉冲开启—脉冲结束后关闭”的开度曲线；积分结果形成同一实际水质量流，继续由既有 irrigation flux generator 进入根区水量和资源剂量账本。`tau=0` 保留原即时脉冲计算与旧 source ID，以避免改变当前默认/历史回放路径；非零时滞使用新的候选模型/source ID，并记录 `valve_open_fraction`、响应时常、剩余脉冲和积分开阀等效秒数，使快照可恢复。

非零时滞必须由显式先验给定初始阀位；先前快照若缺失阀位记忆且未提供初值将 fail closed，不填零。响应时常范围仍只是参数注册表的工程边界；AGC 没有阀门指令—实际流量逐记录链，故 tau 和最大流量均未辨识。计算的开度轨迹与脉冲水量是候选模型输出，不是现场观测或“精准灌溉量”。侧幕继续保持未建模且不得由其它设备推断，因为六队发布数据/语义注册表均未发现侧幕测量或团队写权限。

验收：阀门开启、脉冲在子步内结束后的关闭尾流、非有限/缺失初态、同一脉冲不重复消费、状态快照恢复和积分资源剂量均有定向测试；B2 irrigation、参数溯源和 V1 冻结回放最后一轮 `12 passed`。此前完整 actuator/组合快照/B7 pilot 集成回归 `27 passed`；最终小改动只强化非零时滞缺状态的 fail-closed 分支，tau=0 V1 六队冻结字段仍在最后一轮复核中 `42/42` 相同。全仓测试未重跑。模型维持 `experimental/hold`。

## 2026-09-28 B1 复合候选链昼夜/设备事件步长敏感性

为检验 5 秒只在“实测天气+实测执行器回放”成立的范围之外是否适用于当前复合候选链，新增可复跑脚本[`audit_b1_composite_candidate_step_convergence.py`](../../experiments/audit_b1_composite_candidate_step_convergence.py)。它在六团队的夜间起点、白天起点和预选设备事件起点各连续运行 3 个五分钟区间，以同一固定参数情景比较内部步长；使用 timestamp-aligned 天气情景与历史 setpoint，不回放未来实测执行器。所有参数均为显式候选先验，不称 AGC 校准；`model_status=experimental`、`promotion_status=hold`。

初版 r1/r2 比较器正确识别到热节点/湿度比步长差异，但其运行剂量汇总只取了最后一个外层区间，因此漏掉首区间的一次性灌溉脉冲。原逐区间运行结果未覆盖；r1/r2 保留为历史版本，并在审计器中标为被后续版本取代。r3 将剂量改为逐区间求和，并把管路凝结事件情景设置为使用可用的发布管温初值。该字段出现 `0°C` 时的现场语义仍需独立审查，模型计算出的凝结不是实测凝结水。

r3 设备事件窗口复核证实候选输出确实被激励：六团队均记录到加热管正向供热区间、`0.0012 kg/m²` 假设灌溉剂量和雾化候选剂量；CO₂剂量在 5/6 队非零；管路凝结模型水量在 4/6 队非零。该剂量只用于验证候选链数值响应，不是设备实测剂量。2.5/5 秒、18 组比较中只有 9 组同时满足注册的轨迹容差；失败主要来自热节点温度差，最高约 `0.129°C`，另有 r1 的湿度比超限。各运行的通量守恒最大残差约 `1.2×10⁻⁹`，说明账本闭合并不保证离散轨迹收敛。机器结果[`r3 JSON`](../results/agc_b1_composite_candidate_step_convergence_20260928_r3.json)与[`报告`](agc_b1_composite_candidate_step_convergence_20260928_r3.md)。

随后不改参数、不放宽容差，把同一 18 组窗口细化到 1.25/2.5 秒。15/18 组通过；3 组仍有最大热节点差高于 `0.05°C`（TomatoNuts 白天 `0.0568°C`、AgriFusion 设备事件 `0.0509°C`、Ideas 白天 `0.0659°C`）。这三组差异主要由主空气和幕上空气温度差贡献，其它热节点远低于该最大值；这提示后续应检查空气/幕间耦合，但不是因果归因。其余水汽比、CO₂与守恒残差检查通过，最大残差约 `2.03×10⁻⁹`。因此当前证据支持：更细步长大多降低了偏差，但尚不能把 1.25 秒宣布为跨团队/条件的充分步长；3 区间闭环轨迹还会在外层采样点反馈不同状态，数值积分误差与 surrogate 动作差异不能完全分离。机器结果[`r4 JSON`](../results/agc_b1_composite_candidate_step_convergence_20260928_r4.json)和[`报告`](agc_b1_composite_candidate_step_convergence_20260928_r4.md)。

本轮新增步长配置接口仍保持默认行为不变，并增加输入校验；审计器对稀疏通量记录仅在“没有发出该路径通量即剂量为零”的字段中零补齐，其它状态字段不匹配或非有限值均拒绝比较。pilot/审计器、B1/P1 接口回归与 V1 冻结回放检查共 `23 passed`；V1 当前回放对六团队冻结字段 `42/42` 完全一致，历史基线文件未写入。该短窗筛查不是全日收敛或预测验证；B1 的“所有活动通量组件、全日、多天气条件收敛”仍开放，不能把短窗结果代替总体验收。

## 2026-09-28 B2 根区候选渗漏/排液通量

V2 新增[`根区排液候选通量模块`](../../greenhouse_digital_twin/climate/root_zone_drainage.py)，并可由 B7 pilot 通过显式 `root_zone_drainage_parameters` 配置挂载；默认 `None` 时不加入通量生成器，V1 与默认 pilot 路径不变。该候选只表示根区库存高于显式田间持水量参数后的一级渗漏：子步开始时的超额库存按 `1-exp(-dt/tau)` 积分转移到 `drainage` 边界，同时记录单独排液资源账；本子步新灌溉水从下一子步才进入可排液库存。中央守恒求解器据唯一水通量更新根区库存，资源账不重复扣库存。

田间持水量与排液时间常数必须由调用者显式给值，先验上下界、来源、版本和证据等级随配置序列化，并校验运行值落在范围内；不设外部默认值、不标记为 AGC 校准。候选在根区库存未知时 fail closed。它尚未覆盖饱和溢流/最大持水量、排液回收或循环利用、排液实测量同化及根区温度/作物吸收耦合，不能等同于完整灌溉—排液系统；AGC 发布计量的区间语义和排液与根区库存映射仍需单独核实。

组件解析积分、低于阈值无排液、灌溉与排液不同通量边及根区质量闭合、未知库存拒绝、候选范围校验和 B7 pilot binding 均有定向覆盖。本轮灌溉/排液/中央守恒/V1 冻结回放组合回归 `54 passed`。该结果只证明接口和指定方程情景可执行与守恒，不证明候选先验适合现场或具有预测力；`model_status=experimental`、`promotion_status=hold`，B2 与 B0–B8 均未整体验收。

本轮代码纳入[`当前工作区快照 r52`](../results/agc_b0_current_snapshot_20260928_r52.json)：616 个运行/测试/实验源文件已哈希，24/24 发布数据哈希匹配；快照仅更新当前工作区清单，不覆盖冻结 V1 结果。

### B2 排液候选的 B7 实际运行链验证补充

把候选真正挂到 B7 pilot 后，首次端到端测试发现 `FluxGeneratorBinding.component_id` 与模型通量记录中的 `component_id` 不一致，中央 composite 会拒绝该通量；现已统一组件所有者 ID，并在 pilot 结果中单列区间排液剂量、根区末库存，以及继承的 `0.2 kg/m²` 根区初始库存先验来源。显式田间持水量/时间常数场景下，1 个五分钟 B7 候选区间（300 个内部子步）现在有非零根区排液、通量唯一归属和根区库存守恒证据；默认场景仍显示候选关闭且排液剂量为零。五个相关模块（排液、灌溉、中央求解器、V1 当前冻结回放和 B7 pilot）合计 `63 passed in 54.32 s`。

这次验证使用的是 `_runner` 内明确登记、但不是 AGC 观测的根区初始水量先验；因此只证明显式情景的端到端挂载。数据适配器中的 AGC 排液计量仍是独立的追溯性累计量差分边界，不能反过来作为在线根区状态或实时排液流；两版技术文档对灌溉/排液单位、区间和分母的冲突未裁决，当前也未把候选排液剂量与计量值作定量拟合。固定 GreenLight 示例仅提供灌溉/排液回收比例的示例性讨论，Greenhouses Library 的相关 flow/cover 结构也未给出这条田间持水量一阶渗漏律的 AGC 可用参数；故方程仍标为本地分析者候选，不宣称移植上游公式。模型保持 `experimental/hold`，无预测晋级。

更新后的实现与测试纳入[`当前工作区快照 r53`](../results/agc_b0_current_snapshot_20260928_r53.json)：616 个运行/测试/实验源文件已哈希，24/24 发布数据哈希匹配；没有覆盖冻结 V1 结果。

### B1 排液候选的快照恢复合同

补充运行时合同测试：启用根区排液候选后运行 2 秒，将完整 `V2SimulationSnapshot` 经过 JSON 序列化/反序列化，再恢复运行 2 秒；恢复路径与同一初态连续运行 4 秒在完整 `PhysicalState` 和资源累计账上逐字段一致。更改田间持水量参数的 runtime 因配置指纹不同而拒绝恢复，避免把一个候选方程/参数下的快照误交给另一配置。该模型自身无隐含积分记忆，未来排液只由快照内的根区库存和 runtime 配置决定。

排液、灌溉、中央守恒、pilot 五分钟端到端路径、B1 JSON 快照恢复及 V1 当前回放五模块复核共 `64 passed in 54.84 s`。这关闭的是所测候选组合的快照可恢复合同，不代表所有 B1 组件/事件组合、长时步长收敛或现场排液方程已验证；预测状态仍 `experimental/hold`。

本轮对应[`当前工作区快照 r54`](../results/agc_b0_current_snapshot_20260928_r54.json)：616 个运行/测试/实验源文件已哈希，24/24 发布数据哈希匹配；V1 冻结产物未覆盖。

## 2026-09-28 B2/B3 根区蒸腾—排液联合水量预算

联合边界审查发现，蒸腾和排液单独按根区起始库存计算时，各自都可能满足局部限额，但同一子步两股根区出流相加仍可能超出库存，或在蒸腾已把水分降至田间持水量以下后继续排液。现把子步内分配关系显式化：GreenLight/Greenhouses 风格的蒸腾组件先给出“根区库存减去本子步蒸腾量”的剩余水量 context driver；排液候选依赖该 driver，只对蒸腾后仍高于候选田间持水量的部分按一阶律渗漏。新灌溉水仍从下一内部子步开始参与排液。该排序是可复现的 operator-splitting 候选假设，不宣称代表真实土壤中同步的水力过程；候选模型 ID 从 v1 升至 v2，以便配置指纹区分旧预算语义。

定向不利案例令蒸腾消耗全部极小根区库存，同时排液时间常数很短；组合通量经中央求解器更新后根区库存不为负、残差为零且不产生额外排液。另验证蒸腾后的剩余库存低于田间持水量时排液为零、阈值以上库存才产生排液；一段真实 AGC 输入条件的 B7 五分钟候选 pilot 仍产生非零排液并守恒。由通量依赖图保证蒸腾剩余水量 driver 先于排液组件生成，而不是依赖传入 tuple 次序。

排液、蒸腾、灌溉、中央守恒、V1 冻结回放、B7 pilot、AGC 多节点回放和 closed-loop/snapshot 回归合计 `103 passed in 195.10 s`。GreenLight 与 Greenhouses Library 在本项仅作为“作物过程与根区状态/通量应分离”的架构对照；根区水优先分配规则及一阶渗漏律为本地实验性假设，未由它们的默认参数或公式验证。尚未完成子步长敏感性、不同根区先验/作物条件矩阵及实测排液量对照；故这只是局部守恒与挂载合同证据，`model_status=experimental`、`promotion_status=hold` 不变。

代码与测试纳入[`当前工作区快照 r55`](../results/agc_b0_current_snapshot_20260928_r55.json)：616 个运行/测试/实验源文件已哈希，24/24 发布数据哈希匹配；没有覆盖冻结 V1 结果。

## 2026-09-29 B2 根区蒸腾—排液多时段步长筛查

为补足单一五分钟窗口不足以观察日内光照/蒸腾差异的问题，新增[`三时段六团队步长审计`](agc_b2_root_zone_drainage_multitime_step_sensitivity_v1.md)与机器结果[`JSON`](../results/agc_b2_root_zone_drainage_multitime_step_sensitivity_v1.json)。清晨、正午、傍晚三个共同窗口，六团队分别以 30、10、5、2.5、1 秒运行，共 90/90 组完成、零运行错误；所有队伍窗口严格按共同时间戳对齐。田间持水量 0.15 kg/m² 和排液时间常数 300 s 是显式分析者情景，1 秒结果只是最细离散参照。

2.5 s 对 1 s 的三时段、六团队最大差异为温度 `0.00972 °C`、RH `0.03668` 个百分点、CO₂ `0.08477 ppm`、排液 `2.90e-6 kg/m²`。正午的 CO₂步长差异最大。该结果只支持所选窗口/参数点下的数值敏感性判断；跨窗口 1 秒自由运行仍有最高 `9.49 °C`、`18.63` 个 RH 百分点和 `81.22 ppm` 的末端观测差，说明小步长不能修复或证明模型的物理预测准确性。天气时标对齐仍是条件假设，因为发布数据没有逐记录天气可用时间；本实验也未扫描根区先验或拟合排液计量。

排液、灌溉及 B1 完整候选组合快照测试定向回归 `10 passed in 29.19 s`；新增实验脚本已通过语法编译及 90 组完整运行，未重跑全仓测试套件。B0 快照更新为[`r56`](../results/agc_b0_current_snapshot_20260929_r56.json)：618 个运行/测试/实验源文件纳入哈希清单，24 个发布数据文件均与原清单匹配。V1 历史产物未覆盖；模型仍为 `experimental/hold`，B0–B8 总体及 B1-D 多动作/状态边界验收仍开放。

## 2026-09-29 B1-D 执行器组合链与加热映射纠正

检查 B7 pilot 后发现其自定义步进器把归一化 `heating_request=0.4` 直接当成阀位 `0.4%`；在 `maximum_valve_position_pct=100%`、速率 `5%/s` 的已声明情景下，一秒阀位应为 `5%`，该差异会将候选供热请求低估约两个数量级。现在 pilot 复用正式 `V2HydronicHeatingActuatorStepper`，并以明确的 100% 阀位上限、5%/s 速率和 0% 初始阀位场景进行映射；这些仍是分析者动态先验，不是 AGC 实测阀位参数。

扩展完整候选组合 JSON 快照/事件测试：同一 600 s 事件流包含迎风/背风屋顶窗、节能幕、遮光幕、LED、管路加热、CO₂、灌溉，并显式启用研究性雾化脉冲情景。测试核对双窗/双幕的速率受限状态、LED 光子与电量、共享通风空气输运、供热阀目标及管路热通量、CO₂质量流、灌溉和雾化资源/水汽流；同时保留连续运行、JSON 检查点恢复、事件边界和组件顺序置换的逐字段一致性。针对加热阀映射、组合恢复和根区通量的定向回归 `13 passed in 28.96 s`。这覆盖一个合成组合情景，不是所有天气、限位、联锁或故障事件矩阵。

由于 pilot 执行器链已修正，旧多时段结果保留为 v1，不覆盖；在当前代码上另生成[`v2 三时段敏感性结果`](../results/agc_b2_root_zone_drainage_multitime_step_sensitivity_v2.json)及[报告](agc_b2_root_zone_drainage_multitime_step_sensitivity_v2.md)，90/90 组运行、三个六队共同时间窗均对齐。新 B0 清单[`r57`](../results/agc_b0_current_snapshot_20260929_r57.json)纳入 618 个运行/测试/实验源文件，24/24 数据文件哈希匹配；只重跑了定向回归和该数值实验，没有重跑全仓测试。B1-D 全动作/状态边界矩阵、B0 语义未决项及 B0–B8 总体验收仍开放；模型保持 `experimental/hold`。

## 2026-09-29 B1-D 单动作端到端路径补充

新增可复跑审计[`audit_b1_single_action_effect_matrix.py`](../../experiments/audit_b1_single_action_effect_matrix.py)，在 Mugrow 2024-09-11 05:50–05:55 UTC 固定初态和天气下，对照无新增动作基线，分别运行迎风/背风窗、节能幕、遮光幕、LED、加热、CO₂、灌溉和显式雾化情景，共 9 个独立单动作。机器记录[`JSON`](../results/agc_b1_single_action_effect_matrix_v1.json)，摘要[`报告`](agc_b1_single_action_effect_matrix_v1.md)。9/9 路径完成、无运行错误，逐子步通量均有完整组件所有权；窗动作产生共享空气输运，加热产生管路供热，LED产生 PAR，CO₂产生供给剂量，灌溉和雾化分别产生根区水量及空气水汽通量，幕动作反映在执行器状态与热/辐射记录中。

脉冲执行器的区间末端开度会回零；因此灌溉/雾化按区间积分的非零实际输送判断动作发生，而非错误地要求末端值非零。此处命令是人工构造且标为 post-arbitration，几何/供热条件等是分析情景。它检验的是软件接线及通量归属，不是控制器重建、动作效应的现场因果辨识或参数校准。当前只覆盖单团队、单个五分钟天气窗口，没有覆盖约束/联锁故障、动作之间交互、跨天气和跨隔间留出；因此只关闭一个狭义的单动作路径工程检查，不关闭 B1-D 的全面验收。

单动作审计 9/9 完成；每个预期执行器均有变化、预期通量相对基线均有非零变化，且所有通量所有权完整。本轮重跑加热执行器、组合快照及根区排液定向回归 `13 passed in 30.67 s`，未运行完整 pytest 套件。结果纳入当前工作区快照 r60：619 个运行/测试/实验源文件纳入哈希，24/24 发布数据文件与既有清单匹配。V1 冻结结果未覆盖；`model_status=experimental`、`promotion_status=hold`，B0–B8 总目标仍开放。

### 2026-09-29 B1-D 六团队跨时段单动作路径矩阵

把单动作审计扩展到六队共同对齐的清晨、正午和傍晚三个五分钟窗口：每个工况从同一观测初态分别运行无新增命令基线及九种独立候选动作，共 162 条动作轨迹和 18 条基线。可复跑入口[`audit_b1_single_action_cross_condition_matrix.py`](../../experiments/audit_b1_single_action_cross_condition_matrix.py)，v2 机器结果[`JSON`](../results/agc_b1_single_action_cross_condition_matrix_v2.json)，摘要[`报告`](agc_b1_single_action_cross_condition_matrix_v2.md)。v2 的 162/162 动作运行完成、零运行错误；9 类动作均为 18/18 观察到执行器变化、预期通量相对同条件基线非零变化；180/180 条轨迹的通量所有权完整。使用固定 5 s 子步只为跨条件路径覆盖，不构成步长收敛或预测验收。

保留 v1 失败结果[`JSON`](../results/agc_b1_single_action_cross_condition_matrix_v1.json)：AgriFusion 清晨观测 LED 为 50%，而固定合成命令也为 50%，没有形成激励，所以该工况不应被记为路径通过，也不能据此归因为执行器模型缺陷。v2 改为依照同窗观测输出选择相反端点（0%/100%），并在机器结果中标记版本修订。这一修正只避免“命令与基线完全相同”的零激励，不代表更大的 LED 改变量是现场合理控制。

比较基线继续保留该时刻其它 AGC 观测执行器输出；因此这是“一项新增 post-arbitration 合成命令相对其余设备相同回放”的扰动路径检查，而非关闭其它设备后的单因素物理实验。天气为时间戳对齐的实测天气，不是可用天气预报；雾化仍是非观测的显式 analyst scenario。定向 heating/组合快照/根区排液回归 `13 passed in 35.25 s`，全仓测试未运行。新工作区快照 r61 将纳入本实验脚本和结果；B1-D 的组合动作/联锁/故障矩阵、跨日期和多步长门槛以及 B0–B8 总体验收仍开放，状态保持 `experimental/hold`。

### 2026-09-29 B1-D 跨条件组合动作与通量路径

在上述 18 个“六队×三时段”同条件基线上增加六种合成组合：迎风/背风窗同时变化；节能幕/遮光幕同时变化；双窗+水暖；LED+遮光幕；双窗+雾化脉冲；双窗+CO₂+灌溉。每种组合分别从相同窗口观测状态启动，5 s 内步长运行一个 300 s 区间。可复跑入口[`audit_b1_composite_cross_condition_matrix.py`](../../experiments/audit_b1_composite_cross_condition_matrix.py)，结果[`JSON`](../results/agc_b1_composite_cross_condition_matrix_v1.json)和[`报告`](agc_b1_composite_cross_condition_matrix_v1.md)。108/108 条组合轨迹完成、无错误；6/6 组合在各自 18 个工况中均满足全部目标执行器有响应、预期通量均相对基线变化、通量所有权完整。

这是 B1-D 从单动作到选定组合动作的软件链路覆盖进展，不等同于通量外边界完备或真实设施多设备因果验证：约束仲裁后命令为人工构造；背景中其它 AGC 观测执行器保持活动；只有一日三个窗口和一个参数情景；5 s 未作为数值精度门槛；无故障/联锁、跨日期、参数集合或留出预测测试。加热执行器、完整候选快照和根区排液定向回归 `13 passed in 31.66 s`，全仓测试未运行。更新快照 r62：源码哈希清单和 24 个发布数据哈希将一并核验；V1 冻结路径未改，候选仍为 `experimental/hold`；B1-D、B0 语义闭合和 B0–B8 全目标仍开放。

### 2026-09-29 B1/B3 组合通量独立全局平衡复核

上面的 v1 组合矩阵只检查组件所有权，不能单独证明库存变化与通量账目一致。本轮保留 v1 历史结果，新增 v2 审计器：从每条组合轨迹的初末 `PhysicalState` 重新计算热节点总储能、干空气、水（空气水汽+根区+表面膜）和 CO₂总库存变化，再从每个子步 `FluxBundle` 依据内外节点边界独立积分净输入；另逐子步重算所有相变的水质量率×潜热，并检查 phase ID 配对。报告与结果见[`组合动作/守恒矩阵 v2`](agc_b1_composite_cross_condition_matrix_v2.md)及[JSON](../results/agc_b1_composite_cross_condition_matrix_v2.json)。

108/108 条跨六团队、三窗口、六组合轨迹均通过四类平衡舍入检查和相变配对检查。最大绝对残差分别为热能 `4.97×10⁻⁹ J/m²`、干空气 `0 kg/m²`、水 `1.77×10⁻¹⁶ kg/m²`、CO₂ `2.12×10⁻¹⁸ kg/m²`；相变质量—潜热最大错配 `0 W/m²`。残差单位分列，不能合并成无量纲“总守恒分数”。相关多节点热通量、蒸腾、雾化、共享通风回归 `66 passed in 0.90 s`；全仓测试未运行。

这比单纯的 `conservation_residuals` 或组件归属更强地核对了“运行状态变化=已记录的净边界通量积分”，但仍基于同一套生成的通量，不检验漏掉的外边界、错物理方程、错误参数或实际设施过程；完整物理网络和 B3 仍未通过。使用固定 5 s 子步、单日三个窗口及一个分析参数点的限制不变，模型仍 `experimental/hold`。当前工作区快照 r63 纳入更新后的源文件与报告，24/24 发布数据哈希匹配；V1 对照和历史结果未覆盖。

### 2026-09-29 B1-D 雾化组合步长敏感性诊断

对 2.5 s / 5 s 的六团队、三共同窗口、六组合敏感性矩阵保留原始结果[`v1`](../results/agc_b1_composite_action_step_sensitivity_v1.json)：108/108 配对运行完成、零运行错误，但 8 配对超过既有 whole-state 温度门槛；8/8 均为“开窗+显式雾化情景”，其余五种组合 90/90 均通过。最大温差为 `0.14279 °C`，集中在室内空气和幕上空气；湿度比、CO₂、求解器舍入残差及独立热/水/空气/CO₂库存账仍通过。故这不是守恒失败，亦不能把结果写成完整候选路径已通过。

新增[`雾化因子诊断脚本`](../../experiments/audit_b1_fogging_step_sensitivity_diagnostic.py)及[`v2 机器结果`](../results/agc_b1_fogging_step_sensitivity_diagnostic_v2.json)/[报告](agc_b1_fogging_step_sensitivity_diagnostic_v2.md)，在 Reference 与 AgriFusion 傍晚同一五分钟窗比较无新增动作、仅通风、仅雾化、通风+雾化，并使用 0.5、1、2.5、5 s 四种内部步长。5 s 下雾化脉冲供水剂量在步长间相同（`0.01375 kg/m²`），但名义蒸发剂量 `0.009625 kg/m²` 受饱和限制后，实际蒸发量随离散步长变化；2.5/5 s 的空气温差 `0.0829–0.1428 °C`，而所选两个工况的 0.5/1 s 温差最大 `0.00419 °C`。无动作和仅通风的 0.5/1 s 温差最大约 `0.00152 °C`。这支持饱和限幅—水汽/潜热显式子步耦合是主要步长敏感来源，通风不是主因；但属于两个队、一个傍晚窗口、单一情景参数的数值诊断，不是高精度真值或实物预测验证。

雾化是 AGC 数据未观测的 analyst scenario；当前限幅是按子步初始空气状态估算剩余饱和容量，改变步长会改变蒸发与液水分配。暂不改动方程或放宽既有容差；后续须在覆盖更多团队、时段和先验的条件下判断固定步长是否需要降至不大于 1 s，或是否要设计考虑潜热冷却反馈的有界隐式/迭代限幅。雾化机制和实现仍为 `experimental`，`promotion_status=hold`，P1 步长收敛和 B0–B8 总体验收仍开放。雾化专属及候选快照/Free-run 定向回归 `11 passed in 38.70 s`；未运行全仓测试。

### 2026-09-29 B1-D 雾化 0.5 s / 1 s 六队跨时段复核

为验证上节两个傍晚样本能否推广，新增[`六队多时段敏感性审计器`](../../experiments/audit_b1_fogging_multicondition_step_sensitivity.py)及机器结果[`JSON`](../results/agc_b1_fogging_multicondition_step_sensitivity_v1.json)/[报告](agc_b1_fogging_multicondition_step_sensitivity_v1.md)。六队×清晨/正午/傍晚×雾化单动作/开窗+雾化，共 36 个成对工况；每个 300 s 窗口用 0.5 s 与 1 s 固定步长运行，最多 600 个子步。36/36 完成、无运行错误，所有注册温度、湿度比、CO₂、求解器残差及双轨全局热/干空气/水/CO₂平衡与相变配对检查通过。

温度差最大 `0.02836 °C`（Mugrow 清晨雾化单动作），湿度比差最大 `1.49×10⁻⁵ kg/kg`，CO₂差最大 `0.07024 ppm`；0.5 s 与 1 s 的累计雾化供水剂量最大差仅 `1.39×10⁻¹⁷ kg/m²`，独立全局平衡仍通过。与 2.5 s / 5 s 原矩阵中的 8 个温度超限相比，这支持在本数据日、选定三个窗口和当前 analyst fogging 参数下，将**雾化启用情景的候选内步长限制为 1 s 或更小**作为后续验证配置；不意味着应全局更改积分器，也不证明真实雾化过程或方程正确。0.5 s 是数值参照而非精确真值，环境/天气仍是历史实测回放，且雾化实际输出不可观测。模型保持 `experimental`、`promotion_status=hold`；全时域稳定性、其他天气/先验、全部动作组合与预测留出仍未验收。

### 2026-09-29 B1/B3 雾化一小时连续自由运行与相态边界复核

为检验五分钟局部收敛是否能外推到连续状态，新增[`六队一小时雾化自由运行审计器`](../../experiments/audit_b1_fogging_hourly_free_run_convergence.py)和结果[`JSON`](../results/agc_b1_fogging_hourly_free_run_convergence_v1.json)/[报告](agc_b1_fogging_hourly_free_run_convergence_v1.md)。六队均在同一清晨起点连续运行 12 个五分钟区间，以 0.5 s / 1 s 配对；首区间执行器以发布状态初始化，之后由候选动力学自由运行，历史设定与时间戳对齐实测天气继续输入。固定雾化情景 15 s/min，每队两条轨迹均累计 900 s 脉冲、供水 `0.165 kg/m²`，且水/潜热账闭合、求解器残差最大 `5.63×10⁻⁹`。

六队中五队通过已登记的温湿度比/CO₂轨迹门槛；Mugrow 湿度比差在 50、55、60 分钟处均超过 `1×10⁻⁴ kg/kg`，于 55 分钟达到峰值 `3.512×10⁻⁴ kg/kg`，60 分钟仍为 `1.129×10⁻⁴ kg/kg`；温度差最大 `0.0267 °C`，CO₂差最大 `1.302 ppm`。因此 0.5/1 s 的五分钟 36 组全通过，并不能证明一小时状态误差不累积。

该自由运行结果还暴露一个独立的物理状态警报：Reference 使用当前 `measured_if_available` 管路初态（CSV 数值 `0 °C`，本地适配器诊断为已观测）并启用非观测雾化时，室内无界 RH 在首区间约 62 s 后越过 100%，五分钟末约 `102.29%`；同一管温初态关闭雾化的一小时回放未出现过饱和。另做首个五分钟的四格诊断[`JSON`](../results/agc_b1_fogging_supersaturation_pipe_initialization_v1.json)/[报告](agc_b1_fogging_supersaturation_pipe_initialization_v1.md)：改用空气温度管路初态后，雾化场景仍有短暂子步超饱和（最大 `0.434` 个百分点），虽然区间末回到约 `98.03%`；测得 0°C 初态下末端过饱和升至 `2.288` 个百分点。四种组合均没有记录到带凝结机制 ID 的表面水质量边；管路凝结候选关闭。

零值不能据此静默改判为缺失：P0 本地注册将 `Temperature rail pipe` 定义为只读 physical output、°C；Reference 此行 `pipe_temperature_observed=1`，适配器明确保留数值 0。与此同时，六队有效回放数据中的该字段零值比例约 `42.7%–96.3%`，且等效管路水温并不等于管壁温度，故其设备语义和对管路热节点初始化的适用性仍是未决边界。四格试验表明 fogging saturation limiter 只按子步初始温度估算水汽容量，未闭合“潜热冷却后最终温度—饱和水汽量”约束；但把现有测得 0°C 改成空气温度先验也没有数据根据。不能用 RH 截断、假设管温无效、虚构凝结量或调参掩盖该问题。需保留为候选失败/警报，下一步先核实管温零值与冷凝观测语义，再设计带水汽库存、冷却反馈和凝结热/水双通量的显式候选并重新做连续验证。模型仍 `experimental / hold`；B1 多时距数值门槛和 B3 相态过程均未通过。完整工作区快照随后更新为 r66，数据哈希核验结果另见该清单；未运行全仓测试。

### 2026-09-29 小时级湿度差峰值勘误与快照续记

复核小时级机器轨迹后更正上文时间点：Mugrow 的湿度比差峰值发生于 55 分钟（`3.51196×10⁻⁴ kg/kg`），不是 60 分钟；50、55、60 分钟均超过 `1×10⁻⁴ kg/kg` 门槛，60 分钟值为 `1.12950×10⁻⁴ kg/kg`。小时级报告中的 60 分钟表格值原本正确，现修正本 readiness 摘要的峰值时点。随后生成当前工作区快照[`r67`](../results/agc_b0_current_snapshot_20260929_r67.json)：626 个运行/测试/实验源文件纳入哈希清单，24/24 个发布数据文件与既有清单匹配；全仓测试未运行。四格诊断还确认空气温度管路先验+雾化工况虽在五分钟末 RH 低于 100%，中途仍曾短暂过饱和（首发时刻与最大值见四格 JSON/报告）。没有修改模型方程、管温观测语义或候选晋级状态。

### 2026-09-29 B3 雾化潜热—饱和边界候选

在现有 `FoggingActionEffectFluxGenerator` 增加显式选择的 `latent_cooling_equilibrium` 候选限幅器：按本子步雾化水汽增加量与其潜热冷却，使用 64 次二分搜索求解终态不越饱和的最大蒸发量；空气热容量必须显式提供，B7 pilot 从同一运行 topology 读取该容量，使限幅所用热容量与中央温度更新器一致。默认仍为 `initial_air_temperature`，既有 V1 与默认候选通量算法未切换；新方程不裁剪 RH、不构造凝结水，也不改变执行器剂量。限定在 `FoggingEffectParameters` 并记录限幅器、热容量和候选 model ID。相关实现位于 [`fogging_effect.py`](../../greenhouse_digital_twin/climate/fogging_effect.py)，接口通过 [`B7 pilot`](../../experiments/run_v2_b7_free_run_agc_pilot.py) 只对实验显式开放。

新增单窗四格配对回放[`JSON`](../results/agc_b1_fogging_latent_cooling_saturation_limiter_v1.json)/[报告](agc_b1_fogging_latent_cooling_saturation_limiter_v1.md)，固定 Reference 清晨五分钟、1 s 子步、15 s/min analyst 雾化情景，交叉比较测得 0°C 管温/空气温度初值和旧/新限幅器。测得 0°C 管温下，峰值 RH 超限从 `2.288` 降至 `2.057` 个百分点，但仍严重越过 100%；空气温度初值下，旧模型短暂超限 `0.434` 个百分点，新候选该窗口未越界。新候选相应减少蒸发、增加未蒸发排液，供水剂量保持不变，水质量分配残差约 `1.7×10⁻¹⁷ kg/m²` 以下、潜热配对残差约 `5.5×10⁻¹² J/m²` 以下。该“改善”只对应 analyst air-capacity prior 和该单一窗口；实测管温情景仍越饱和，提示管路/其它同步热通量未被雾化组件看见，不能宣称已修复相态不一致。该局部限幅不是玻璃/幕/管的表面凝结模型，也没有凝结观测验证。

雾化 flux、B7 free-run、完整候选组合 checkpoint 与 runtime/snapshot 定向回归 `33 passed in 39.66 s`；新增审计脚本完成四个配对运行。全仓测试未运行。快照 [`r68`](../results/agc_b0_current_snapshot_20260929_r68.json) 记录 627 个运行/测试/实验源码文件、24/24 发布数据哈希匹配。该实现/诊断只推进雾化—空气湿热子问题；B3 的真实多表面凝结与完整联合能量边界、跨团队多时段及步长矩阵仍未完成，模型维持 `experimental / hold`。

### 2026-09-29 B3 雾化聚合通量饱和耦合

单独的雾化组件看不到同一子步内管路/玻璃/通风等其它能量与水汽通量，因此新增通用 `FluxBundlePostProcessor` 接口：`CompositeFluxGenerator` 先收集并归属所有组件通量，再由显式登记的后处理器变换完整 `FluxBundle`，最后仍只交给中央守恒求解器更新一次。组件组合配置纳入后处理器版本、模型和参数；B7 pilot 保存完整复合 flux-generator 配置。默认 `postprocessors=()` 不改变物理默认路径。

实验配置下的 `FoggingSaturationEquilibriumPostProcessor` 要求其 `indoor_air_thermal_capacity_j_m2_k` 与中央拓扑容量严格一致；读取聚合 bundle 中室内空气端的净显热、潜热、短波、长波、水汽与干空气通量，以二分搜索求解最终温度下不越饱和的最大雾化蒸发量，再把未蒸发供水留在原 drainage 边并同步修订潜热边。它不生成凝结边；若本子步在雾化蒸发为零、但其它已注册通量继续作用时仍过饱和，则本步蒸发设为零并记录警报。Reference topology 空气热容量为 `2993.027 J m⁻² K⁻¹`，来自当前显式分析者 topology，不是 AGC 测量或校准值。

新增[`六格聚合饱和审计`](../results/agc_b1_fogging_composite_energy_balance_v1.json)/[报告](agc_b1_fogging_composite_energy_balance_v1.md)：同一 Reference 清晨五分钟、1 s 子步、15 s/min 假设雾化，交叉两种管温初态与三种限幅器。聚合预测终态 RH 与中央求解结果最大差分别约 `2.84×10⁻¹⁴` 与 `8.53×10⁻¹⁴` 个百分点，支持该单窗下子步热/湿/干空气账与求解器一致（不是传感器精度或预测验证）。测得 0°C 管温时，聚合限幅下末端 RH 仍 `102.054%`；300 个子步中有 238 步在“本步雾化蒸发为零、其它通量继续作用”时仍过饱和。因此它没有解决低管温情景的相态边界；这 238 步不是整段无雾化反事实。空气温度管路先验下，可分辨的子步过饱和为零（RH=100%浮点等值按 `1e-9` 百分点容差处理），但该先验不能替代观测。两种情景均未生成表面凝结水，不能宣称真实凝结过程已建模。

雾化、B7、组合器、候选快照/恢复及运行闭环相关六个定向模块 `71 passed in 36.05 s`；六格审计完整运行。全仓测试未运行。当前工作区快照[`r69`](../results/agc_b0_current_snapshot_20260929_r69.json)将纳入复合后处理实现、接口测试、B7 配置溯源和实验产物；B3 完整表面凝结、跨团队/时间/步长验证及 B0–B8 其余门槛仍开放，模型保持 `experimental / hold`。

随后修正 B7 pilot 测试中的执行器来源白名单：实现输出的水暖阀来源为 `v2_hydronic_heating_valve_candidate_v1`；这是测试期望值未同步，不是运行时执行器输出变更。单文件回归 `9 passed in 50.36 s`。更新后全仓 `pytest -q` 正式通过：`760 passed in 630.86 s`。最终工作区快照[`r71`](../results/agc_b0_current_snapshot_20260929_r71.json)纳入 628 个源文件，24/24 发布数据哈希匹配。该结果确认工程回归，不构成预测性能、相态过程或隐藏状态的验证；模型仍 `experimental / hold`，B0–B8 总体目标未关闭。

### 2026-09-29 B3 雾化—管路凝结跨团队/时段压力审计

为追查前述 Reference 低管温+雾化候选下的未闭合过饱和，新增完整 B7 自由运行审计 [`audit_b3_fogging_pipe_condensation_cross_condition.py`](../../experiments/audit_b3_fogging_pipe_condensation_cross_condition.py)：六队×清晨/正午/傍晚共同五分钟窗口×五个管路凝结系数探针，固定 1 s 子步、15 s/min 雾化情景和聚合饱和限幅，共 90 个工况。`None` 是候选默认关闭；`1e-5` 至 `1e-2` 沿用既有敏感性探针，明确不是文献先验边界或 AGC 校准值。首轮 v1 因审计脚本读取不存在的结果字段而 90/90 记录 `KeyError`，属于 harness 失败，不是模型运行失败；保留原始失败 JSON。修正后 v2 为 90/90 完成、零运行错误；v3 仅对 v2 原始矩阵重新汇总，修正每探针分母及 nearest-rank P95 定义，没有重跑模型。最终报告[`v3`](agc_b3_fogging_pipe_condensation_cross_condition_v3.md)和机器结果[`JSON`](../results/agc_b3_fogging_pipe_condensation_cross_condition_v3.json)，v2 原始运行文件及报告一并保留。

关闭凝结、`1e-5`、`1e-4`、`1e-3` 探针分别有 4/18、4/18、4/18、3/18 条轨迹至少一个子步出现超过浮点容差的 RH>100%，且相同轨迹在“雾化蒸发为零、其余通量继续作用”条件下仍过饱和；`1e-2` 探针为 0/18，但对应管路凝结量中位数约 `0.00769 kg/m²`，而关闭情景为 0。90 个工况的雾化水质量分配残差最大 `2.34e-17 kg/m²`，雾化潜热配对残差最大 `2.18e-11 J/m²`，求解器原生单位最大残差 `2.38e-9`。因此候选对未知凝结系数高度敏感；高探针“无过饱和”不能作为选参、物理修复或预测通过证据。管路状态仍是等效节点而非管壁温度，且无独立凝结观测。没有改变默认方程、参数或晋级状态；B3 凝结机理、B0–B8 总体验收仍开放，模型维持 `experimental / hold`。

雾化、多节点凝结、复合通量、B7 pilot 及审计汇总回归共 `84 passed in 50.62 s`。本次只新增审计入口、汇总定义回归测试及审计/汇总产物，未修改核心运行时方程；此前全量 `760 passed` 仍对应 r71 代码状态。当前工作区快照[`r73`](../results/agc_b0_current_snapshot_20260929_r73.json)包含新增脚本、审计结果、汇总报告和测试；24/24 个发布数据哈希匹配。

### 2026-09-29 B7 控制意图逐字段单位合同

此前字段注册表虽记录官方单位，逐区间 `ControlIntent` 仍只携带数值字典，无法独立审计运行时传入量的单位。本轮在控制意图合同中新增 `setpoint_units` 与 `vip_units`：已登记字段必须匹配其内部规范单位；缺少单位、已知字段单位不符或存在孤立单位条目时拒绝构造。AGC 适配器、规则控制器、MPC 候选和 shadow replay 现均显式传递单位；V2 设定值入口另做缺失/不匹配防御检查。单位元数据加入 pilot 每区间输入记录及 B0–B7 运行时覆盖审计。目标语义元数据不进入运行配置指纹，未改变控制配置或状态更新路径。

三间隔 Mugrow pilot 的旧 r4 与新 r5 逐项比较时，剥离新增 `control_intent` 审计字段后，控制命令、执行器、状态、通量和诊断轨迹完全一致。测试还明确检查前两间隔的加热温度属于 VIP 回读、第三间隔才有团队设定值，避免把回读误称为写入。聚焦控制合同、AGC 适配、控制器、shadow replay、B7 pilot 和覆盖审计回归为 `115 passed in 67.44 s`；全仓测试未运行。该改动提升字段单位可审计性，不证明官方写入权限、Priva 内部策略、逐记录可用时间或命令因果关系；B7 当前可用时间仍按显式回放情景处理，模型继续 `experimental / hold`。
