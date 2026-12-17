# AGC 玻璃温室 B0 查缺补漏与 B1 接口/验收续审 r1

日期：2026-10-02  
状态：B0 `partial`；B1 `acceptance_open`；整体 `experimental / hold`。  
目的：依据用户补充的目标陈述，核实其对当前仓库的前提，并把真正未完成的 B0 项和 B1 可执行接口/验收范围写清楚。不重写 V2 内核、不改 V1 方程、不更改数据语义或预测门槛。

## 1. 审查问题与结论

本轮回答两个问题：

1. 用户提出的当前差距描述，哪些符合仓库事实，哪些是过时/过度概括？
2. 在已有 V2 状态更新内核和接口冻结稿的基础上，B0/B1 下一步具体应验收什么、改哪些文件？

结论：**目标方向成立，但若按原文把 V2 状态更新内核、通量接口和多节点网络整体视为尚不存在，会重复造轮子。** 仓库已有独立 V2 路径、typed `FluxBundle`、中央守恒求解器、状态快照、共享通风候选、多节点热湿候选、执行器与传感器/估计器组件。当前真实差距是：这些组件是否在指定配置里启用、拓扑和参数是否有来源、实际通量边是否完整且唯一、跨模式恢复/收敛验收是否通过，以及 AGC 数据是否能独立验证；不能把“类/模块存在”升级成“完整闭合”。

当前 B0 基线引用 [B0 当前快照 r70](agc_b0_current_snapshot_20261002_r70.md)，其记录 710 个运行/测试/实验/工具源码文件、24/24 发布数据文件哈希匹配。当前 V1 六队回放审计为 [V1 默认回放 r1](agc_b1_v1_default_replay_current_audit_20261002_r1.md)。B1 接口/现状另见 [内核现状与接口冻结稿](../design/agc_b1_kernel_status_and_interface_freeze_20261001.md) 和 [B1 接口设计 r1](../design/agc_b1_interface_design_20261001_r1.md)。

## 2. 对用户陈述中关键前提的核验

| 用户陈述 | 仓库证据 | 审计判断与应采用的精确表述 |
|---|---|---|
| “V2 是包裹 V1 的编排层” | `core/unified.py::UnifiedGreenhouseModel` 是 V1 兼容门面；独立 `core/v2_unified.py::V2UnifiedGreenhouseModel` 调用 `V2Runtime`。V2 子步由 `FluxGenerator.compute` 产生 `FluxBundle`，再由 `CentralConservationSolver.advance` 更新 `PhysicalState`。 | **不成立，属于过时前提。** V1 与 V2 是两条独立状态更新路径。V2 尚未替代 V1 默认路径，也未通过整体 B1 验收。 |
| “常规运行先更新状态，再生成通量” | `core/v2_runtime.py::V2Runtime.step_interval` 顺序为事件/执行器推进、通量生成、中央求解器积分；V1 legacy 路径仍有自身实现。 | **不能概括全仓库。** 必须逐运行入口标记 V1/V2、运行模式和配置，不能把 V1 的实现归因给 V2。 |
| “加热请求直接产生热通量” | V1 legacy 加热作用模型可将请求映射为热贡献；V2 同时有混水/水力执行器、管道热节点及换热候选，也支持以混水阀后的实测管温作回放边界。 | **部分成立且须分运行模式描述。** V2 水路不是完整的供回水流量/水力实测模型；实测管温回放与动态管路状态不可叠加计算同一供热。 |
| “控制路径用聚合窗位” | V2 屋顶窗执行器/共享通风组件和相应测试保留 lee/wind 两路；AGC Table 4 也分别发布 leeward、windward window position。 | **物理作用接口已区分；端到端控制语义仍要逐通道核对。** 不可据此声称全部控制模式都已独立贯通，也不可把背风窗映射为侧窗。 |
| “多节点主要是线性换热与固定输入分配” | V2 已有节点对流、长波/短波、空气/水汽/CO₂交换、管路、蒸腾、凝结/表面水膜等独立候选模块。 | **模块范围描述低估了现状。** 但辐射多次反射、表面相变完整路径、目标拓扑映射及活动配置闭合仍不完整；方程存在不代表配置闭合或 AGC 验证。 |
| “规则控制器是简单阈值基线” | 有 `V2ClimateComputerSurrogate`、控制状态/回路、约束和动作诊断接口。 | **过度概括。** 现有控制代理并不等于完整覆盖设定保持、模式/故障、优先级、联锁和所有回路；也没有证据证明重建了 Priva 私有算法。 |
| “已有多种状态修正工具” | 有 V2 sensor model、observation queue、EKF/UKF 研究模块及多类 V1 correction 工具。 | **接口存在，整链验证未完成。** 隐状态是否可观测、可用时间/传感器位置、延迟重传播和修正账本需按运行模式验收。滤波不能证明物理模型正确。 |
| “资料不齐仍可完整实现” | 参数注册、先验/情景、未知和 fallback 语义已有部分实现。 | **只在限定意义下成立。** 可以实现结构完整的候选模块和替代情景；缺失拓扑、观测和参数时不能声称真实设备已完整恢复、参数已识别或模型已验证。若文献不给适用范围，不能凭空把未知参数包装成“文献先验”。 |

### 证据等级

- **代码事实：** 上表所列类、数据结构、测试入口及调用顺序可以在工作树对应文件中复核。
- **官方文档事实：** 优先技术文档 `20240614_2` 第 5–7、13–17 页描述设备、传感器与 LetsGrow 权限/时序；视觉页审已记录在既有 P0 审计中。本轮对相关页再次提取文字核对。
- **本地解释：** “实现存在、运行启用、物理闭合、参数识别、预测验证”是分开的成熟度层级，不可互相代替。
- **外部参考边界：** GreenLight 固定 commit `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f`用于状态/方程组织和出处追溯；Greenhouses Library 固定 commit `89ae0e8097eb0751abce2013d304fa5f9c09b885`用于组件端口和热质流网络。二者皆为 `candidate`，不提供 AGC 校准参数，也不证明 AGC 拓扑。上游 GPL/AGPL 源码不复制入本地核心。

## 3. AGC 官方设备边界及本地缺口

优先文件为 `challenge documents/Greenhouse experiment technical document v20240614_2.pdf`；`v20240628.pdf` 作为并列差异证据。两版差异不因发布日期新旧自动裁决。

| 设备/边界 | 官方文档可支持的事实 | 当前模型状态 | B0/B1 仍应查缺的内容 |
|---|---|---|---|
| 屋顶通风 | 每隔间有 leeward 与 windward roof vents；两通道分别测量/发布，防虫网网孔 0.40 × 0.45 mm。 | 双窗执行器、候选共享空气流及对应物理通量接口已存在。 | 官方资料不等于有效开口面积、窗高、流量系数、压力系数、网阻力或漏风已知。对每个 V2 profile 核实两窗是否分别进通风计算，几何缺失时保持候选/回退，不从总窗位推造独立观测。 |
| 加热 | 桌下加热管；团队可写加热设定，也可受气候计算机控制；管温传感器在混水阀后；另有 VIP/minimum rail heating 接口。 | V2 hydronic actuator/pipe-node 候选与 measured pipe-temperature replay 均存在；V1 旧作用路径保留。 | 当前无足够流量、供回水温度、管长管径和完整水力边界以恢复真实水路。配置必须明确是 measured-pipe replay 还是 hydronic free-run，不可同时把测得管温与同源动态水温叠加供热。 |
| 雾化 | 加压容量 660 g m⁻² h⁻¹；脉冲—暂停限制下最大有效量 220 g m⁻² h⁻¹；团队经湿度亏缺设定间接影响，不直接写脉冲。 | 雾化执行器/通量情景已存在。 | 没有逐记录实际雾化输出/剂量；有效容量仍为文档设备边界，不代表现场实际流量。历史 RH 残差不可用于逐时反推真实雾量。 |
| CO₂ | 阀门供气，最大 7.5 g m⁻² h⁻¹；发布累计开阀分钟数在午夜重置，文档给出 0.125 g m⁻² min⁻¹换算。 | V2 CO₂执行器、输运和作物汇接口存在；累计/区间剂量适配器有边界检查。 | `energy/co2_dosage` 与累计开阀分钟不是同义字段；需配置级确认输入变量和积分区间，避免重复计量/把阀门开度当质量流。 |
| 顶部幕与侧幕 | 两层顶部幕：透明节能幕、底层遮光幕。夜间开灯时遮光幕需关闭以防光污染。侧遮光幕由本隔间顶部遮光幕与相邻隔间照明策略自动联动，团队不能直接控制。 | 两类顶幕执行器与热/辐射/交换候选存在；侧幕非用户控制通道。 | 保留两层顶幕独立状态；侧幕应先作跨隔间光学/边界情景，不伪造成团队执行器。需检验光污染联锁候选与相邻隔间输入缺失影响。幕间是否需第三空气域没有官方证据；不把它预设为缺陷。 |
| LED | 8 个 Fluence VYPR 4i B9F WB 顶灯；单灯 791.4 W、2540 lm；调光 20–200 µmol m⁻² s⁻¹，低于 20 关闭；固定 Blue 5/Green 8/Red 87/Far-red 8 光谱；与夜间遮光联锁相关。 | LED 执行器、PAR/短波能量与热分配候选存在。 | 对本地功率、分区分母、PAR 到各表面分配和电功率计量分别核实；不得导入 HPS 热分配，也不能从流明直接替代 PPFD。 |
| 灌溉/排液 | `20240614_2` 按 shot、20 ml/dripper/shot、排液 L/m²；`20240628` 改写为累计分钟/20 ml per pot 及 L/(10 pots) 等口径。 | shot/根区/排液候选接口存在，元数据有冲突登记。 | 版本、列映射、分母、重置与区间语义仍须官方确认；不得用一版字段描述覆盖另一版。根区代理测量未经标定不能直接当含水率。 |
| 传感器/通信 | 温度/RH/CO₂采样箱在作物高度；没有幕上测量箱。数据交换每 5 分钟；典型写回延迟 5–10 分钟，偶尔 20–30 分钟。 | 观测队列、sensor model 与延迟情景存在。 | 文档范围不等同每条记录真实 `available_time` 或气候计算机读取时间。未知记录时间仍用声明情景，不得把 setpoint/VIP 相关偏移拟合成因果 actuator delay。 |

### 目标热质流拓扑（边状态不能互相冒充）

```text
天气边界 (T/RH/wind/radiation/outdoor CO2)
    │
    ├── roof vents: windward + leeward + insect-net resistance + leakage
    │        └── one candidate dry-air mass flow
    │              ├── sensible enthalpy: outdoor air ↔ main air
    │              ├── water-vapor mass: outdoor air ↔ main air
    │              └── CO2 mass: outdoor air ↔ main air
    │
    ├── cover/glass: shortwave transmission/reflection/absorption
    │        ├── longwave exchange ↔ sky/outdoor, indoor air, screens, canopy, floor
    │        ├── convection ↔ indoor air and top air
    │        └── condensation ↔ air water inventory + glass surface-water/latent heat
    │
    └── solar shortwave ──> cover / screen(s) / canopy / floor absorption or escape

  Main-air control volume
    ├── fixed-volume air exchange ↔ top-air volume through screen-dependent resistance
    │        ├── sensible heat + water vapor + CO2 share the same exchange flow
    │        └── screen position changes coupling; it does not create/delete air mass
    ├── convection ↔ glass / each top screen / canopy / floor / pipe
    ├── vapor ↔ canopy transpiration, fogging, surface condensation/evaporation
    ├── CO2 ↔ valve supply, canopy photosynthesis/respiration, shared ventilation
    └── PAR / shortwave energy ↔ canopy and sensors (photon flux is not heat flux)

  Top-air control volume ── convection / longwave / vapor / CO2 ──> cover and outside
    └── no independent between-screen air node unless AGC geometry/evidence requires it

  Hydronic free-run boundary: mixing-valve supply scenario → pipe-water/pipe-wall store
    └── pipe heat → main air / canopy / floor; return-water/flow data currently unknown
  Measured-pipe replay boundary: observed post-mixing-valve pipe temperature → pipe heat effect
    └── mutually exclusive with the same episode's simulated pipe-water state

  Floor / soil / crop / root-zone stores
    ├── floor/soil thermal conduction and radiation ↔ air / canopy / pipe
    ├── root-zone irrigation → water store → crop uptake/transpiration
    ├── excess root-zone water → drainage counter (metering semantics conflict by document version)
    └── crop carbon: PAR + CO2 → photosynthesis/growth; respiration → CO2 + heat

  Fogging scenario → liquid water → evaporated vapor + latent cooling; residual liquid/drainage unknown
  Side blackout screen: optical boundary coupled to own roof blackout + adjacent-compartment lighting
  State truth → sensor location/response/sampling → delayed observation → estimator correction ledger
```

图例/实现界限：上图是目标和候选边界，不表示每条边在默认运行配置中都已启用、校准或观测。共享通风、多节点热湿、shortwave、hydronic pipe、作物、fogging 和 root-zone 模块已有候选代码；逐 profile 的边闭合、参数身份、相变/辐射全链和设备实测运行仍需验收。双窗通过同一共享空气流耦合三个守恒域是本地合同要求，不是由温度/RH/CO₂残差相似就能证明的现场事实。

## 4. B0 当前差距与关闭条件

| B0 工作项 | 当前审计状态 | 关闭所需证据 | 本轮判断 |
|---|---|---|---|
| 只读基线与 V1 冻结对照 | B0 r70；24/24 发布数据哈希匹配；六队当前 V1 回放审计 r1 无超容差差异。 | 每次相关源码/数据更改后重新快照；历史产物不可覆盖；清楚标注运行源码指纹。 | 基线可复用，不等于全局 B0 通过。 |
| 字段/权限/单位/时间语义 | 已审计 83 个发布字段；69 项已有类别级权限证据，14 项权限/语义仍未闭合；无逐记录 available/read 时间。 | 未决字段逐项标成 unknown/derived/measurement 等；setpoint、VIP、physical output、metered interval/cumulative 分开；时间轴与区间边界可追溯。 | `partial`。 |
| 官方文档冲突 | 三类主要冲突留档：灌溉/排液计量口径、土壤相对介电常数单位/元数据、部分 Table 4 控制字段/列映射。 | 获取官方确认，或将矛盾语义保留为版本化情景且下游阻止静默混用。 | 不得由实现者自行裁决。 |
| 设备拓扑 | 屋顶双窗、桌下供热、双顶幕、自动联动侧幕、LED、CO₂、雾化均可从文档建立边界。 | 每种运行配置声明设备—执行器—节点/通量映射；未知有效面积/流量/材料边界保留未知或情景。 | 文档设备清单已有；配置映射未全闭合。 |
| 参数/初始状态 provenance | 活动候选参数有若干登记和来源 reconciliation；逐参数初始化、fallback、辨识组仍不完全。 | 运行实际绑定值→稳定参数 ID→单位/面积基准→来源版本→先验范围→是否可校准→初始化/fallback 全链覆盖。 | `partial`；不能以“字段有 source string”作为全部参数闭合。 |
| 运行模式/评估边界 | 实际输出回放、控制器行为回放、端到端自由运行、同化运行的软件接口已存在。 | 每份结果标明历史实测执行器、控制器/设定输入、未来天气真值或可用预报、同化校正是否启用。 | 接口存在，证据和结果不可互换。 |

**B0 不通过条件：** 任一数据列以无来源默认填充值进入控制；文档冲突被静默改写；未知可用时间默认当零延迟；配置用外部点值冒充 AGC 校准；原始数据或历史基线被覆盖。B0 `partial` 不阻止继续构建情景候选，但限制所有关于参数和预测的结论。

### 参数与情景注册的最低行模式

每个实际绑定值应能回到一条注册记录，至少有：

```text
parameter_id, value, unit, area_basis,
prior_low, prior_high, source_id, source_version,
evidence_level, calibration_status, identifiability_group,
initialization_policy, fallback_policy, affected_components
```

`prior_low/high` 允许为 null，但必须给出 null 原因（无可用范围、未适用、待确认等）；缺少范围时可做明示的 analyst stress scenario，不能把任意扫描区间标作 literature prior。参数间只可辨识乘积时，注册辨识组，例如 `effective_CdA_vent`，并冻结组成参数，避免同时自由拟合。

## 5. B1 主接口：冻结现有 V2 合同

除测试证明表达力不足外，不新增第二套 `V2Kernel`、状态容器、`FluxBundle` 或中央求解器。

```text
ControlIntent / available observations / weather
  → ClimateComputerSurrogate (only for closed-loop modes)
  → constraint arbitration
  → PhysicalCommand / CommandAfterConstraints
  → actuator stepper OR measured-output replay adapter
  → RealizedActuatorState
  → FluxContext (substep state + fixed topology + geometry + provenance-bearing parameters)
  → FluxGenerator / CompositeFluxGenerator
  → FluxBundle
  → CentralConservationSolver.advance (sole V2 physical-state owner)
  → PhysicalState + FluxLedger
  → SensorModel / ObservationQueue / estimator
  → estimate + uncertainty + separate correction ledger
```

主合同位置：

- 编排/离散事件：`greenhouse_digital_twin/core/v2_runtime.py::V2Runtime.step_interval`
- 配置/固定拓扑与求解策略：`core/v2_config.py::V2RuntimeConfig`
- 权威状态：`data/physical_state.py::PhysicalState`
- 输入、命令、执行器、观测与通量类型：`data/contracts.py`
- 上下文/生成器协议、拓扑/中央积分/账本：`climate/conservation_solver.py`
- 多物理组件拼接/所有权约束：`climate/composite_flux.py`
- 快照恢复：`core/v2_snapshot.py::V2SimulationSnapshot`
- 运行 closure/证据审计：`audit/v2_run_closure.py`

### 冻结的数据责任

| 数据 | 唯一责任边界 | 禁止混淆 |
|---|---|---|
| `ControlIntent` | 团队可写 setpoint 及当时可用输入，保留时间和来源 | 不把 VIP 当命令、不把 VIP 统一释作策略阈值 |
| `ClimateComputerFeedback` / VIP | 气候计算机只读回读；可按具体通道与 setpoint 对齐 | 不将相等性推断成内部控制器已知 |
| `CommandAfterConstraints` | surrogate/仲裁输出的允许设备命令 | 不当作设备已完成的实际状态 |
| `RealizedActuatorState` | V2 actuator stepper 的状态，或历史观测回放适配器提供的实测输出 | 同一运行不同时注入测量输出与针对同一设备状态的模拟动态 |
| `FluxBundle` | 过程模块只输出 typed rates/edges/process records/diagnostics | 不直接写 PhysicalState，不将资源剂量、PAR 和热能混为同一单位 |
| `PhysicalState`/`FluxLedger` | `CentralConservationSolver` 单次更新物理状态并记录消费通量 | 观测滤波修正不得伪装成物理边通量 |
| Observation/Estimate | SensorModel、ObservationQueue 与 estimator 管理测量和不确定性 | 控制器不得读取模拟真值或未来观测；未知 available time 不视为立即可用 |

## 6. B1 下一切片：具体文件范围

### 默认仅新增审计/实验代码，不先动运行内核

1. 新增 `experiments/build_b1_configuration_acceptance_manifest.py`：从一个明确 `V2RuntimeConfig`/pilot profile 和运行 fingerprint 生成可复现 manifest，至少登记 topology 节点与容量、初始值证据类别、几何需求、活动/禁用组件、参数绑定、执行器输入边界、expected edges、实际 ledger 观察边、积分器/步长、模型状态与晋级状态。
2. 新增 `experiments/audit_b1_configuration_acceptance_matrix.py`：按 manifest 汇总已通过、失败、场景未激活、证据未知、未实现、重复/冲突、out-of-scope，不把 inactive 误报成 pass 或 missing。
3. 输出不可变机器结果到 `docs/results/agc_b1_configuration_acceptance_<date>_rN.json`，报告到 `docs/reports/agc_b1_configuration_acceptance_<date>_rN.md`；每个结果记录代码、数据、上游 commit 和配置指纹。
4. 新测试放在现有合同对应测试文件；若只测报告生成器，则另建 `tests/test_b1_configuration_acceptance_manifest.py`。不先新增物理运行时抽象。

### 只在失败证据证明契约不足时允许的最小运行时改动

- 类型语义或 source/target 表达不足：最小扩展 `data/contracts.py`，同步 `tests/test_v2a_contracts.py` 和适配器往返测试。
- 组合器漏掉组件冲突或依赖信息：扩展 `climate/composite_flux.py`，同步 `tests/test_v2_composite_flux_generator.py`；已有 `physical_domain_id`/机制 ID 检查不能只改名重做。
- 中央更新/边界/守恒缺陷：仅修改 `climate/conservation_solver.py` 与 `tests/test_v2_conservation_kernel.py`，V1 路径另做相等性保护。
- 快照续跑差异：仅修改 `core/v2_snapshot.py` / `core/v2_runtime.py` 以及 `tests/test_v2_runtime_and_snapshot.py` 或 `tests/test_v2_b1_candidate_composition_checkpoint.py`；先产出最小失败重现。
- 拓扑或参数身份不稳定：优先配置/审计层修复；不通过隐藏字段、默认值或更改历史运行状态掩盖缺项。

### 运行时模块复用映射

| 能力 | 当前模块/测试入口 | B1 处理 |
|---|---|---|
| 双窗与共享通风 | `actuators/v2_roof_windows.py`、`climate/shared_ventilation.py`、`tests/test_v2_roof_window_actuator.py`、`tests/test_v2_shared_ventilation_flux.py` | 验收两个实际窗状态到同一候选质量流及热/水汽/CO₂派生关系；缺几何不得晋级 |
| 多节点/辐射/相变候选 | `climate/multinode_thermal.py`、`climate/shortwave.py`、`tests/test_v2_multinode_thermal_flux.py` | 按选定 profile 验 expected-edge/实际 ledger，分开报告 inactive 相变和未激活机制 |
| 加热水路 | `actuators/v2_hydronic_heating.py`、`climate/hydronic_pipe.py`、相关 `tests/test_v2_hydronic_heating_actuator.py` 与 `tests/test_v2_multinode_thermal_flux.py` | 分成实测管温回放与动态水路两种配置，不做双计热 |
| 执行器、作物、观测 | `actuators/v2_*`、`climate/canopy_transpiration.py`、`sensors/v2_sensor_model.py`、`control/v2_air_ekf.py`、`control/v2_air_ukf.py` | B1 只验证输入/状态所有权与快照；完整过程辨识和预测性能放到 B2–B7 |

## 7. B1 验收矩阵（门槛先冻结，结果后运行）

| ID | 检查 | 最低可复现证据 | 不通过解释 |
|---|---|---|---|
| B1-01 | V1/V2 状态更新隔离 | V1 六队冻结回放审计；V2 runtime stepping 的调用边界测试；记录版本/hash | 若 V2 调用 legacy updater 或 V1 行为变化，则停止 profile 评估 |
| B1-02 | 类型、单位、方向与节点 | 手算一条热边/空气边/水边/CO₂边，核对 source/target、符号和 area basis | 账本能算完不代表语义正确；错单位/节点必须 fail closed |
| B1-03 | 内部边唯一性/双端守恒 | 每条内部 edge 一次输入、两端相反符号；重复 mechanism 在配置 profile 有 conflict；外边界只记一端 | 声明式域 owner 审计不能证明未登记方程不存在，须与 expected edge 对照 |
| B1-04 | 共享空气流派生 | 同一个 `mass_flow_kg_m2_s` provenance 驱动热、水汽和 CO₂；正反梯度、零流和窗独立性 | 分别对三变量拟合的 gain 不算共享流；需报告机制 ID/流量诊断 |
| B1-05 | 相变/辐射闭合 | 水质量与潜热 `phase_change_coupling_id` 成对；短波入射/反射/透射/吸收/逃逸按分量登记 | 零激活是“未激活”，不是测试了机制；辐射分配之和有容差且不重复加热 |
| B1-06 | 边界与状态所有权 | 温度绝对零、空气/CO₂/水库存、根区/表面水、作物状态、别名字段和未知节点边界探针 | 不允许静默 clip、隐式重置或双重状态所有权 |
| B1-07 | 子步/事件与步长行为 | 事件恰在边界和子步内部；预注册 1/2/5/10 s 或 profile 可支持步长；完整日逐节点比较 | 不因残差大而事后缩步/放宽门槛；收敛失败按失败归档 |
| B1-08 | Snapshot fork/resume | 连续运行 vs checkpoint—恢复—续跑，比较下一动作、执行器、事件/观测队列、全部状态、ledger 和累计资源 | 最终气候状态相同但事件/执行器/账本不同，仍不算闭合 |
| B1-09 | 配置 closure/source fingerprint | 一个 manifest 对应一个明确 config/topology/component/parameter/data/source hash；审计所有实际记录 | `unknown`、`scenario_assumption`、`not_applicable`、inactive 各自保留，不互相覆盖 |
| B1-10 | 默认路径与晋级门 | V1 默认配置结果无非预期变化；所有候选保持 `experimental / hold` | 单元测试或数值闭合不能提升到 validated/default |

B1 工程通过门与 AGC 预测通过门分开。B1 通过只说明可在声明的候选配置内可靠生成/消费通量、更新状态和恢复运行；不证明参数可辨识、Priva 功能等价或闭环策略收益。

## 8. 执行顺序及停止条件

1. **先冻结口径：** 选定一个基础多节点 profile、一个共享通风 profile、一个含加热管状态 profile；分别登记 measured replay 与 free-run 的差别。尚未提交的官方语义问题不混进测试期内临时更改。
2. **先做 manifest 与只读审计：** 复用现有 expected-edge 规格和 closure audit，找出“不知道/未激活/冲突/未实现”具体落在哪个配置、哪个模块、哪个参数。
3. **只修有反例的合同缺陷：** 为每个运行时改动先固定失败用例和最小复现；禁止为满足目标拓扑而一次性加入所有隐藏节点或自由参数。
4. **运行 B1-01…10：** 先单机制，再配置集成；保留失败 JSON 与日志，不覆盖历史结果。
5. **重新捕获 B0/B8：** 每次源码/配置更新后刷新 snapshot、source fingerprint 与权威 gate capture；B7 已运行中的进程不修改输入文件、不在相同输出路径覆盖。
6. **B1 关闭仍需书面联合审查：** 所有选定正式 profile 对 B1 门槛均有证据；只有局部单元测试或一个温室窗口成功，状态仍为 `acceptance_open`。

运行/验证口径随 profile 一起冻结：

| 模式 | 执行器输入 | 未来温室观测 | 报告标签 |
|---|---|---|---|
| 实际执行器回放 | 历史实测窗/幕/管温/灯位等 | 可作对照，不覆写物理通量 | observed-actuator conditional replay |
| 控制器行为回放 | 历史 setpoint + 当时可得输入 | 控制器仅读当时可用记录 | controller shadow/behavior replay |
| 端到端自由运行 | 初态 + setpoint 日程 + 天气边界；之后由控制器/执行器预测动作 | 不用于状态更新 | free-run；标明未来实测天气条件或当时可用预报/情景 |
| 同化运行 | 与自由运行相同 | 由时间队列进入估计器 | assimilated estimate 与 free-run prediction 分别报告 |

时间/隔间测试使用连续时段和整隔间留出，不随机打散五分钟记录；同日天气关联不得跨训练/测试。每队分别报告，至少覆盖 5 min、30 min、1 h、6 h、24 h，并分日夜、窗/幕/加热/灌溉/照明切换；在评估集冻结前不得按测试结果回调参数。预测评估阈值在 B0 证据/用途讨论后另行冻结，本报告不虚构目标精度。

### 应暂停并复核的高风险情形

- 控制器使用了未到 `available_time` 的未来观察；
- `PhysicalState` 与同一设备/热库存存在两个权威表示；
- 通风显热、水汽、CO₂实际使用不同的流量参数却被报告为共享流；
- 供热测得管温 replay 与水路自由状态同次叠加；
- 任何 flux record 的单位、面积基准、控制体或 `mechanism_id` 无法解释；
- 把未激活路径报告为通过，或把配置值/文献点值报告为 AGC calibration；
- source fingerprint 与运行时读取的源码不一致。

## 9. 最终状态与限制

- B0：`partial`。快照和数据完整性可复用；字段语义/时间、版本冲突、参数 initialization/fallback 以及逐 profile closure 仍未全部闭合。
- B1：核心接口已存在；系统接受矩阵和跨配置/长时/恢复证据未全部关闭，保持 `acceptance_open`。
- V1：独立冻结对照路径继续运行；当前 V1 审计不代表 V2 与 V1 预测相等。
- 外部参考：GreenLight 与 Greenhouses Library 只提供结构/方程参考；其默认设备、作物、气候及材料参数不作 AGC 参数。
- 全系统：完整候选实现、参数辨识、预测验证、状态估计效果、控制策略收益分别门控；目前不宣称后三者通过。

## 10. 本轮来源

- 官方优先技术文档：`challenge documents/Greenhouse experiment technical document v20240614_2.pdf`，重点第 5–7、13–17 页。
- 版本对照：`challenge documents/Greenhouse experiment technical document v20240628.pdf`；差异参考 `docs/reports/agc_b0_document_field_crosswalk_20260930_r1.md`。
- 本地状态与接口：`docs/design/agc_b1_kernel_status_and_interface_freeze_20261001.md`、`docs/design/agc_b1_interface_design_20261001_r1.md`、`docs/reports/agc_b0_b1_execution_spec_20261001.md`。
- 参考源 registry/cards：`docs/knowledge_base/source_registry.yaml`、`docs/knowledge_base/cards/sources/greenlight.md`、`greenhouses-library.md`、`architecture.md`、`physical-flows.md`、`validation.md`。
- 固定上游归档中已核对的对应结构：GreenLight `vanthoor_2011/greenhouse_vanthoor_2011_chapter_8.json`；Greenhouses Library `Greenhouses/Examples/Greenhouse_2.mo`、`Greenhouses/Flows/VapourMassTransfer/MV_AirThroughScreen.mo`。引用仅用于状态/端口/连接边界设计，不移植默认数值。
