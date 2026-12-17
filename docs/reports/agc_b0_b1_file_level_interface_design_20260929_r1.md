# AGC B0 执行状态与 B1 文件级接口设计

日期：2026-09-29  
适用范围：B0 基线/规格审计收口方案与 B1 后续实现设计  
模型状态：`experimental`；`promotion_status=hold`  
参考基线：[`当前工作区快照 r106`](../results/agc_b0_current_snapshot_20260929_r106.json)

## 1. 本文件回答的问题

在当前仓库事实下，B0 哪些部分已有可复核证据、哪些仍不能关闭；以及后续 B1 应如何接入现有 V2 通量驱动内核，而不重复实现中央求解器、不改变 V1 对照路径。本文是设计和审计计划，不是 B1 的新代码实现，也不把已通过的局部测试表述成物理模型验证。

## 2. 先核对提案中的前提

| 判断 | 当前证据 | 独立结论 |
|---|---|---|
| V2 只是包裹 V1 | `core/v2_runtime.py` 的 `step_interval` 独立调用通量生成器和中央 solver；`core/v2_unified.py` 路由 V2 mode runner。`core/unified.py` 仍是 V1 facade。 | 不准确。V2 中央通量更新器已实现且 opt-in；它不是 V1 wrapper。但默认/兼容入口仍是 V1，V2 尚未完成系统级晋级。 |
| 中央守恒内核仍需从零建立 | `climate/conservation_solver.py` 已有固定拓扑、状态检查、通量积分及 ledger；事件/快照路径已有相应测试。 | 不应重写求解器。需要查配置组合是否漏边/重复、长时稳定性、状态恢复，以及真实动作路径是否激活。 |
| 多节点热湿通量测试通过即完整网络闭合 | `docs/results/agc_b1_multidomain_flux_closure_20260929_r4.json` 和 r5 是所选配置/时段的 ledger 闭合；expected-edge 报告仍列有未激活结构契约。 | 不成立。账本只能证明已发出通量与所更新库存的数值一致，不能证明真实设备边界齐全、方程充分或参数已识别。 |
| 一个 Reference 队 24 小时恢复通过即全 AGC 可恢复 | [`full-day pilot r3`](../results/agc_b1_full_day_snapshot_resume_reference_pilot_20260929_r3.json) 是单队、5 秒步长、288 区间的精确恢复结果。 | 只支持该配置及事件序列。六队恢复、其它候选配置和传感器/控制事件覆盖仍需验证。 |
| 增加隐藏状态可弥补当前残差 | 玻璃/冠层/顶部空气缺少对应观测；部分自由运行在较粗步长下有顶部空气水库存跨零/高温失败。 | 新状态可作有先验的 candidate，但也增加不可辨识自由度。先完成状态/边界/积分器适用性和替代情景验证，不把拟合改善归于状态“真实”。 |

因此，B1 的正确问题不是“是否再建一个内核”，而是“如何对每个固定候选配置证明合同、拓扑、状态库存、边界、执行事件和恢复结果可审计”。

## 3. B0 状态与冻结边界

### 已有证据

- 当前工作区哈希快照为 r106，含 662 个源码/配置清单项；数据清单中的 24/24 个数据文件哈希匹配。仓库没有可依赖的 Git commit 基线，故保留哈希快照和版本化结果，不执行破坏性清理。
- V1 默认回放逐字段审计覆盖六队 42 个冻结字段，当前 `audit_pass=true`、无字段差异；其冻结结果 SHA-256 为 `0445d14a85ac30f96222e9aa6ac8b18abb9d0f6bd09a0bbcc1ecec2327b37117`。该结果是 V1 输出回归，不是 V2 等价或预测精度证据。
- 官方主技术文档 `20240614_2` 与对照版 `20240628`、发布数据、语义注册表和版本差异报告均保留。已识别的字段/单位/版本冲突继续标为待确认。
- 目前字段语义/权限审计覆盖 83 个发布字段，其中 69 个已有类别级权限证据，14 个派生/未知字段仍有字段级权限未决；逐记录 `available_time` 和控制器读取时间未发布。延迟情景不能被当成实测逐行延迟。
- 设备拓扑已记录独立迎风/背风屋顶窗、管温测点位置、顶部双幕、侧幕跨隔间影响、防虫网阻力和雾化输出不可观测等事实/未知项。
- 参数闭合审计发现：候选配置的 140 个直接参数绑定并非都具有逐项 prior、辨识、初始化及 fallback 资料；14 个登记源的 286 行参数索引也存在大量字段状态为 missing。只有明确的 `unknown` / `unavailable` / `not_applicable` 才可作为已审计缺失，不可把空字段当作已声明未知。

为使该缺口可逐项处理，最初[`参数元数据缺口登记 r1`](../results/agc_b0_parameter_metadata_gap_register_20260929_r1.json)从已有 286 行审计结果机械生成 3,387 个 `not_registered` 字段项。后续对共享通风 4 个上游种子做固定版本核对，并修复一个候选 fallback 语义问题；见[`共享通风种子参数溯源核对`](agc_b0_shared_airflow_reference_seed_reconciliation_20260929.md)。增量证据现将 52 个字段分类；最新[`参数元数据缺口登记 r6`](../results/agc_b0_parameter_metadata_gap_register_20260929_r6.json)还剩 3,335 个未登记字段项（P0 899、P1 1,755、P2 681）。原始登记仍保留且不被覆盖。`not_registered` 仍不是科学结论中的 `unknown` 或 `not_applicable`；字段频数和逐行状态可在 JSON 中复核。该登记只是 B0 工作队列，绝不表示每个缺项都该填一个数值。

### B0 仍开放，不得在此版本宣称关闭

1. 解决或正式挂起字段权限、两版文档差异及元数据冲突；保留原证据和责任/影响，不强行统一。
2. 对将要运行的每个 V2 配置输出确定性清单：节点、控制体、面积基准、热/质量容量、状态初始化、活动组件、执行器、扰动、参数绑定和每条 source→target 边。
3. 以缺口登记为任务队列，把 286 条索引行的字段逐项归类为已知值、来源待确认、未知/不可得、不适用或未登记；“未登记”保持 blocker，不自动继承来源级元数据。先审 110 条含显式值/候选值记录，再审 78 条情景范围、4 条上游参考种子，最后审参考锚点及元数据/未知项；每组按 `entry_id` 留下来源与复核轨迹。
4. 明确用于预测验证的连续日期切分、六队共同日期隔离规则、时间戳/累计计量边界和参考异常值策略；不得随机打乱 5 分钟样本。
5. B0 关闭前不得改变 V1 默认方程、控制参数、基线结果和验收阈值。已存在的 r106/r3 等结果只追加新版本，不覆盖历史快照。

## 4. B1 目标合同：复用现有 V2

```text
到达且可用的输入/事件 + 固定配置 + 当前 PhysicalState
  → actuator stepper（仅命令/执行器状态）
  → RealizedActuatorState
  → 不可变 FluxContext（子步起点状态、dt、扰动、几何、参数、拓扑 ID）
  → 组件 FluxGenerator / CompositeFluxGenerator
  → 单份 typed FluxBundle
  → CentralConservationSolver.advance（唯一物理状态写者）
  → PhysicalState + FluxLedger + 守恒/数值诊断
  → ObservationQueue / checkpoint
```

强制语义：

- 控制器仅读当时可用的观察/估计状态；不读隐藏真值。`available_time=None` 不能被解释为零延迟。
- 设备物理模型只读 `RealizedActuatorState`，不能绕过执行器直接把 setpoint 当成物理动作。
- 组件不得修改 `PhysicalState`，也不得自行做第二次积分。一个内部节点间通量在源/目标端等量反号；边界只更新模型控制体一侧。
- 同一通风空气质量流生成显热、水汽和 CO₂输运；相变的水质量和潜热一一配对；管道/水体储能与向温室散热不可重复计入。
- `resource_delta`、过程率、诊断字段不是第二套热/质量库存。物理 FluxBundle 每子步只被 solver 消费一次。
- 一次运行的拓扑固定。幕位变化只改变连续交换/辐射/阻隔关系，不创建/删除空气节点或瞬时改体积。
- V2 多节点状态不能静默压回 V1 `GreenhouseState`；V1/V2 状态更新器和结果分别保存。

## 5. 精确文件职责与后续改动顺序

以下是增量设计；没有触发具体合同缺陷前，标记为“保持不改”。不得为了整齐而新建平行的 `FluxBundle`、solver、state 或 actuator 架构。

| 顺序 | 现有文件/模块 | 后续职责与允许改动 | 明确不做 |
|---|---|---|---|
| 1 | `core/v2_config.py` / `V2RuntimeConfig` | 一个运行配置的权威序列化对象：`configuration_id`、固定 `topology_id`、内部步长、拓扑、几何、全部活动模型参数、solver 方法和 `experimental/hold`。扩展须向后兼容且进入 fingerprint。 | 不把文献默认值提升为 AGC 参数；不在配置里暗藏默认先验。 |
| 2 | `climate/conservation_solver.py` / `ControlVolumeTopology`, `FluxContext`, `FluxGenerator`, `CentralConservationSolver` | 继续作为固定拓扑合同、只读子步上下文、typed FluxBundle 的唯一积分者。只有配置审计发现某一具体状态/边无法表达时，才提出窄接口补丁及合同测试。 | 不另建第二个 solver；不允许组件直接改状态；不依据通过数值闭合就宣称网络完整。 |
| 3 | `climate/composite_flux.py` / `FluxComponentBinding`, `CompositeFluxGenerator` | 组合有依赖顺序的设备通量片段；保留 `exclusive_flux_domains` 作声明级早期拦截；配置级 source→target 审计独立检查未声明的物理重复/漏边。 | 不把声明域不冲突当作方程不重叠证明；不将诊断/资源总量并入库存流。 |
| 4 | `core/v2_runtime.py` / `V2Runtime.step_interval` | 保持事件边界切段→执行器状态→FluxContext→bundle→solver→ledger 的权威单步路径；根据测试缺口补确定性/失败诊断，不变更状态所有权。 | 不调用 V1 kernel；不自动减小时间步掩盖失败；不重排到先更新状态后生成权威通量。 |
| 5 | `data/physical_state.py` / `PhysicalState` 与 `data/inventory_state.py` | 继续承载节点温度、干空气/水/CO₂/表面水库存和作物库存；新增字段只在现有映射无法区分一个有明确控制体的新库存时提出。新增隐藏状态必须有显式初始化策略和快照往返测试。 | 不以 0 填补未知；不把观察值/估计值和隐藏真值合并。 |
| 6 | `core/v2_snapshot.py` / `V2SimulationSnapshot` | 保存物理状态、执行器、保持命令/扰动、控制器、事件队列、观测队列、随机态、资源累计、传感器记忆及运行指纹；加跨模式/配置的拒绝恢复测试。 | 不与 V1 `SimulationSnapshot` 合并格式；不允许 mismatch 静默恢复。 |
| 7 | `core/v2_modes.py`, `core/v2_closed_loop.py`, `core/v2_unified.py` | 保持四类运行入口语义：实际执行器回放、控制器行为回放、端到端自由运行、同化运行。补齐输入权限/未来数据访问测试和模式报告字段。 | 不把实测未来窗位/管温塞进自由运行；不将实测未来天气条件预测写成运行预测。 |
| 8 | `core/unified.py`, `core/simulator.py` | 继续作为 V1 冻结兼容轨道。任何默认切换必须另行评审、跑 V1 回归、提供可逆迁移和用户明确决策。 | 本阶段不重写 V1、不改 V1 默认模型/阈值/历史结果。 |
| 9 | `audit/v2_run_closure.py`, `audit/v2_topology_profile.py`, `experiments/audit_v2_six_team_full_day_snapshot_resume.py` | 扩展为配置级“声明清单 vs 实际通量边”审计、活动参数来源闭合、六队与多配置可复跑审计；产物写新路径并记录脚本/源码/数据 hash。 | 不静默覆盖历史 JSON；不把零通量或未激活边当作已验证机制。 |
| 10 | `tests/test_v2_*` 与 `tests/test_v1_*` | 以先验合同测试保护现有接口，再逐项增加手算边界、单动作、组合配置、步长和恢复测试。 | 不靠放宽容差、改变 acceptance threshold 或事后缩步消除失败。 |

### 单个通量的最小记录契约

已有 `FluxBundle`/`FluxRecord` 类型继续作为唯一物理边界；至少要能从记录或其父 bundle 追溯：`category`、数值、SI 单位、面积基准、源节点、目标节点、符号约定、组件、机制、物理域、计算来源/方程版本、证据等级、激活条件。相变热/质量对具有共同关联 ID。只有字段确实缺失且阻碍配置审计时才扩展 `contracts.py`，并同时新增 JSON 往返、单位/节点拒绝、solver 一次积分和快照测试。

## 6. 配置级“设备—边界—状态”检查输出

每一个被审计的配置至少导出以下章节/JSON 字段，键集合应可确定排序并稳定复现：

1. `run_identity`: configuration/topology/runtime fingerprint、运行模式、团队、日期范围、软件/源快照。
2. `state_inventory`: 每个状态名、控制体/节点、单位、容量或库存类型、初始化值/范围、初始化证据等级、观测性标签。
3. `active_components`: 组件 ID、版本、启用条件、输入所有权、输出 flux domain、参数绑定 IDs。
4. `active_parameters`: parameter name/value/unit/area basis/source entry/source version/evidence/prior/calibration/identifiability/initialization/fallback；未知与不适用要有显式 status。
5. `declared_edges`: 预期 source→target、物理域、通量类别/单位、机制、激活条件、来源、测试 ID。
6. `observed_edges`: 当前运行里实际发出的边、非零/零计数、带符号方向、端点库存净变化，以及是否仅为诊断/资源记录。
7. `edge_reconciliation`: `observed`、`zero_only`、`not_activated`、`missing_under_activated_conditions`、`unexpected` 五种状态；不把 `not_activated` 自动判作缺陷或通过。
8. `conservation_and_numerics`: 每节点能量/干空气/水/CO₂残差、非负性、状态越界、最大值/发生时间、步长/失败退出；报告不得只保留最终温度。
9. `replay_resume`: 连续和分段恢复的 PhysicalState、账本、观测队列、执行器、控制器和资源累计差异。

## 7. B1 验收矩阵（实现前固定，不许事后改门槛）

| 层 | 必测用例 | 通过证据 | 当前限制 |
|---|---|---|---|
| 合同/手算 | 单节点已知热率；两节点内部传热反向守恒；气体/水/CO₂库存边界；记录顺序置换 | 解析手算与 solver 结果在预先指定浮点容差内；顺序置换逐字段一致 | 当前已有合同测试不覆盖所有新组合配置 |
| 状态/快照 | JSON round trip；连续 vs 事件切段恢复；事件刚好位于边界；队列、sensor memory、controller/actuator state、resource total | 恢复指纹匹配且下一步结果逐状态/账本相等 | 24h、5s、Reference 队已有一次通过；15/30s 压力场景失败必须记录 |
| 执行器单动作 | 两屋顶窗分别阶跃；两层幕；加热；LED；CO₂；雾化候选；灌溉/排液 | 实际状态与唯一预期通量路径一致；资源账与物理库存无双计；未观测雾化明确标 scenario | 真实命令历史/若干实际输出通道不可用；合成阶跃不等于现场响应验证 |
| 组合拓扑 | 预注册代表性昼夜、幕切换、窗差异、供热+通风、灯+作物、CO₂+通风、雾化+通风、灌溉/排液 | 活动边集合与预期边逐项对账；内部边守恒；外边界只记一次 | 配置级多域审计仍开放；不能全排列穷举时需登记覆盖矩阵 |
| 步长/稳定 | 0.5/1/5/15/30s 或由已登记允许范围选定；极端温度/湿度/风/动作边界 | 收敛指标在实验前锁定；不稳定需报告最先失败时刻/节点，不自动缩步 | 当前已知长日 15/30s 失败，所以不能宣布固定步长普遍稳定 |
| V1 回归 | 六队 V1 冻结输出和哈希；不触碰基线输出 | V1 逐字段相同或明确未运行；所有新生成文件不覆盖历史结果 | V1 精确回放已通过；不能代表 V2 预测质量 |
| 现场数据评价 | 按日期连续留出；同一共同日期在六队同步留出；六队逐队报数，至少温度、RH/VPD、CO₂及实际可用执行器 | 5m/30m/1h/6h/24h 分层指标、日夜/动作类别、缺测/异常留存率；条件天气与运行天气分开 | 先需冻结字段和预测时刻信息；发布延迟不可分配到记录 |

未预注册某层阈值时，只能报告数值、失败和敏感性，不可事后声称“通过”。预测指标阈值应由使用目的/观测噪声/B0 决定，而不是本文件临时拍定。

## 8. 文献参考如何进入设计

| 参考 | 可借鉴事实/架构 | 对本地的限制 | 本地状态 |
|---|---|---|---|
| GreenLight pinned commit `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f` | 方程、状态含义、方程—论文出处登记、整体过程方程组织 | 默认参数/热区和控制不是 AGC 真值；移植时重写公式并逐单位/控制体验证 | `candidate`，用于方程与 lineage |
| Greenhouses-Library pinned commit `89ae0e8097eb0751abce2013d304fa5f9c09b885` | Cover/Canopy/Floor/Pipe/Screen 等组件边界和热/水汽/CO₂端口组织 | Modelica组件/求解器不直接进入 Python 核心；材料和几何不是 AGC 参数 | `candidate`，用于组件/端口比较 |
| AGC 本地文档、数据与语义/验证记录 | 官方拓扑、字段权限、发布值、冻结 V1 与本地验证证据 | 缺失项仍是 unknown；不得由外部参考覆盖 | 权威本地证据 |

本阶段只借鉴结构和方程来源，不复制外部实现代码；许可信息以固定来源注册表与归档 LICENSE 哈希为准。以上来源都不能证明 AGC 隐藏状态、Priva 内部算法或现场未观测动作。

## 9. 立即执行顺序与产物

1. 以 r106 为审计快照起点，按不可覆盖策略刷新 B0 证据索引；将字段未决、参数 metadata missing 和文档冲突各自列为有 ID 的开放项。
2. 选择**一个参考固定配置**与有限代表性候选配置矩阵；为各自生成配置闭合 JSON（状态/参数/边/边界/运行身份）。不要先修改物理方程。
3. 对参考固定配置执行连续与 checkpoint 恢复对照；再对六队代表日及执行器激活配置逐步扩展。15/30 秒既有失败作为失败案例保留，不能通过临时改步长删除。
4. 完成配置级 expected-edge reconciliation 后，再决定 contracts 是否需要最小扩展；改动前后均保留 V1 冻结回归。
5. 对 B1 通过的配置只表述“该合同/场景下工程与数值性质通过”。只有独立留出自由预测过联合门槛后才讨论模型晋级。

### 本次不做

- 不继续向现有热结构追加土层/幕上空气/玻璃/冠层状态；新节点属于后续 B3 候选，不是 B0/B1 接口设计的替代工作。
- 不改变 V1、V2 默认选择、参数、验收阈值、数据或历史实验结果。
- 不宣称 B0 已完全关闭或 B1 已完成。

## 10. 结论

最有价值的现有资产是已可 opt-in 的 V2 typed flux + central solver + event/checkpoint 路径，以及可复跑的 V1 冻结对照；最主要的差距已从“缺求解器”转成 B0 未决语义/参数元数据和 B1 配置级完整性、长时数值边界、多动作覆盖。当前决策是复用接口、先把运行配置变成可审计对象，再按有限矩阵补证据；V1 保持冻结对照，V2 与所有外部方程候选保持 `experimental/hold`。
