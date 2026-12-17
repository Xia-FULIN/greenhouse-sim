# AGC 玻璃温室数字孪生 B1 接口设计 r1

日期：2026-10-01  
状态：接口设计基线；B1 验收开放；模型 `experimental` / `promotion_status=hold`。  
目的：在既有独立 V2 通量内核上冻结责任边界，为 B2/B3/B4/B6 继续建模提供可审计接口；不另建第二个状态更新器。

## 1. 设计判断与边界

仓库当前并非“只有 V1 包装层”：V2 已有 `PhysicalState`、`V2Runtime`、typed `FluxBundle`、`CentralConservationSolver`、执行器 stepper、观测队列和快照路径。当前问题是目标设备拓扑、运行配置通量闭合、状态边界、跨配置数值验证及现场预测验证尚未全部通过。因此本设计冻结并补足契约，不以接口重写代替验收。

本接口面向 AGC 公开资料和数据能支持的功能模型。它不声称恢复 Priva 内部源代码、参数或未公开联锁。设备/作物/传感器模块可实现完整的候选机理，但每个缺测量、外部先验、初始化情景和未辨识状态必须带 provenance；“模块已实现”和“模型已验证”是两个独立状态。

## 2. 两条相连但不可混责的运行链

### 控制—物理链

```text
Crop/operation goals + schedules
  → Data/clock/hold adapter
  → ControlIntent (setpoint, VIP/feedback, source and availability times kept separate)
  → ClimateComputerSurrogate (only in controller-replay/free-run modes)
  → ConstraintArbiter + interlocks
  → CommandAfterConstraints
  → actuator state transition OR measured realized-state adapter
  → RealizedActuatorState
  → process/physics FluxGenerator(s)
  → FluxBundle
  → CentralConservationSolver (sole PhysicalState updater)
  → PhysicalState + FluxLedger
```

### 观测—估计链

```text
PhysicalState truth (simulation-internal only)
  → SensorModel (location, response, bias/noise, sampling)
  → Observation {physical_time, sample_time, available_time, interval}
  → ObservationQueue / delay-aware replay
  → StateEstimator
  → Estimate + covariance + correction ledger
  → controller/predictor reads only information available at controller_read_time
```

禁止控制器直接读取模拟器隐藏真值。模拟真值可用于离线误差分析，不可作为控制器输入。未知 `available_time` 必须显式选择延迟情景或拒绝控制闭环，不能默认为零延迟。

## 3. 契约所有权

| 契约 | 建议责任与最小内容 | 明确禁止 |
|---|---|---|
| `ControlIntent` | 目标设定、VIP/气候计算机反馈、团队写入值分别存；各带变量 ID、值、单位、物理/采样/可用时间、来源与语义状态 | 把 VIP 当设备命令；把团队 setpoint 当实际执行值 |
| `CommandAfterConstraints` | 控制器输出经联锁、权限、限位及故障仲裁后的设备命令；带原因码和控制模式 | 物理模型自行重新解释控制优先级 |
| `RealizedActuatorState` | 实际窗位、幕位、管温/供热实现量、灯、CO₂、雾化、灌溉等状态；回放输入注明观测来源 | 用设定值/目标值替代实际状态；缺测静默填零 |
| `PhysicalState` | V2 权威节点温度、干空气/水/CO₂/根区等库存；所有状态有固定控制体、单位和初始化来源 | 设备模型或估计器绕过中央 solver 改写真值状态 |
| `FluxBundle` | typed rates/edges/processes；每项有单位、面积基准、source/target、component/mechanism、phase-pair、证据来源、诊断 | 通过一个未类型化“增益”在多个平衡式中重复计数 |
| `FluxLedger` | 中央 solver 对本子步实际消费通量的不可变记录，支持守恒检查和重算 | 把估计器校正写成物理通量 |
| `Observation` / `Estimate` | 测量位置与方程、采样/可用时间、协方差/质量标志；延迟观测按 sample-time 修订历史 | 将滤波后贴合称为自由运行预测性能 |
| `SimulationSnapshot` | 下一步继续运行必需的状态、执行器、控制器记忆、队列、时钟/事件、积分配置、随机状态及来源指纹 | 只保存气候状态而宣称闭环运行可恢复 |

现有实现优先复用 `data/contracts.py`、`data/physical_state.py`、`core/v2_runtime.py`、`core/v2_config.py`、`core/v2_snapshot.py`、`climate/composite_flux.py` 与 `climate/conservation_solver.py`。只有测试证明这些类型无法表达必需语义时，才做最小、向后兼容扩展。

## 4. 过程模型的插件边界

每个设备/过程模型接受只读 `FluxContext`（子步起始状态、固定拓扑、天气与扰动、`RealizedActuatorState`、有来源的参数和时间步），返回 `FluxBundle` 或其中有类型的通量记录及诊断。它不拥有或推进 `PhysicalState`。物理热节点和空气分区在一次 episode 内固定；幕位改变交换系数/光学边界，不改变控制体库存造成瞬间质量跳变。

拟纳入的模块清单：

| 模块 | 应表达的候选过程 | 关键证据边界/拒绝条件 |
|---|---|---|
| 迎风/背风屋顶窗 | 独立开度/速率/限位、有效开口、风压+浮力、泄漏、防虫网阻力 | AGC 精确面积/流量系数缺失时用成组先验情景；两窗不能提前合并 |
| 加热系统 | 混水/供水边界、管水/管壁储能、管—空气/冠层/地面换热 | 实测混水阀后管温回放与自由运行管路状态互斥，避免重复供热 |
| 节能幕/遮光幕/侧幕 | 分层光谱、长波、空气交换、缝隙、位置动态与联动 | 两层顶幕独立；侧幕联动按文档/情景来源区分；无材料数据不能声称已校准 |
| LED | 调光/功率、PAR/NIR/非光子能量及灯体储热 | 不套用 HPS 默认热分配；电功率与辐射输出各自有边界 |
| CO₂ | 供应/剂量、节点混合、作物交换、通风损失 | 计量区间/累计量与瞬时流率分开，避免双计 |
| 雾化 | 脉冲、液滴蒸发、空气水汽、潜热、未蒸发水/排液 | 未观测实际输出只能是运行情景，不按湿度残差逐时自由拟合 |
| 作物/冠层 | 吸光、光合/呼吸、气孔与边界层、蒸腾、叶片能量 | 矮生番茄参数采用可追溯先验；蒸腾与雾化的补偿不可据轨迹拟合拆分 |
| 地面/土壤/栽培台/玻璃/幕面 | 热容量、传导、对流、长短波、表面水与凝结潜热 | 隐状态初始化先验保留不确定性；相变水量和潜热成对记账 |
| 根区与灌溉 | 输入水、根区库存、吸水、排液及延迟 | 介电代理量不得未经标定直接当体积含水率 |
| 传感器 | 位置、测量方程、响应、偏差/噪声、采样和通信延迟 | 设备惯性、传感器惯性、数据可用延迟分别建模 |

只有官方资料确认且处于模型边界内的园区级锅炉/CHP/储热设备才展开；否则作为有单位、有约束的供热/能源边界，不虚构上游设备拓扑。

## 5. 共享通量和守恒不变量

1. 对固定控制体，空气交换由同一干空气质量流产生显热、水汽和 CO₂输运；不得分别拟合三个通风增益。统一流率保留窗、泄漏和幕间交换来源分解。
2. 内部节点边 `i→j` 的一条交换由 solver 在两端记相反符号；不允许组件再发反向副本造成双计。
3. 短波入射能按透射、反射、节点吸收、外逸闭合；灯具电能与光子辐射/热分配不能重复加入。
4. 蒸腾/雾化/凝结/膜水必须满足质量库存与相变潜热配对；水分质量状态推进后再由状态方程换算 RH/VPD。
5. 加热路径遵从水体/管体能量边界到节点热流，不可把同一供热请求再直接注入空气。
6. `NaN/Inf`、负绝对温度、负质量库存、拓扑外节点和未知单位应 fail closed；不通过 clip 隐藏越界。空气 RH 上限作为配置化数值/物理边界，当前默认 105%，越界报告原始量及压力，不裁剪水。
7. 求解器只消费一个事件切分后的子步 bundle。改变内部步长或边顺序用于数值检验；不得通过事后缩步/放宽阈值把失败改写为通过。

## 6. 四种运行模式与比较口径

| 模式 | 设备输入 | 控制器 | 观测/估计器 | 用途 |
|---|---|---|---|---|
| 实际执行器回放 | 历史 realized actuator 数据 | 关闭或 shadow only | 可选观测但不得覆盖物理通量 | 设备作用→环境响应评估 |
| 控制器行为回放 | 历史 setpoint、当时可用气候状态/天气 | surrogate 开启 | 只读当时可得观测 | 设定/反馈→命令行为评估 |
| 端到端自由运行 | 初态、setpoint 日程、天气边界 | surrogate 开启 | 不用未来温室观测纠正 | 累积自由运行验证 |
| 同化运行 | 与自由运行相同 | 按估计状态运行 | 延迟感知更新、独立 correction ledger | 在线状态估计及后续预测起点 |

预测结果须标为条件预测（未来实测天气）或运行预测（当时天气预报/情景）；滤波后拟合单独报告。连续日期留出与隔间留出分开，六队逐队报告；同一日期天气关联不得跨训练/测试泄漏。建议保留 5 min、30 min、1 h、6 h、24 h 时距及夜间、幕切换、开窗、供热、灌溉、光照切换分层。

## 7. 参数、观测与状态估计契约

参数至少登记 `parameter_id/name, value, unit, area_basis, low/high prior, source/version, evidence_level, calibration_status, identifiability_group, initialization_policy, fallback_policy, affected_modules`。`unknown`、`not_applicable`、`missing_measurement`、`scenario_assumption`、`documented_prior`、`AGC_calibrated` 不得合并。可辨识参数若只约束乘积（例如有效面积×流量系数），只报告该组合，不声称分别识别。

观测支持 `physical_time, sample_time, available_time, controller_read_time, interval_start/end, interval_boundary_convention, timezone, sensor/location, quality`。未知 available time 必须用明确的 0/5/10/20/30 分钟与概率延迟情景；相关时差不自动等于因果设备延迟。

滤波器仅估计在现有传感器下具备可观测性依据的状态；先固定物理参数，隐藏玻璃/幕/冠层温度保持先验传播和协方差。迟到观测须缓存并重传播或标记近似；区间电量、CO₂剂量、排液用区间观测方程。每次校正记录等效热/水/CO₂变化，但不写入 `FluxLedger`。EKF 可作首个非线性基线，再以 UKF 对照，不预设其能修复结构错误。

## 8. B1 实施与验收合同

本设计不要求把已有 V2 接口从头实现。B1 先验收当前内核：

- 各目标配置导出版本化 manifest：固定节点/控制体、容量、初值与 provenance、活动过程/参数、几何、边界、执行器状态、全部 source→target 边及条件。
- expected-edge 与实际 ledger 精确联结。`scenario inactive`、`activation unproven`、`unimplemented`、`duplicate/conflict`、`observed nonzero` 分开；情景子集审计范围外的边明确标为 out-of-scope，而非未登记错误。
- 单动作阶跃与边界测试分别覆盖两组屋顶窗、两层幕、加热、LED、CO₂、雾化、灌溉；随后才做组合动作。执行值来自历史回放时标 `measured`，合成动作标 `synthetic/scenario`。
- 物理验证包括两节点手算、内部边双端抵消、同流率派生热/水/CO₂、相变质量—潜热匹配、辐射闭合、非负库存/RH、零风/零温差/窗口关闭、内外反转、步长和边顺序敏感性、完整日运行。
- 同一边界运行冻结 V1 与指定 V2，差异分解到状态、节点与通量；连续/分段 checkpoint 恢复逐字段比较。V1 回放兼容不等于 V1/V2 预测等价。
- 报告每项通过的代码/测试/配置覆盖，不因工程测试通过晋级模型。正式预测门槛另行冻结，并使用未参与开发的连续时间段/隔间验证。

## 9. 当前未闭合项

- 83 个发布字段中仍有 14 项权限/语义或证据未决，官方文档仍有版本冲突；不可用时间戳未发布。
- 窗有效几何/压降、完整供回水水力、幕间独立空气腔、幕/玻璃/冠层温度以及雾化实际输出证据欠缺。
- 隐藏节点先验不能替代 AGC 测量；模型参数补齐不能反向改变数据含义。
- B1 当前源 RH fail-closed 审计和共享候选通量证据是局部软件/结构证据；全配置 B1 验收、长时数值门槛和预测验收依然开放。

## 10. 关联文件

- 当前接口事实与冻结边界：`agc_b1_kernel_status_and_interface_freeze_20261001.md`
- 当前实现/差距与执行规格：`../reports/agc_b0_b1_execution_spec_20261001.md`
- 目标与 B0–B8 路线：`agc_mechanistic_digital_twin_target_and_roadmap_20261001.md`
- 类型契约：`agc_greenhouse_v2a_contracts.md`
- 来源/参数 registry：`../knowledge_base/source_registry.yaml`、`../knowledge_base/parameter_evidence/`

