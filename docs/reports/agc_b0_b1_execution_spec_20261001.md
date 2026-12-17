# AGC 玻璃温室 B0 查缺与 B1 接口执行规格（2026-10-01）

状态：`B0_PARTIAL`；`B1_ACCEPTANCE_OPEN`  
模型状态：`experimental`；晋级状态：`hold`  
基线：[`agc_b0_current_snapshot_20261001_r9.json`](../results/agc_b0_current_snapshot_20261001_r9.json)，SHA-256 `87a12f4fe2e3b6103b783a314ea625fd0e1aaa6dd19c4064bdb9d54c638eb987`

## 1. 本轮结论

本文件把当前目标落到 B0 证据/差距矩阵和 B1 接口执行规格，不声称完成 B0–B8，也不启动新的物理内核重写。仓库已经具备独立 V2 通量驱动更新路径、类型化 `FluxBundle`、中央守恒求解器、执行器/通量组合器、检查点，以及共享通风和多节点热结构候选。故“V2 只是 V1 编排层”及“中央求解器尚待从零建立”均不是当前事实。

但“组件已实现”不等于“目标温室完整闭合”。V1 仍保留独立默认回放；完整设备拓扑、多域活动参数和所有源—目标边尚未逐配置验收；步长稳定和现场留出预测仍开放。B0 与 B1 因此均不能标记完成。

## 2. 前提审查：事实、解释与不能声称的结论

| 项目 | 当前证据/事实 | 审计解释 | 不可据此声称 |
|---|---|---|---|
| V1/V2 边界 | V1 `GreenhouseSimulator.step` 保持 legacy 状态更新；V2 `V2Runtime.step_interval` 由通量生成器产生通量，再交 `CentralConservationSolver` 更新 V2 `PhysicalState` | 两条路径并存；V2 是显式候选路径，不是 V1 包装器 | V2 已替代默认路径、或 V1/V2 预测等价 |
| 官方温室边界 | 两版技术文档和官方几何审计支持隔间 9.6 m × 10 m、迎/背风屋顶窗、桌下加热管、双顶部幕、遮光侧幕联动等边界；两版冲突仍登记 | 官方设备类型优先于外部通用温室；图纸可推导量需保留推导/不确定范围 | 有效开窗面积、流量系数、幕间完整空气拓扑已由文档给定 |
| 语义与时间 | 当前发布字段审计为 83 项，其中 69 项具类别级权限证据、14 项派生/未知权限未解决；无逐条 `available_time` / 控制器读入时刻 | 不得把发布网格当作零延迟可用数据；未知时间只能用情景 | 从 setpoint/VIP/输出相关时差识别出真实命令链延迟 |
| 参数证据 | 140 个当前候选配置直接参数绑定均有单位、值来源、证据级别和校准状态；逐参数初始化/fallback 元数据仍未闭合，数值先验及辨识状态覆盖有限 | 外部点值、分析者情景、官方几何锚点和校准参数必须分列 | GreenLight/Modelica 默认值是 AGC 校准值或统计置信区间 |
| 预测与控制 | 当前基线快照记录预测验收 `not_passed`；B5 门槛未通过，B7 长时多起点实验仍在运行，B8 保持 fail-closed | 控制器、估计器可作为研究候选继续开发，但应用范围必须受门槛约束 | 已恢复 Priva 内部算法、或已证明反事实控制效果 |

官方文件版本冲突（灌溉累计分钟措辞、排水单位/分母、Table 4 控制通道）保持待确认，不在本轮擅自裁决。参考项目采用固定来源版本，只用于方程/组件/端口组织设计，不覆盖 AGC 文档与观测。

## 3. 目标模块与当前实现差距

| 子系统 | 当前代码/证据 | 仍需补齐或验证 | 状态 |
|---|---|---|---|
| 数据语义与适配 | `semantic_registry.py`、AGC adapters、字段覆盖和权限审计；`ControlIntent`、VIP/feedback、实测物理输出及计量观察为不同契约 | 14 个字段权限/语义未决；三项版本冲突需确认；区间、累计和可用时间在各数据源闭合 | B0 partial |
| 控制器候选 | `V2ClimateComputerSurrogate`、规则/约束、命令分配、原因诊断及 shadow replay | 无完整原始命令发送/回读链；实测环境下跨时段命令响应留出不足；Priva 软件参数不可推断 | candidate |
| 执行器 | V2 屋顶窗、双幕、hydronic heating、LED、CO₂、fogging、irrigation actuator/stepper 已存在 | 逐设备 authority、真实命令到实现状态链、容量/资源标定、各动作和组合现场证据 | experimental |
| 共享通风 | `SharedAirflowFluxGenerator` 基于同一候选空气质量流生成热、水汽和 CO₂输运；迎/背风窗可分通道 | 有效面积/窗高/风压系数/网阻力及泄漏未充分确定；跨配置激活动作、边界与稳定性矩阵未闭合 | candidate，未校准 |
| 加热链 | 实测管温回放的 heat-effect 路径与自由运行 hydronic pipe 状态候选并存 | 水力参数、供回水边界和管路几何缺失；不得将测得管温输入与动态管路状态重复计热 | candidate |
| 热湿多节点 | 已有主空气、顶部空气、玻璃、冠层、地面/土壤、两类顶部幕等状态/通量候选；含长短波、部分凝结/蒸腾/膜水 | 官方资料未证明两层顶部幕之间需要第三个空气控制体；固定版本 GreenLight 双幕扩展和 Modelica 单幕示例均采用主空气区/幕上空气区，故不把独立幕间气腔列作已证实缺陷。侧幕是气候计算机按顶部遮光幕与邻室照明联动的遮光边界，当前缺邻室输入及侧幕实测位置，不能伪造独立执行器；其跨隔间光学/联动效应仍未建模。多次辐射反射、完整玻璃/幕面过程及隐藏状态现场证据仍不足 | experimental，结构未闭合 |
| 作物/根区 | 作物生长、蒸腾、根区水量/排液接口及候选闭合审计存在 | 矮生番茄生命周期参数、根区观测标定、蒸腾—雾化辨识、完整跨条件生长验证 | candidate |
| 传感器/同化 | V2 sensor model、观测队列、EKF/UKF 和延迟重传播候选存在；另有六队 V1 观测输出校正回放 | 记录级 available-time 缺失；隐藏温度状态弱可观测；V1 correction 结果不能替代 V2 assimilated-run 验证 | research candidate |
| 中央积分/快照 | V2 固定拓扑、类型通量、solver、事件切分、账本、快照与运行指纹已有代码和测试 | 完整候选配置逐边/逐参数闭合、全组合守恒、完整配置检查点等价、预注册步长与故障矩阵仍开放 | B1 acceptance open |
| 四种运行模式 | 实际执行器回放、控制器行为回放、自由运行和同化运行的软件边界已建 | 各模式的 AGC 运行证据覆盖不均；区分观测回放、条件预测、运行天气预报和滤波表现 | 工程接口存在；验证未闭合 |

### 当前多节点拓扑的特别限制

现有候选包括 `indoor_air`、`top_air`、`glass`、`canopy`、`floor`、`soil`、节能幕和遮光幕等节点；两层顶部幕目前共享主空气区/幕上空气区这两个固定空气控制体。官方资料没有确认幕间独立气腔，且已审查的 GreenLight 双幕扩展与 Greenhouses Modelica 单幕示例都没有第三个幕间空气节点，因此现阶段保留双空气节点是有参考依据的建模简化，不应单独记为拓扑缺陷；若后续图纸证明幕间空间需要独立热/水汽/CO₂库存，再以新拓扑版本处理。AGC 侧幕由气候计算机自动联动，团队没有可写设定值或逐记录位置；其邻室光照耦合是未观测边界，不是可由屋顶遮光幕位置替代的状态。管节点随自由运行水力候选启用。固定拓扑和显式容量/初值是正确的软件边界，但从空气温度复制隐藏节点初值仍是情景假设，不是状态观测或辨识结果。完整目标拓扑应在配置级拓扑清单中单独版本化，不能仅凭目标图推断当前运行已覆盖。

### 当前源码下的配置级开放项

本轮对 2026-10-01 当前运行包重建了基础候选 source→target 边图，并与独立 expected-edge 规格、运行配置闭合及拓扑 profile 做精确指纹联结：18/18 窗口指纹匹配；基础图有 87 类边；规格中的 61 条边在至少一个子步非零、1 条仅发出零值、3 条雾化条件边在关闭雾化的基础情景中未证明激活；未登记实际边为 0。这里的“未证明”不等于缺陷，因为本运行显式关闭了雾化。

当前全包源码指纹 128/128 匹配。机器结果为[基础边图](../results/agc_b1_multidomain_edge_graph_20261001_r1_baseline.json)、[expected-edge 审计](../results/agc_b1_expected_edge_spec_audit_20261001_r1_baseline.json)和[配置联合审计](../results/agc_b1_integrated_configuration_edge_audit_20261001_r1_baseline.json)。

18/18 配置均为 `review_required`，每个配置有同一组 16 个开放 `unknown` 标识（合计 288 个配置级 finding，不是 288 个不同物理问题）：

- 执行器/传感器情景：`agc_b7_free_run_pilot_rate_limited_actuators_v1`、`agc_b7_free_run_pilot_sensor_scenario_v1`；
- 几何：`canopy_area_m2`、`cover_area_m2`、`pipe_heat_transfer_area_m2`、`screen_effective_area_m2`、`vent_effective_area_m2`；
- 状态：`crop_biomass_kg_m2`、`root_zone_water_mass_kg_m2`；
- 候选参数：雾化组件的室内空气热容量；hydronic pipe 的 pipe-condensation transfer（同一未知参数在组件绑定和模型参数入口各登记一次）；冠层与地面的凝结、液膜蒸发 transfer 参数。

这些未知项不能靠“完整配置”声明消除。后续应逐项决定其证据类别：可由官方文档推导的几何、需要明确范围的文献/工程情景、当下不启用的机制，或真正仍未提供的观测/参数。若只因运行所需而填一个数，必须标为情景值并保留替代情景，不能将 `unknown` 改成已知或校准。

另以明确的雾化 `5 s/min` 分析者假设重复 18 窗口运行。当前源码哈希仍全部匹配；全 profile expected-edge 结果为 64 条非零、1 条仅零值、0 条未证明激活、0 条未登记；配置指纹仍为 18/18 精确匹配。基础配置和雾化假设配置仍各有 18/18 `review_required`、每配置 16 个 unknown。机器结果为[雾化假设边图](../results/agc_b1_multidomain_edge_graph_20261001_r2_fogging_hypothetical.json)、[全规格审计](../results/agc_b1_expected_edge_spec_audit_20261001_r3_fogging_full_profile.json)和[配置联合审计](../results/agc_b1_integrated_configuration_edge_audit_20261001_r2_fogging_hypothetical.json)。它证明三条雾化相关路径在这个假设输入下被激活，不证明 AGC 实际雾化输出、设备剂量或除湿/蒸腾归因。

## 3.1 参考方程核对（固定上游版本）

本轮按 source registry 固定版本查看了 GreenLight Katzin 2021 扩展定义和 Greenhouses Modelica Library 的对应流组件。GreenLight 扩展中以 `fScr = min(fThScr, fBlScr)` 表达多层幕的限流交换，并显式登记幕凝结、幕容量及潜热项；其模型定义还将主空气与幕上空气、玻璃/冠层/地面/幕状态分开。Greenhouses Library 把热、蒸汽、CO₂通量分别组织为连接组件，并提供屋顶自然通风和空气穿幕模型。两项目都支持本地“组件/状态/通量分层”的设计参考，但各自简化假设和接口并不完全相同。

重要差异：Greenhouses Library 中 `NaturalVentilationRate_2` 是单一屋顶通风形式，文档说明其研究场景不含侧窗/外遮阳；这不能直接覆盖 AGC 两组独立迎/背风屋顶窗。其 `AirThroughScreen`、`MV_AirThroughScreen` 与 `MC_ventilation` 体现的是按物理域连接的组件设计；不能仅因为类名相近就认定热、水汽、CO₂自动共享同一实际流量。GreenLight 的幕层 `fScr` 则提供了一个明确的限流组合思想。当前本地 `SharedAirflowFluxGenerator` 以同一质量流派生通风热/水汽/CO₂通量，是本地需要保留并通过候选运行验证的合同，而不是外部模型能替本地证明的事实。

可借鉴状态：GreenLight 与 Greenhouses Modelica Library 均为 `candidate`。本地复用的只是方程结构、状态定义及组件连接思想；没有复制代码或导入默认参数。局部验收应检查迎/背风独立输入、同流率派生、双幕限流方向、零流/极限条件、守恒及多个窗口的稳定性。

## 4. B1 接口设计：复用现有契约

当前权威运行路径为：

```text
ControlIntent / 当时可用观测 / 天气与扰动
  → ClimateComputerSurrogate（仅闭环候选模式）
  → ConstraintArbiter / CommandAfterConstraints
  → actuator stepper 或实测输出适配器
  → RealizedActuatorState
  → FluxContext（子步起点 PhysicalState、固定拓扑、几何、参数）
  → FluxGenerator / CompositeFluxGenerator
  → FluxBundle（typed flux + provenance/diagnostics）
  → CentralConservationSolver.advance（唯一状态更新所有者）
  → PhysicalState + FluxLedger
  → SensorModel / ObservationQueue / estimator（独立修正账本）
```

本链路已有接口位于 `data/contracts.py`、`data/physical_state.py`、`core/v2_runtime.py`、`core/v2_config.py`、`core/v2_snapshot.py`、`climate/composite_flux.py` 和 `climate/conservation_solver.py`。B1 不新增平行的状态容器、FluxBundle 或第二个中央求解器。只有配置审计证明现有契约无法表达某一守恒边、延迟或状态所有权时，才提交最小向后兼容扩展。

### 接口责任与拒绝条件

| 边界 | 输入/输出责任 | 必须拒绝或标记的情形 |
|---|---|---|
| 数据 → `ControlIntent` | 团队写入 setpoint、只读 VIP/feedback、时间/来源独立 | 不明语义不伪装成控制输出；未知可用时间不视作零延迟 |
| 命令 → 执行器 | 约束后命令与执行器状态分离；回放模式可直接提供实测实现状态 | 不把目标开度/管温等同于 realized state；迎/背风屋顶窗不提前合并 |
| 执行器 → 物理模块 | `RealizedActuatorState`、天气、拓扑、几何及带来源参数只读传入 | 观测缺失不补成“设备未动作”；情景输入须标识 synthetic/assumed |
| 物理模块 → 通量包 | 只返回类型化通量、诊断与来源；内部边标 source/target、SI 单位和面积基准 | 物理模块不写 `PhysicalState`；一份通量不可被两个组合组件重复拥有 |
| 通量包 → 状态 | 固定拓扑下由中央 solver 单次消费，生成状态和库存账本 | 错单位、未知节点、负库存、非有限值、固定空气控制体不平衡不得静默 clip |
| 状态 → 观测/估计 | 传感器模型形成有采样/可用时间的观察；滤波修正独立记账 | 滤波修正不回写伪装成物理通量；不把滤波后拟合当自由预测 |

共享通风要求热、水汽、CO₂通量可追溯到同一 `mass_flow_kg_m2_s`；仅有三种 Flux 类型并不能自动证明共用同一流率。幕间空气交换遵守同一原则。相变的水量与潜热需要匹配的 phase-change coupling。供热请求不能绕过管路/热节点路径重复直接注入空气。

### B1 下一阶段精确交付（不是重写核心）

1. 为每个被选中的运行配置生成版本化 manifest：节点/控制体、容量、初值与来源、活动模型、活动参数及其来源、几何需求、边界、执行器输入、所有 source→target 通量路径及使能条件。
2. 把目标预期边清单与实际非零通量图做配置级交叉核对；区别“本场景未激活”“无数据可证”“未实现”“重复/冲突”和“已验证”。
3. 先对屋顶窗、两幕、供热、LED、CO₂、雾化、灌溉分别做动作阶跃，再按预注册矩阵组合；同时审查单动作共享流、相变配对及资源边界。
4. 对正式选定的多节点配置固定步长、边界/状态角点和天气情景进行稳定/收敛与完整日运行；失败原样保存，不因失败事后放宽容差或默默缩步。
5. 对同一数据/时间边界分别复跑冻结 V1 与明确的 V2 配置，按节点和通量解释差异；完成连续—分段检查点逐字段等价。
6. 仅当接口证据暴露表达缺陷时才改接口；全部候选仍保持 `experimental / hold`，预测验收另行门控。

## 5. 批次优先级建议

| 顺序 | 工作包 | 关闭证据 |
|---|---|---|
| B0-a | 人工未决项与字段语义/权限/时间 | 三项文档冲突确认或继续显式待定；83 字段逐项状态无无标记空缺；未知可用时间仍受控 |
| B0-b | 参数/配置追溯 | 对选定的每一配置，运行值→稳定参数 ID→注册表行→来源版本/单位/面积基准/校准与可辨识状态/初始化/fallback 完整可追；“unknown/not applicable/missing”可区分 |
| B1-a | 配置拓扑与通量边闭合 | 运行配置 manifest + expected-edge 对照；完整固定节点和容量/初值 provenance |
| B1-b | 数值及恢复 | 手算/守恒、顺序不变、长时段、步长与边界压力、快照分段一致；无静默修复 |
| B1-c | V1 对照 | V1 冻结字段继续精确重放；V2 差异对同窗分解，不将两个不同管温边界的旧结果直接作因果比较 |
| B2/B3 | 补设备/热湿/作物遗漏过程 | 按缺边证据逐组件实现；外部方程逐式溯源并注明许可证；保持候选参数与 AGC 观测分开 |

## 6. 本轮检查与证据范围

- 最新读取的 B0 源码/数据快照为 r9；24/24 发布数据哈希匹配；正式预测验收未通过。r9 在本轮报告创建前捕获，故本报告不把自身纳入该快照。
- 2026-09-30 全仓测试为 889 项通过；本轮运行 B0 官方几何、文档版本冲突、参数元数据、B1 初态/边图、V2 中央求解器/运行时快照/共享通风/多节点热模型等定向测试 **153 passed**；`python tools/reference_kb.py verify` 为 `VERIFY OK`。
- 本轮新生成基础/雾化边图与精确配置联结后，相关 edge-graph、expected-edge 和 integrated-edge 审计回归测试另有 **12 passed**；基础及雾化运行的 128 项源码 manifest 均逐项与当前文件哈希一致。
- 当前 B7 六队×多起点长时运行仍有活动 Python 进程，检查点持续更新；本轮未停止、覆盖或重新启动它。该检查点进度是中期运行状态，不是最终验证结果。
- GreenLight 固定版本 `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f`；Greenhouses Modelica Library 固定版本 `89ae0e8097eb0751abce2013d304fa5f9c09b885`。两者 adoption 均为 `candidate`：前者用于方程/状态/出处参考，后者用于组件/连接器/热质流边界参考。未复制其代码或默认参数。

测试通过只证明本轮选定软件合同没有回归；不证明未测配置完整、参数可辨识、隐藏状态正确、Priva 等价或 AGC 留出预测有效。V1 默认路径保持，`model_status=experimental`、`promotion_status=hold`。
