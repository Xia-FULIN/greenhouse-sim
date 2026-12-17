# AGC 玻璃温室 B0 复核与 B1 接口实施规格

日期：2026-09-18  
范围：按最新目标文本复核当前工作树、冻结基线、AGC 官方文档和已有验证记录；给出 B1 下一阶段文件级实施规格。  
性质：B0 证据审计与设计交付；本轮不改物理方程、控制器参数、原始数据、V1 默认路径或验收阈值。  
状态：`B0_partial_maintained; B1_central_kernel_exists_system_acceptance_open`  
模型状态：`experimental`; 晋级状态：`hold`

## 结论

当前版本不是“只有 V1 包装层”，也不是“完整机理数字孪生”。V2 已有独立 `PhysicalState`、类型化 `FluxBundle`、`FluxGenerator`、中央守恒求解器和 `V2Runtime.step_interval`；正常 V2 步进不调用 V1 气候更新器，也不把 V2 状态写回 V1。现有 B1 实现因此应被视为真实可运行的候选内核，而非接口草图。

但中央求解器实现了其当前拓扑与已编码通量的状态积分，不等于 AGC 全设备拓扑、所有过程的物理闭合、所有先验配置的数值稳定性、完整运行快照或预测性能已经通过验收。当前多节点稳定性矩阵为 60 个合成运行中 38 个完成、22 个因状态边界被拒；这是离散稳定/边界证据，不代表实际温室稳定性。时间验证 24 小时筛查也显示多变量结果混合，不能晋级模型。

主要缺口不再是“从零建立中央求解器”，而是：完整而不伪造初值的 AGC 拓扑、每个活动参数的来源与配置绑定、跨热/水汽/CO₂/辐射/根区的逐机制账本、候选配置覆盖的稳定包络、端到端检查点恢复，以及 V1 冻结对照。

## 证据等级和基线

- 冻结 V1：沿用 `docs/results/agc_b0_baseline_manifest_20260917.json`。该清单没有 Git commit 基线，采用 SHA-256 清单、未变的 V1 默认配置和回归测试冻结；不能把它重写成“当前代码整体冻结”。
- 官方文档：指定的 2024-06-14 PDF 当前 SHA-256 为 `785423fbe8b1244a00af56b362461dcdbd621c87567b0c9847b5731e323e1ebf`，与基线清单相同。基线记录的设备/版面核对页为 5–7、14、16、17；本次文本复核确认页 5–7、14–16。2024-06-28 版本继续并列审计，冲突不自动消解。
- 数据：沿用 `docs/data_manifest.json` 及 2026-09-17 基线中 24 个数据文件的哈希匹配记录；本轮未修改数据。要做新的“当前哈希再核验”仍应运行正式 manifest 审计脚本，不从历史记录推断未发生变化。
- V2 现状：`docs/results/agc_b0_b8_current_state_reaudit_20260918.json` 记录 509 项全套测试通过及本轮之前的专项测试；本次设计审查没有重跑完整 4 分钟套件，后续任何代码改动均须重新运行。
- 外部参考：GreenLight 和 Greenhouses Modelica Library 均为候选参考。仅借鉴状态/方程溯源和组件/端口边界；外部参数不视为 AGC 标定值，GPL/AGPL 实现不进入本地核心。

## B0：目标模块—当前实现差距矩阵

| 目标边界 | 当前事实/证据 | 状态 | 未闭合项与归属 |
|---|---|---|---|
| 数据语义：measurement、setpoint、VIP、设备输出、计量、扰动 | `schema_map.json`、`agc_p0_confirmation_matrix.json`、typed data contracts 及时间/字段审计已存在 | 部分完成 | 活动字段注册、版本冲突、available-time 缺失和 schema 冻结后变化仍需统一治理；B0 |
| 控制意图→候选气候计算机→约束命令 | `ControlIntent`、`ClimateComputerSurrogate`、`CommandAfterConstraints` 与 shadow replay 存在 | 候选接口/影子路径存在 | 不代表复原 Priva；完整设备优先级/联锁及真实命令时间链未证实；B4 |
| 屋顶通风执行器 | 数据分开记录 leeward/windward；独立执行器/共享通风候选存在 | 部分候选 | 不能将背风窗解释为侧窗；几何、压力系数、防虫网压降、泄漏仍未知；B2/B5 |
| 加热 | 官方资料称管道在栽培台下，管温传感器位于混水阀后；V2 有阀门/等效管路热容量候选 | 部分候选 | 供回水、流量、完整管道几何与混水阀动态缺；当前不能称为恢复真实水力系统；B2/B3 |
| 幕布/侧幕 | 两种可移动顶幕；侧遮光幕由顶遮光幕及相邻隔间照明联动；已有幕状态和部分多节点换热候选 | 部分候选 | 顶幕光学/长波/渗透、幕间空气与侧幕真实状态/邻间输入不完整；B2/B3/B4 |
| 雾化 | 官方最大压力量 660 g m⁻² h⁻¹，脉冲限制后最大实际量 220 g m⁻² h⁻¹；由湿度亏缺设定间接影响；仓库审计显示实际执行状态未确认 | 不完整 | 不得用湿度残差反推每时刻雾化量；候选脉冲及潜热/未蒸发水账本待接入；B2/B5 |
| CO₂ | 官方阀最大 7.5 g m⁻² h⁻¹；观测为每日归零的累计开启分钟；已有剂量/库存候选 | 部分候选 | 不是直接质量流传感器；完整逐记录动作和阀门标定缺；B2/B5 |
| LED/遮光联锁 | 官方 LED 连续调光范围与夜间遮光要求明确；存在 LED 候选 | 部分候选 | 电功率、PAR、非 PAR、灯体热分配须独立登记；夜间联锁应进入 B4；B2/B4 |
| 灌溉/排液/根区 | shot、累计排液、部分传感器语义与根区库存候选存在 | 部分候选 | 两版文档计量分母/语义差异须保留；水力参数、含水率真值和排水关系不足；B0/B3/B5 |
| 热湿/作物网络 | 玻璃、幕、空气节点、冠层/作物、地面、凝结及蒸腾有局部候选 | 未闭合 | 不是完整连接拓扑；隐藏节点不可观测；辐射反射/吸收、水膜、空气质量、根区耦合账本不完整；B3 |
| V2 中央状态更新 | `V2Runtime.step_interval` 生成 bundle 并调用 `CentralConservationSolver.advance`；V1 独立保留 | 核心实现存在，系统验收开放 | 配置覆盖、完整 AGC 拓扑、稳定包络、跨事件 checkpoint 与冻结 V1 对照未全通过；B1 |
| 观测/估计 | `ObservationQueue`、传感器响应、EKF/UKF 候选与校正账本存在 | 研究候选 | 官方数据库延迟不是逐记录可用时间；隐藏状态可观测性和无泄漏留出不足；B6 |
| 四种运行模式/预测 | 观测输出回放、shadow replay、短自由运行及 24 h 条件预测实验存在 | 部分实现/验证 | 条件未来天气不可称为业务可用预测；24 h 温湿 CO₂表现混合且样本源少；按模式与 split 分开报告；B7 |
| 虚拟闭环/MPC | 有规则代理/候选接口 | 未达到实施门槛 | B5–B7联合门槛通过前不报告控制收益；B8 |

### 官方拓扑与当前边界

官方资料支持的是屋顶迎风窗与背风窗两组、栽培台下加热管、脉冲雾化、CO₂阀、顶层透明节能幕和遮光幕、由相邻隔间及顶幕策略自动联动的侧遮光幕、LED。传感器包含作物高度抽气测量盒（没有幕上测量盒）、混水阀后管温、累计 CO₂ 开启时间、灌溉 shot 和累计排液等。文档给出了部分设备容量/操作约束，但不提供足以唯一确定热/质量流方程的完整有效面积、空气控制体、传热面积、阀门瞬态及隐藏表面温度。

因此，完整目标可以通过候选拓扑、参数先验和多情景继续工程实现；“模块已经写出”与“该模块由 AGC 数据识别/验证”必须分开陈述。未知节点不得静默复制空气温度或置零来冒充已知初值。

## B1：接口现状和下一批精确实施规格

### 现有主链（已实现）

```text
PhysicalState + 固定 ControlVolumeTopology
  + GeometryAndControlVolume + 扰动 + CommandAfterConstraints
      → ActuatorStepper.advance
      → RealizedActuatorState
      → FluxContext / FluxGenerator.compute
      → FluxBundle
      → CentralConservationSolver.advance
      → 新 PhysicalState + ledger / residuals
```

`SimulationSnapshot`（V1）和 V2 的版本化快照结构可序列化多类运行状态；候选组合 checkpoint 测试已覆盖一个明确的 10 组件配置、600 秒连续 vs 300+300 秒恢复以及逐子步通量相等。但这不证明每种拓扑/配置、所有外部持有者及长期随机/传感器/事件运行均完整恢复。

### 冻结的职责合同

1. 设备、控制器、观测器只能读取其权限范围内的信息；控制器不得直接读取 simulator 的隐藏真值。
2. 执行器步进器拥有执行器动态并输出带来源的 realized state；它不更新温室状态。
3. 每个 action-effect/过程模块只读 `FluxContext`，输出 `FluxBundle` 分量或经组合器合成的 bundle；禁止直接修改 `PhysicalState`。
4. 求解器是物理状态和守恒库存唯一写入者；bundle 内部节点交换以成对 source/target 表达，同一物理交换不能被两个生成器重复发出。
5. unknown 参数/初值保持显式 unknown 并使不适用配置拒绝启动；不得以零、默认外部温室值或状态截断暗中替代。
6. 任何 candidate 仅在显式 configuration id 下启用；默认继续冻结 V1，且不因工程测试通过改变 `experimental / hold`。

### 文件级变更与验收顺序

| 子批 | 目标文件 | 允许改动 | 验收与失败处置 |
|---|---|---|---|
| B1.1 活动配置闭合 | `greenhouse_digital_twin/core/v2_runtime.py`、`greenhouse_digital_twin/data/contracts.py`、各 generator/stepper 配置导出 | 只补齐配置清单/稳定参数 ID/运行指纹覆盖缺口；先以审计确定实际缺口，不重写已有合同 | 删除/改动任一活动参数必须改变 fingerprint；缺 provenance 的正式候选配置拒绝或标记不可用于验证；新增配置审计 JSON |
| B1.2 拓扑与初始化注册 | `greenhouse_digital_twin/data/physical_state.py`、拓扑定义所在模块、`greenhouse_digital_twin/data/agc_evidence.py`、配置构造器 | 固定 topology schema 与每节点 capacity/inventory/初始化策略校验；未知温度/库存不准隐式生成 | 每个状态节点恰有一个容量/库存所有者；多余/缺失节点都明确报错；新增初始化矩阵，禁止复制温度伪装实测 |
| B1.3 逐机制通量 ledger | `greenhouse_digital_twin/climate/conservation_solver.py`、`greenhouse_digital_twin/data/contracts.py`、`greenhouse_digital_twin/climate/*flux*.py` 及现有 generator tests | 以现有 `FluxRecord`/`FluxBundle` 追加机制 ID、配对交换审计或报告层；除发现明确 bug 外不在此批改方程 | 针对通风、蒸腾、凝结、辐射、管路、根区分别做源/汇符号与库存差审计；内部交换总和为零；同一机制 ID 不可重复记账 |
| B1.4 稳定性包络 | `experiments/run_v2_b1_multinode_stability_matrix.py`、对应测试及 `docs/results/` | 扩展先验角点/候选拓扑矩阵，记录失败首个越界节点、输入通量和 dt；不通过裁剪规避失败 | 所有候选配置/边界场景按预注册表运行；失败保留并分类；不把通过的合成矩阵写成 AGC 稳定证明 |
| B1.5 checkpoint 完整性 | `greenhouse_digital_twin/core/v2_runtime.py`、snapshot 定义、`tests/test_v2_b1_candidate_composition_checkpoint.py` | 如测试发现持有者遗漏，再加字段/协议；优先验证现有版本化快照，不复制另一个 snapshot 模块 | 在命令、天气、观测、收获/管理事件前后拆分运行；所有内部状态、queue、actuator、controller、random、resource ledger 与每步 bundle 均确定性相等 |
| B1.6 V1 并行对照 | 现有 V1/V2 adapter 与 replay tests、`docs/results/` | 仅加只读对照实验和报告；不得重写历史 V1 结果/阈值 | V1 默认/旧配置回放基线重现；V2 允许因不同方程而不同，差异逐通量解释；未知字段不得强行映射 |
| B1.7 汇总门槛 | `docs/results/agc_b0_b8_current_state_reaudit_20260918.json` 的后续版本及新报告 | 生成带代码/数据/配置哈希的证据包，更新批次状态 | B1 只有配置闭合、拓扑有效、账本闭合、恢复确定性、稳定性失败有界和 V1 对照报告全部可审时，才可标为“工程验收通过”；预测门槛仍单列 B5–B7 |

### 禁止提前做的改动

- 不重写 V1 主路径，不把 V2 候选默认化。
- 不同时无限制调整 controller 与 physical 参数以拟合同一段轨迹。
- 不为让积分“稳定”而静默 clip 温度/库存或删除失败场景。
- 不将 2024-06-28 与 2024-06-14 文档差异自动合并。
- 不将 GreenLight/Modelica 的默认参数、状态初值、控制器逻辑声明为 AGC 真值。
- 不将 509 项测试或守恒 residual 小解释成预测验证通过。

## 下一步执行门槛

下一批应先实现 B1.1/B1.2 的只读覆盖审计和显式校验测试，再进入机制账本；原因是参数身份和状态初始化决定后续守恒/稳定性结果是否可解释。预计先交付：活动参数清单 JSON、候选拓扑初始化矩阵、缺 provenance/未知初值拒绝测试、B1.3 逐机制 ledger 的具体缺项清单。发现缺失再做最小代码改动，保持 V1 冻结。

数据预测结论、滤波效果和模型晋级不属于本规格的工程验收。当前 B7 单源 24 h 筛查在不同预测跨度及变量上结果混合；模型依旧 `experimental / hold`。

## 来源

- 本地优先证据：2024-06-14 AGC 技术文档（workspace 外路径记录于基线清单，SHA-256 如上）、`challenge documents/Greenhouse experiment technical document v20240628.pdf`、`docs/data_manifest.json`、`greenhouse_digital_twin/data/schema_map.json`、`docs/results/agc_p0_confirmation_matrix.json`。
- 当前实现：`greenhouse_digital_twin/core/v2_runtime.py`、`greenhouse_digital_twin/climate/conservation_solver.py`、`greenhouse_digital_twin/data/contracts.py`、`greenhouse_digital_twin/data/physical_state.py`、`greenhouse_digital_twin/core/snapshot.py`。
- 当前汇总审计：`docs/results/agc_b0_b8_current_state_reaudit_20260918.json`、`docs/reports/agc_b0_b1_architecture_reconciliation_20260918.md`、`docs/results/v2_b1_multinode_stability_matrix_current_r1.json`、`docs/results/agc_v2_b7_temporal_free_run_screen_20260918_r4.json`。
- 参考仓库固定版本与许可状态见 `docs/knowledge_base/source_registry.yaml`；只作候选结构/方程参考。
