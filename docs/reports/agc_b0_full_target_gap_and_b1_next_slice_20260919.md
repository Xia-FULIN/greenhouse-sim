# AGC B0 完整目标差距矩阵与 B1 下一切片规格

日期：2026-09-19  
状态：`B0_PARTIAL`；B1 独立通量驱动路径已存在，集成验收仍开放；本轮状态—拓扑预检切片通过软件测试；模型 `experimental / hold`

## 本文目的与结论

把最新完整数字孪生目标落到当前仓库和 AGC 比赛温室的真实边界上，并为后续一个可验证的 B1 工程切片锁定接口、修改范围和验收条件。本文是规格/审计补强，不代表完整物理网络已经实现，也不把参考项目的假设转写成 AGC 实测事实。

需纠正两种容易造成返工的说法：

1. “V2 只是包裹 V1”只适用于 `UnifiedGreenhouseModel` 的兼容路径；仓库另有独立 `V2Runtime → FluxGenerator → CentralConservationSolver → PhysicalState` 路径。B1 工作应补齐配置级拓扑闭合和组合验收，而不是再造第二个中央内核。
2. “模块文件/状态字段已存在”不代表比赛设备拓扑、方程网络、参数来源、状态初始化或预测表现已验收。特别是通量类型系统本身不能证明不同设备没有重复计能，也不能证明热、水汽、CO₂共用同一通风质量流。

## 证据层级与冻结约束

证据顺序：官方 `20240614_2` 文档 → 发布数据/字段元数据和本地数据清单 → 当前实现与审计结果 → 固定版本 GreenLight/Greenhouses Library → 分析者先验。`20240628` 与优先版本冲突时并列保留，未解决前不自动合并字段语义。

V1 默认路径和历史产物继续只读冻结；当前已知 `schema_map.json` 相对 2026-09-17 基线有冻结后变化，不能通过改写旧 manifest 消除差异。原始数据、既有切分和历史回放结果不因本规格修改。候选继续 `experimental / hold`。

## 官方设备—当前实现—目标差距

| 设备/边界 | 官方可确认事实 | 当前实现（仓库代码） | 未闭合项与下一验证 |
|---|---|---|---|
| 迎风/背风屋顶窗 | 两组独立屋顶窗；发布数据有分开的实际位置 | `actuators/v2_roof_windows.py`、`data/v2_agc_replay.py`、`climate/shared_ventilation.py` 有分路状态/候选通风 | 独立命令链、各自速率/限位/开度到有效面积映射仍须闭合；有效面积、流量/风压系数和网阻未知。先做逐通道动作到账本测试，再做候选几何敏感性；不把背风窗改成侧窗 |
| 防虫网/泄漏 | 文档给出网孔尺寸；未给压降系数 | 共享通风候选与泄漏项存在 | 网阻与泄漏不能从未知项伪装成测值；注册可辨识组合/情景，验证零风、零温差、仅泄漏边界 |
| 加热/混水/管路 | 管道在栽培台下；水温测点在混水阀后 | `actuators/v2_hydronic_heating.py`、`climate/hydronic_pipe.py`、`climate/pipe_heat.py` 有等效热水/管道候选 | 测得的混水后温度不等于供水命令、管流量或回水温度；混水动态、水容量/流量/几何未知。禁止“加热请求直接注入空气”的重复路径；做水/管储能和向多个接收面的守恒账本 |
| 顶部节能幕、遮光幕 | 两层顶部幕；幕位受控制接口约束 | `actuators/v2_screens.py`、`climate/multinode_thermal.py` 有独立执行器及部分辐射/交换候选 | 两层光学、长波、渗透和凝结/再蒸发网络不完整；需明确每股交换和表面水库存所有权及开闭幕组合测试 |
| 侧遮光幕/邻室 | 自动联动邻室照明策略，比赛团队不可独立控制 | 无可直接回放的实测侧幕位置/完整联动响应 | 只能作为显式跨隔间边界情景，不能创建可写执行器或默认“跟随顶部幕”；需邻室输入可用性/未知策略分支 |
| LED | 顶部可调光灯具，遮光联锁有文档约束 | `actuators/v2_led.py`、`climate/led_effect.py`、`climate/shortwave.py` | 电功率、PAR、非PAR、长波/对流分配及灯体热惯性需来源和参数边界；不得照搬 HPS 热分配。太阳+灯的反射/吸收/外逸需闭账 |
| CO₂ | 以阀门累计开启时间计量，午夜复位；存在控制设定/测量边界 | `actuators/v2_co2.py`、`climate/co2_effect.py`、资源适配器 | 累计阀时不是瞬时质量流；缺实际质量流/剂量率时保留情景，CO₂施放、通风、作物吸收分别记账 |
| 雾化 | 脉冲—暂停限制；团队通过湿度亏缺设定间接影响；未确认发布实际输出 | `actuators/v2_fogging.py`、`climate/fogging_effect.py` 有候选 | 不允许按湿度残差逐时反推雾量；雾化水量、蒸发比例、液滴/表面滞留须情景化并配对潜热/水量 |
| 灌溉/排液/根区 | 文档版本对灌溉计数语义、排液分母有冲突；固定单次灌水量等事实须按版本引用 | `actuators/v2_irrigation.py`、`climate/irrigation_effect.py`、`crop/root_zone_balance.py` 和数据适配器存在 | 字段语义未确认前分版本保存；根区容积、基质水力、排液滞后及传感器代理映射未辨识。先保证区间计量与根区库存转换不混用 |
| 玻璃/地面/幕面/空气分区 | 主空气测量在冠层高度；没有幕上空气测量；表面温度未观测 | `PhysicalState`、`ControlVolumeTopology`、`climate/multinode_thermal.py`、`structure_models.py` 提供候选节点/通量 | 完整固定节点拓扑和每节点容量/初态/边界通量尚未对实际配置闭合；隐藏状态采用先验情景并保留不确定性，不称为已观测/已辨识 |
| 作物 | 比赛为矮生番茄，温室有作物/根区观测 | `crop/*`、`climate/canopy_transpiration.py`、`vanthoor_crop.py`、`crop_growth.py` | 冠层能量、吸光、蒸腾/潜热、光合/呼吸/生长及根区耦合须避免同一碳/水/热过程重复计入；品种/管理参数不能由高秆番茄默认值替代 |
| 传感器/通信 | 数据采样、设定复制和延迟有文档级描述，但无逐记录真实 available-time | `sensors/v2_sensor_model.py`、`ObservationQueue`、`core/v2_closed_loop.py`、EKF/UKF 候选存在 | 观测位置/响应/采样/available-time/控制读取时间需分开；未知可用时间不能按零延迟或未来数据处理；迟到观测重传播和滤波修正账本未验收 |
| 园区上游能源 | 当前比赛边界对部分能源供给系统信息不足 | 以供热/电力/气体作为边界输入 | 除非官方拓扑确认且影响研究边界，不虚构锅炉、CHP、储热罐内部状态；标明边界测量/情景及其可用时间 |

上表中的代码“存在”是静态实现事实，不是模块全部通过耦合试验的结论。实施记录应继续以具体配置、通量记录和验收样本为证据。

## 固定拓扑与状态所有权

目标 V2 每次运行采用固定节点集合；幕位置改变连接/交换系数，不新增、删除或突然重分配空气体积。候选完整节点可包括 `main_air`、依实际幕布隔断定义的上部/幕间空气、`glass`、`energy_screen`、`blackout_screen`、`canopy`、`floor_or_soil`、`pipe_water`、`root_zone`。只有配置中启用且给出状态、容量/库存、单位和初始化证据的节点才参与积分；未启用节点不能以零容量或复制主空气温度冒充完整拓扑。

| 对象 | 唯一所有者 | 禁止事项 |
|---|---|---|
| 设定/目标与通信保持 | Data Adapter / `ControlIntent` | 不将 VIP 或实测输出写成设定 |
| 候选控制器内部积分量、模式和决策解释 | Climate-computer surrogate | 不读取隐藏真值；不声称恢复 Priva 私有逻辑 |
| 仲裁后物理命令与执行器动态 | Constraint Arbiter / actuator stepper | 物理模型不反写命令；实测输出不能覆盖自由运行后续动作 |
| 环境、作物、根区及表面库存 | V2 `PhysicalState` | FluxGenerator/设备模块不直接修改状态 |
| 物理过程 | 各 FluxGenerator 组件；通过唯一 `FluxBundle` 汇总 | 单一过程不得多组件重复记账；内部流两端符号相反 |
| 状态积分与守恒残差 | `CentralConservationSolver` | 禁止组件私自积分或静默 clip；失败须定位通量和节点 |
| 观测、区间计量、可用时间与滤波改变量 | Sensor/ObservationQueue/Estimator ledger | 滤波修正不混入物理通量；区间量不转瞬时量 |

核心运行链：`ControlIntent → ClimateComputerSurrogate → ConstraintArbiter → PhysicalCommand → ActuatorStepper → RealizedActuatorState → FluxGenerator(s) → FluxBundle → CentralConservationSolver → PhysicalState`。观测链为 `PhysicalState truth → SensorModel → sampled/available observations → ObservationQueue → estimator/controller-visible state`；truth 仅供模拟器诊断，不直接进入控制决策。

## 参数与假设登记要求

每个活动参数绑定稳定 `parameter_id`，至少记录 `value_or_unknown`、单位、面积/质量基准、先验范围、来源/版本/定位、证据等级、适用范围、校准状态、可辨识参数组合、初始化策略、影响模块、替代情景、验证状态。来源等级至少区分：官方测量/官方规格、数据派生、固定上游文献先验、分析者情景、unknown。

若数据只约束例如 `C_d A_eff`，登记和报告该有效组合，不同时自由拟合 `C_d` 与面积并宣称二者已辨识。跨队共享参数优先共用；隔间差异需要可追溯的几何/设备/管理依据。观测器过程噪声不作为未建模能量/质量源的替代品。

已知的 B0 未关闭项包括：全配置而不只是指定 profile 的参数来源绑定；所有字段权限/单位/面积基准/时间/回退语义的冻结；文档版本冲突确认；屋窗、管路、幕材、雾化和根区未知参数的边界化。指定六队回放 profile 的活动参数追溯报告只证明该 profile 覆盖，不能外推为全仓参数覆盖。

## 四种运行模式与评估切分

1. `actual_actuator_replay`：实测实现状态输入，检验设备作用到环境；不是命令响应辨识。
2. `controller_behavior_replay`：环境/天气实测，设定及当时可用观测输入，后续设备状态由模型生成；用于检验候选控制行为。
3. `end_to_end_free_run`：初始状态、设定日程、扰动输入；未来执行器必须由候选控制链生成，严禁回灌未来实测设备输出。
4. `assimilated_run`：自由运行加外部观测按 available-time 同化；同时报告滤波前、滤波后和修正账本。

预测气象分成“未来实测天气条件 hindcast”和“起报时可用预报/明示情景”两类；气象记录没有 available-time 时不得把回顾性完美天气描述成运行预测。数据切分采用连续时间段与隔间留出，六队分开报告；同一天跨队天气关联需保留在同一折。评估至少包含 5 min、30 min、1 h、6 h、24 h，以及预先定义的昼夜和动作场景。已看过全季后才冻结的窗口应标为回顾性切分，不称 untouched test。

当前证据已有六队 24 h 实测动作条件回放和分层诊断；它们未关闭另三种模式、prospective weather、隔间留出或完整端到端验证。模型预测与工程测试仍分开判定。

## B1 下一工程切片：配置闭合审计与拒绝路径

当前接口继续沿用 `V2RuntimeConfig`、`PhysicalState`、`FluxContext`、`FluxGenerator`、`FluxBundle`、`ControlVolumeTopology`、`CentralConservationSolver`、`V2SimulationSnapshot`。下一切片优先实现“拓扑/活动参数/初态闭合审计”，不新增节点方程，不增加滤波或控制复杂度：

### 目标输入/输出

- 输入：一个明确 `V2RuntimeConfig`、拓扑、参数注册表、初态、FluxGenerator 绑定、ActuatorStepper 绑定、传感器/事件配置和固定步长。
- 输出：不可变 `RunClosureAudit`（或等价机器报告），逐节点、逐参数、逐组件通量域、逐外部边界列出 `closed / documented_prior / scenario_assumption / unknown / conflict / invalid`，带来源引用和拒绝原因。
- `unknown` 允许出现在审计报告中，但不得被当作数值进入活动积分；只有显式选择并记录的 `scenario_assumption` 可进入候选运行。物理必需而缺值的容量、状态或通量域必须在积分开始前失败。
- 审计报告进入运行指纹/结果 metadata；审计本身不得修改状态或参数。

### 建议精确修改范围

1. `greenhouse_digital_twin/core/v2_config.py`：扩展规范化配置导出/闭合摘要，不替换现有配置接口。
2. `greenhouse_digital_twin/climate/conservation_solver.py`：只在缺少统一公开校验入口时抽取拓扑/状态闭合校验；中央积分失败语义不放松。
3. 新增 `greenhouse_digital_twin/audit/v2_run_closure.py`：纯函数审计配置、初态、活动参数及组件独占通量域，区分 `unknown` 与显式情景值。
4. `greenhouse_digital_twin/core/v2_runtime.py`：运行首步前调用审计；invalid 项 fail-fast，允许情景的来源和状态写入结果/快照指纹。
5. `greenhouse_digital_twin/core/v2_snapshot.py`：仅在闭合报告影响恢复语义时纳入 schema/指纹；旧快照兼容性需单独测试，不覆盖历史快照。
6. 测试：优先扩展 `tests/test_v2_conservation_kernel.py`、`tests/test_v2_runtime.py`、`tests/test_v2_snapshot.py`、`tests/test_v2_composite_flux.py`；新增 `tests/test_v2_run_closure_audit.py`。

以上是下一切片候选范围。开工前应根据现存校验函数和配置序列化能力删减重复职责；不可为了新增审计类而复制一套状态/拓扑定义。

### 预先固定的验收

- 活动初态漏掉必需节点、热容量/空气体积无效、未知节点引用、单位/通量域重复声明：首个物理积分前给出节点/字段级错误。
- `unknown`、官方值、文献先验和分析者情景在机器输出中保持不同证据标签；unknown 不被零填充或静默改为先验。
- 同一配置重复审计得到确定性相同摘要和指纹；改变参数来源/数值/拓扑/通量生成器配置会改变相关指纹。
- 审计拒绝时状态、执行器、控制器和事件队列均不发生部分推进。
- 审计通过后用现有解析/守恒测试和快照恢复测试证明中央求解器/恢复语义未回退；V1 默认回放与冻结基线保持独立。
- 测试通过只关闭该工程切片的接口门槛，不自动晋级模型，不代表拓扑真实或参数已校准。

## 完成状态与边界

本报告完成了 B0 目标映射和 B1 下一切片规格。它没有修改物理方程、控制器、原始数据、schema map、冻结 manifest、历史结果或模型晋级状态。下一实施片应从配置闭合审计和拒绝路径开始；若现有接口已能满足某一项，应优先补测试/报告，不重复实现。

## 2026-09-19 对完整目标建议稿的现状复核

用户建议稿中的差距表作为目标描述有用，但部分“当前版本”陈述已过时，按源代码核对后不能直接当作现状：

- `UnifiedGreenhouseModel` 确实是 V1 兼容编排门面；但它不是唯一运行路径。独立 `V2Runtime` 已执行 `actuator step → FluxGenerator → FluxBundle → CentralConservationSolver → PhysicalState`，因此“V2 仍只是包装 V1、常规路径先改状态后记录通量”不适用于这条 V2 路径。
- 独立迎风/背风屋顶窗状态和共享通风候选已存在；上一轮端到端合成测试把两路命令、各自执行器输出、共用热/水汽/CO₂通风流及中央更新连起来。尚未证明的是 AGC 窗位控制策略、真实有效面积或通风参数已识别。
- 多节点回放已组合共享空气流、多节点热湿与表面相变、短波、冠层蒸腾、作物碳交换和管温驱动换热；但这不等于完整设备/作物闭合。现有集成回放明确排除 CO₂施放、雾化、灌溉/根区动态及部分表面水延迟过程。
- CO₂施放、雾化和灌溉的单独候选组件代码虽存在，历史回放不能因此把它们当成实测动作：CO₂累计阀时不是质量流，雾化实际输出未观测，灌溉字段还存在文档版本语义冲突。后续只能在证据语义闭合后接入回放，或以清晰标注的情景运行。
- 多节点网络已有玻璃、上下空气、冠层、地面、幕布的候选状态及部分换热/相变过程；仍需核对特定 AGC 配置的固定拓扑、活动节点容量和初态来源，不能据“状态字段已存在”声称节点网络完整。

因此下一工程切片应收敛为“运行闭合审计”：复用 `V2RuntimeConfig.fingerprint`、组件 `configuration_payload()`、`ControlVolumeTopology` 与 `CentralConservationSolver.validate_state()`，补齐它们没有表达的参数证据等级、活动组件/通量域缺项和显式情景标记；审计失败必须发生在有状态组件推进之前。不得复制第二份拓扑定义或重复实现已有状态预检。当前环境本轮无法执行 pytest（已配置 Python 环境没有 pytest 模块，`uv run pytest` 也找不到 pytest 可执行文件）；上一轮记录的全套回归结果为 547 passed，但本轮不将其冒充为刚刚复验。

仍有一处基线风险：无可用 Git commit 可充当历史冻结点，且 `schema_map.json` 存在已知冻结后哈希变化。新报告不能消除此历史差异；数据和基线复核需使用既有 manifest 并将异常单列。

## 2026-09-19 B1 状态—拓扑预检实施记录

- `CentralConservationSolver.validate_state()` 现可独立检查活动热节点状态、空气节点库存集合及与聚合库存闭合、表面水节点集合和初始库存的有限性/非负性；`advance()` 复用同一校验，避免预检与积分校验分叉。
- `V2Runtime.step_interval()` 在任何事件应用、执行器步进或通量生成之前运行上述校验。非法多节点初态因此不会触发有状态的候选组件，也不会产生部分推进。
- 新增多空气节点缺少库存的回归案例，断言 actuator stepper 与 flux generator 调用数均为零。
- 定向回归：77 passed；全仓回归：546 passed。测试证明的是当前配置的运行前拒绝行为与软件回归，不证明所有参数来源已注册、不证明 AGC 拓扑/参数已辨识，也不关闭 B1 整体验收。
- 修改代码：`greenhouse_digital_twin/climate/conservation_solver.py`、`greenhouse_digital_twin/core/v2_runtime.py`；测试：`tests/test_v2_runtime_and_snapshot.py`。V1 默认路径、冻结基线和物理方程未改。

## 2026-09-19 屋顶窗控制到共享通风集成复核

进一步核对确认，聚合窗位到两组屋顶窗的转换已有显式 opt-in `RoofWindowCommandAllocator`，配置携带来源和候选证据等级；未配置时不会静默把 aggregate command 当成两个独立实测命令。带 leeward minimum setpoint 的控制代理则生成 leeward/windward 两个字段，且 windward 与 aggregate ventilation demand 相同属于候选分配规则，不是 AGC 内部算法事实。因此该处不修改生产控制代码，也不把等位分配改为默认。

新增 `tests/test_v2_closed_loop_runtime.py::test_independent_roof_window_commands_reach_shared_airflow_and_central_solver`，将可用 leeward 设定、温度观测、代理决策、显式两窗命令、执行器动态、共享空气流热/水汽/CO2通量和中央更新串成一次闭环候选测试。测试明确使用 synthetic 几何和执行器速率；检查最终两窗实现位置分别为 75%/50%，共享空气质量流诊断存在，且三类交换通量均由该共享流生成。定向组合 30 项通过；随后全仓回归 547 passed。该结果证明软件链路连接，不证明窗位分配或通风参数已由 AGC 数据识别，也不构成自由预测验证。

## 2026-09-19 运行闭合审计首片实施

- 新增 `audit/v2_run_closure.py` 的只读 `V2RunClosureAudit`：复用 `CentralConservationSolver.validate_state()`；逐项记录热节点/空气库存结构闭合、几何证据状态、显式 `parameter_registry` 中的来源/单位/证据，以及 flux/actuator/sensor 组件配置声明。`unknown` 保留为 `None` 和 `unknown` 标签，不补零、不推断校准。
- `V2Runtime.step_interval()` 在事件、执行器和通量推进之前构建审计；结果以 `closure_audit` 返回。审计 schema 版本纳入 runtime fingerprint，审计摘要指纹写入 checkpoint（旧快照无此可选字段仍可读取，未改变既有 schema）。审计报告是追溯信息，不拥有状态、参数或拓扑。
- `V2RuntimeConfig.closure_policy` 现支持 `report_only` 与 opt-in `require_parameter_evidence`。严格策略会在执行器/通量推进前拒绝已注册但有非空活动值、同时缺来源/单位/证据或存在冲突的参数；明确标记为 scenario 或文献先验的数值可运行，`None + unknown` 的禁用参数不会被当作活动数值拒绝。严格模式仍不是注册完整性证明：若活动组件漏报了整个参数绑定行，现阶段还不能对所有运行配置保证发现。
- AGC 多节点共享通风回放已启用 `require_parameter_evidence`，并将首个运行闭合审计摘要写入团队结果。`tomatonuts` 固定起始索引、单区间只读 smoke replay 完成：审计收集 166 条参数记录，其中 106 条显式情景、56 条文献/参考先验、4 条 `None` 的禁用未知参数；严格门槛通过，整体审计仍为 `review_required`（其余几何/运行组件证据待闭合）。这只是一个团队、一个区间的接口检验，不是模型验证。
- 审计参数绑定格式适配、strict policy、checkpoint JSON 解冻修正后，本轮完整全仓回归 `551 passed in 383.34s`。定向参数/配置/续跑组合也通过；单队单区间真实数据 smoke replay 另行完成。该软件回归不等于物理预测验证或审计状态晋级。
- 当前修改未触及 V1 方程、AGC 原始数据、历史回放或模型晋级状态；仍为 `experimental / hold`。B1 的机器审计/拒绝路径只部分完成；还需参数注册全面覆盖、必需项 strict gate、组件通量域完整性、快照恢复后审计一致性，以及修正后的完整回归。

## 2026-09-19 参数绑定覆盖审计补充

- 闭合审计递归检查物理组件 `configuration` 中的活动数值参数路径，并与该组件的 `parameter_bindings.local_model_field` 对照。漏登记会生成 `parameter_binding_coverage=invalid`；`require_parameter_evidence` 在执行器和通量组件运行前拒绝该配置。报告模式只记录差距，不改写配置或推断参数来源。
- 新增合成测试：报告模式保留缺失路径；严格模式拒绝缺失绑定并断言通量生成器尚未调用。`tests/test_v2_run_closure_audit.py` 定向测试 6 项通过。
- 实际 AGC `tomatonuts` 固定起始索引 0、单区间 smoke replay 完成，状态 `completed`；6 个参数覆盖项均无遗漏，整体闭合状态仍为 `review_required`。检查期间发现共享通风配置把历史 `leakage_coefficient_m_s` 作为 `leakage_velocity_factor=None` 时的有效回退值，但此前未单独登记；现已添加独立候选参数绑定。冠层的 `vapor_resistance_cap_reference_choice` 是已登记参数的诊断别名，审计不再将其误判为第二个运行参数。
- 该覆盖检查只针对组件导出的数值配置，不证明组件清单、单位换算或物理方程本身正确。当前差异仍处 `experimental / hold`；单区间 smoke 和工程测试均不是 AGC 预测验证。最终全仓回归 `553 passed in 379.70s`，`compileall` 与 `git diff --check` 通过。实际 `reference` 团队两区间严格回放状态为 `completed`；仍仅为软件链路回归，不是 AGC 预测验证。

## 2026-09-19 B1 组件通量契约闭合审计

- 复用 `CompositeFluxGenerator.configuration_payload()` 的组件清单与既有 `exclusive_flux_domains` / `declared_flux_categories`，审计组件 ID、缺失域/类别、类别值、组件内重复域和跨组件域冲突；未另建第二套物理域注册表。
- 报告模式逐项呈现 `flux_component_contract` finding；严格模式在状态执行、执行器推进和 flux `compute()` 前拒绝不完整声明。非 Composite 的简单 FluxGenerator 没有组件清单时不被误套复合契约。
- 新增两个审计测试，分别验证缺类别会形成 `invalid` finding、严格策略在组件 `compute()` 调用数为零时拒绝。审计/CompositeFluxGenerator/运行时快照定向回归 42 项通过。
- AGC `reference` 单区间严格 smoke 完成；审计列出 6 个 flux component contract findings，6/6 无 invalid；总审计仍为 `review_required`（几何、初态和候选参数仍有待审证据），模型保持 `experimental / hold`。该 smoke 不是物理预测验证。
- LED 吸收 PPFD 聚合器是上下文变换组件：它有明确的 requires/provides driver 边但不产生物理 FluxBundle 记录，不需要伪造 exclusive flux domain。审计按此明确结构角色区分 `context_transform` 与 `physical_flux`；无域且无上下文边的组件仍为 invalid。LED 实际两区间及步长覆盖用例在角色规则修正后通过。
- 新增上下文变换组件例外测试；定向审计/CompositeFluxGenerator/运行时快照测试 43 项通过。最终全仓回归 `556 passed in 378.32s`，`compileall` 和 `git diff --check` 通过。此结果只表示当前 B1 工程切片回归通过，不证明候选物理过程经 AGC 预测验证。

## 2026-09-19 B1 快照恢复审计边界

- `V2Runtime.checkpoint()` 现在针对快照实际保存的最终 `PhysicalState` 重新生成闭合审计指纹，不再复用上一段起始状态的审计摘要。
- `V2Runtime.resume()` 在事件、执行器和通量推进前重新审计序列化状态，并要求快照中的闭合指纹与当前状态一致；缺失或篡改指纹会拒绝恢复。配置、拓扑、积分步长和运行时指纹检查仍保持不变。
- 新增测试覆盖：正常快照恢复、快照指纹对应最终状态、篡改指纹的前置拒绝；包含 AGC 日历续跑的定向组 29 项通过。
- 本次改动后的全仓回归为 `557 passed in 379.01s`，`compileall` 与 `git diff --check` 通过。该证据关闭的是快照边界的软件一致性缺口，不是隐藏状态可观测性或 AGC 预测验证。

## 2026-09-19 B1 上下文驱动依赖审计

- 在已有 CompositeFluxGenerator 组件声明基础上，审计 `provides_context_drivers` 与 `requires_context_drivers`：检查 provider/consumer 字段形状、重复 provider、重复 requirement、同组件同时提供并依赖同一 driver、缺失 provider 和依赖循环。
- 合法的无物理通量上下文变换组件仍标记为 `context_transform`；它必须通过显式依赖边连接到 provider。没有物理域且没有上下文角色的组件继续判为 invalid。
- strict 模式在任何组件 `compute()` 前拒绝依赖图不闭合；合成缺失 provider 测试验证调用次数为零。定向审计和 CompositeFluxGenerator 测试 27 项通过。
- AGC `reference` 单区间 strict smoke 完成，6 个组件契约均无 invalid。全仓回归 `558 passed in 380.39s`，`compileall` 与 `git diff --check` 通过。该改动关闭的是配置依赖审计缺口，不代表候选物理参数或模型预测已验证。

## 2026-09-19 B1 热节点参数证据对照

- 热节点审计现在区分“结构上存在且有正容量”与“容量参数具有可追溯证据”。前者记录为 `structural_status=closed`，后者单独使用 `status`、`evidence_level` 和 `parameter_binding_status` 表示；因此节点存在不再被误报为参数来源已闭合。
- 对 AGC 多节点候选配置，`glass`、`canopy`、`floor`、`soil`、`thermal_screen` 和 `blackout_screen` 的拓扑容量能够与组件参数绑定按字段和值对照，并保留其情景假设或文献先验标签。它们仍不是 AGC 测量或校准结果。
- `indoor_air` 与 `top_air` 的容量由控制体/空气体积派生，当前没有独立的参数绑定来源，审计明确保留为 `status=unknown`、`parameter_binding_status=missing`，不补零、不自动套用外部默认值。
- 实际 `reference` 单区间 smoke 仍为 `completed`，总体审计为 `review_required`；定向 29 项通过。该修正只改善证据表达和审计可追溯性，不改变 V1 默认模型、候选参数数值、物理方程或 `experimental / hold` 状态。

## 2026-09-19 B1 初态来源接入运行审计

- V2 运行闭合审计现在读取 `PhysicalState.diagnostics` 中已有的初态来源标记，并在热节点/空气库存 finding 中分别输出 `structural_status`、`status`、`initialization_status`、`initialization_origin`、`initialization_source` 和 `initialization_evidence_level`。
- 因此，“库存键存在”不再等价于“初态来源已闭合”：主空气温度可标记为观测转换，主空气库存因依赖分析者几何仍标记为情景假设；顶部空气温湿/CO₂库存和隐藏温度明确标记为隐藏状态情景先验。
- 该信息来自状态初始化诊断，不会把观测回放变成命令响应辨识，也不会把隐藏状态先验标为 AGC 测量；严格参数门禁、V1 默认路径和候选晋级状态均未改变。
- 定向闭合审计回归 `31 passed`（其中新增初态来源分离测试）；实际 `reference` 单区间 smoke 仍完成，总体审计继续为 `review_required`。该切片改善 B1 初态可追溯性，未关闭 B1 全部验收或 B0–B8 目标。

## 2026-09-19 B1 初态字段扩展审计

- 运行审计新增 `state_field` finding，覆盖根区水库存、管路温度和 Vanthoor 作物状态字段，并记录单位、当前值、初始化策略、来源和证据等级。
- 根区库存缺少可观测映射时保持 `unknown`；管温数值即使存在，也保留“发布数值的零值/语义未解决”边界；作物状态的 GreenLight 初始先验标记为 `documented_prior`，不标记为 AGC 观测或校准。
- 这使配置初态清单和实际运行闭合报告在字段层面一致，但没有把初态先验变成参数校准，也没有放宽严格闭合策略。全仓回归 `560 passed in 379.55s`，`compileall` 与 `git diff --check` 通过。

## 2026-09-19 B1/B2 必需状态字段契约

- `FluxGeneratorBinding` 新增可选的 `required_state_fields` 声明，并纳入 CompositeFluxGenerator 配置指纹（组合器配置版本由 5 升为 6）。该声明只描述组件的状态前置条件，不复制第二份状态定义。
- 运行闭合审计解析这些字段并逐项检查当前 `PhysicalState`；缺失字段产生 `missing_required_state:<field>`，严格策略会在事件、执行器和 flux `compute()` 之前拒绝运行。新增测试确认执行器和 flux 均未被调用。
- AGC 多节点回放已登记共享通风、热网络、蒸腾和 Vanthoor 作物过程的状态依赖；B7 自由运行候选已登记灌溉根区、管路热节点和雾化空气库存依赖。`reference` 单区间 strict smoke 仍完成，所有已声明组件的状态契约无缺项。
- 该契约关闭的是“缺状态在通量阶段才失败”的软件边界，不证明根区、管温或隐藏节点已经由 AGC 数据辨识。全仓回归 `561 passed in 380.47s`，`compileall` 与 `git diff --check` 通过；模型继续 `experimental / hold`。

## 2026-09-19 B2 执行器命令—状态所有权审计

- 运行闭合审计新增 `actuator_contract` finding，读取 `CompositeActuatorStepper` 的命令字段、实际状态字段和动态模型配置，检查绑定列表、空字段、重复状态所有者、重复命令所有者及缺失 stepper 配置。
- 严格闭合策略在执行器 `advance()` 之前拒绝无效所有权映射；新增测试用重复命令所有者验证执行器调用次数保持为零。已有组合执行器运行时检查仍保留，审计层与运行时层形成双重边界。
- `HeldActuatorStepper` 的实测回读路径不被强行解释为动态执行器，因此实际执行器回放不会生成虚假的命令所有权；只有显式复合动态配置才进入该审计。
- 全仓回归 `562 passed in 380.47s`，`compileall` 与 `git diff --check` 通过。该切片关闭的是执行器配置契约缺口，不证明现场命令链、设备响应或 Priva 联锁已经恢复；模型仍为 `experimental / hold`。

## 2026-09-19 B3 表面水膜边界复核

- 当前多节点候选已经具备玻璃、节能幕、遮光幕、冠层和地面的表面水库存接口；凝结会从相邻空气移除水汽、向表面提供潜热，并可在 `surface_film_storage_candidate` 下进入表面库存、蒸发和排水通量。对应节点守恒、快照恢复和候选边界测试均已存在。
- AGC 多节点回放默认仍使用 `instant_drainage`，因为液膜初始量、排水时间常数和再蒸发参数没有 AGC 观测支持。该默认边界不应被描述为现场凝结水行为；表面水膜候选保持显式 opt-in 和 `experimental / hold`。
- 本轮未重复实现表面凝结方程，也未把候选液膜参数写入默认回放；这是基于当前代码和数据证据保留的边界结论，而不是 B3 完成声明。

## 2026-09-19 B3 表面水膜候选回放入口

- AGC 多节点回放现支持显式选择 `surface_water_model="surface_film_storage_candidate"`，并要求调用方同时提供五个膜面初始库存和 `glass`、`thermal_screen`、`blackout_screen`、`canopy`、`floor` 五个排水时间常数；缺失时在状态初始化前明确拒绝。
- 回放结果增加 `surface_water_model`、候选排水时间常数和最终五类表面库存诊断；默认 `instant_drainage` 的路径及其输出不变。
- 该入口只复用已有多节点表面水膜方程、`PhysicalState` 库存和中央守恒链，不新增第二套表面状态或求解器。候选参数仍是文献/分析者先验，未被解释为 AGC 观测或校准值。
- 新增回放级测试覆盖：候选模式两区间运行、五类库存存在、守恒残差，以及缺少显式初始库存时的前置拒绝。当前候选仍为 `experimental / hold`；工程测试通过不代表表面膜过程已由 AGC 数据验证。
- 非零膜库存单区间 smoke 进一步确认五类库存会按排水候选衰减，末端仍保持非负，最大守恒残差约 `1.71e-9`；这只证明库存状态进入中央求解链，不证明排水时间常数或膜面初态是 AGC 可识别值。

## 2026-09-19 B3/B7 表面水膜候选进入自由运行入口

- B7 `run_v2_b7_free_run_agc_pilot.py` 现在与 AGC 实际执行器回放共享同一表面水模型开关；自由运行可以显式启用 `surface_film_storage_candidate`，并把五类初始库存与排水时间常数写入配置先验登记。
- CLI 同时支持通过 JSON 对象传入这两组候选值；不提供完整候选输入时，底层初始化契约会拒绝运行，不会静默套用 GreenLight 或 Greenhouses Library 默认值。
- 自由运行候选测试通过：表面膜候选保持 `experimental / hold`，内部守恒残差小于 `1e-6`。这证明候选已进入“控制器—执行器—通量—中央求解器”的端到端软件链，但不构成自由运行预测验证。
- 相关定向回归共 `20 passed`；此前多节点/闭合审计定向回归仍为 `77 passed`。尚未重跑全仓库回归，因此不能更新全仓库通过数。
- 随后执行完整 `pytest -q` 回归，当前工作树结果为 `565 passed / 0 failed`（约 393.47 s）；`compileall` 和 `git diff --check` 也通过。该结果只证明软件回归未退化，不改变 B3/B7 候选的验证状态。
- CLI JSON 参数入口另完成一段 `mugrow` 单区间 smoke，命令正常退出；该检查只覆盖参数解析和编排接线，不增加物理验证证据。
- B7 热湿逐子步账本现在额外记录五类表面膜的起止库存、膜面水通量边、库存增量和逐节点平衡残差；候选自由运行测试确认 300 个 1 s 子步的膜库存残差均小于 `1e-10 kg m-2`。这关闭的是诊断可追溯性缺口，不是膜面参数或隐藏状态的 AGC 验证。

## 2026-09-19 B5/B7 表面水膜六团队敏感性实验

- 新增 `experiments/run_v2_b5_surface_film_sensitivity.py`，按六团队共同五分钟日历覆盖的 10%、50%、90%位置预先选取三个窗口；每队每情景运行一个连续区间，窗口不按模型结果选择。
- 比较 `instant_drainage`、`film_dry_initial` 和 `film_wet_initial` 三个边界，共 54 个团队×窗口×情景案例全部完成，最大通量平衡残差保持在约 `1e-9` 量级。
- 结果显示湿膜初态只在部分窗口改变 RH/温度残差，干膜候选与默认边界常常一致；这种差异不足以识别膜面库存或排水时间，也不能排除管温、通风、蒸腾和时间语义混杂。
- 机器结果和报告分别为 `docs/results/agc_b5_surface_film_sensitivity_20260919.json` 与 `docs/reports/agc_b5_surface_film_sensitivity_20260919.md`。实验明确保持 `experimental / hold`，不选择参数、不构成预测验证。
- 敏感性脚本及表面膜账本改动后的完整回归为 `567 passed / 0 failed`（约 405.74 s）；`compileall` 与 `git diff --check` 通过。该软件回归不改变候选物理过程的验证状态。

## 2026-09-19 B1 固定步长边界结构化诊断

- `StateBoundaryError` 现在在不改变原有错误文本和拒绝条件的前提下，额外携带结构化诊断：受影响节点、初始/净变化率/拟议库存、实际步长、显式 Euler 正性上限、通量贡献、机制/组件/物理域标识，以及可用的空气温湿上下文。
- B1 固定步长实验结果现在保留 `failure_diagnostics`，因此稳定性矩阵可以机器读取“哪个库存先越界、由哪个通量机制主导、建议缩短到什么步长”，而不必从错误字符串反解析。
- 已验证的 5 s 合成不稳定案例中，首个越界为 `top_air` 的 CO₂库存，显式 Euler 正性上限约 `4.3367 s`，主导机制为 `screen.interzone_air_exchange`；该结果只适用于当前合成状态/参数场景，不是通用安全步长。
- 新增测试覆盖结构化诊断字段；定向 B1/守恒/快照回归应以本轮实际结果为准。该改动不进行库存裁剪、不启用自适应重试、不改变 V1 默认路径，也不提升模型状态；模型继续为 `experimental / hold`。

## 2026-09-19 B1 多节点稳定性矩阵结构化诊断复核

- 使用更新后的中央守恒异常诊断重跑了不可覆盖的 `r3` 稳定性矩阵：15 个合成状态/幕位×流量先验场景、150 个 3600 s 固定步长运行；115 次完成、35 次显式拒绝。
- 35 次拒绝均带有 `failure_diagnostics`；机器复核确认首个拒绝记录包含 `node`、`explicit_euler_positivity_limit_s`、`flux_contributions` 和 `mechanism_id`。完成运行的热/水/CO₂及凝结资源账本仍闭合。
- 结构化矩阵结果：[v2_b1_multinode_stability_matrix_current_r3.json](../results/v2_b1_multinode_stability_matrix_current_r3.json)，报告：[v2_b1_multinode_stability_matrix_current_r3.md](v2_b1_multinode_stability_matrix_current_r3.md)。这加强的是稳定性边界的可审计性，不是通用步长、AGC 参数辨识或预测验证。

## 2026-09-19 B1/B7 六团队全日检查点复核

- 使用当前 `build_v2_b7_six_team_1s_replay_audit.py` 对既有六团队全日检查点重新汇总：六队均完成同一 24 小时窗口的 `288/288` 个五分钟区间，代码指纹和共享天气哈希检查通过。
- 六队条件实测执行器回放的最大通量平衡残差约 `3.10×10^-9`；机器结果：[agc_v2_b7_six_team_full_day_1s_audit_20260919.json](../results/agc_v2_b7_six_team_full_day_1s_audit_20260919.json)，报告：[agc_v2_b7_six_team_full_day_1s_audit_20260919.md](agc_v2_b7_six_team_full_day_1s_audit_20260919.md)。
- 该证据支持检查点完整性和条件回放的账本数值一致性，不支持自由运行预测、隐藏状态辨识、通用步长安全性或 AGC 参数校准；B1/B7 其余验收仍开放。

## 2026-09-19 B4 六团队候选控制 shadow replay

- 使用当前源码完成六团队×五种显式输入延迟（0/5/10/20/30 分钟）的候选气候计算机回放，共 30 个案例，全部完成。
- 回放同时保留 setpoint、VIP、环境观测的字段级来源和可用时间；VIP 始终只读，未知真实 `available_time` 保持为延迟情景，不被当作零延迟。缺失的时间对齐天气记录被计数而未静默填补。
- 机器结果：[agc_v2_shadow_controller_replay_20260919.json](../results/agc_v2_shadow_controller_replay_20260919.json)，报告：[agc_b4_shadow_controller_replay_20260919.md](agc_b4_shadow_controller_replay_20260919.md)。该证据支持 B4 输入语义和候选回路审计，不支持 Priva 算法复原、命令响应辨识或控制预测验证。

## 2026-09-19 B6 观测延迟与估计器边界复核

- 当前 EKF/UKF 和闭环实现明确拒绝未知/未来/区间/迟到观测，或在显式配置下使用可审计的随机游走方差膨胀近似；没有把近似路径描述成历史重传播。
- 估计器、闭环、同化和快照相关回归共 `24 passed`；结果报告：[agc_b6_observation_delay_and_estimator_boundary_20260919.md](agc_b6_observation_delay_and_estimator_boundary_20260919.md)。
- 这关闭的是当前估计器边界的回归证据缺口，不关闭真实 `available_time`、噪声标定、隐藏状态可观测性或滤波前后 AGC 留出验证；B6 仍保持研究候选状态。

## 2026-09-19 B5 管路凝结一小时六团队敏感性

- 在既有六团队共同 UTC 窗口上，将管路凝结候选从 3 个连续五分钟区间扩展到 12 个连续区间（1 小时）；5 个候选系数情景×6 队共 30 个案例全部完成。
- 结果文件：[agc_b5_pipe_condensation_six_team_sensitivity_20260919_r2.json](../results/agc_b5_pipe_condensation_six_team_sensitivity_20260919_r2.json)，报告：[agc_b5_pipe_condensation_six_team_sensitivity_20260919_r2.md](agc_b5_pipe_condensation_six_team_sensitivity_20260919_r2.md)。
- 外部 RH RMSE 在矩阵中约为 `10.38–35.16` 个百分点，累计管路凝结量最大约 `0.0271 kg m⁻²`；这些变化证明候选过程对外部观测敏感，但不同团队的方向和幅度并不提供稳定的跨队识别证据。
- 无参数被选择、拟合或晋级。由于缺少管壁温度、管路凝结水量和表面湿润观测，管路凝结系数仍标记为不可由 AGC 当前数据辨识；通风、蒸腾、其他表面相变和时间语义仍是混杂因素。

## 2026-09-19 B5 共享通风有效组合可辨识性

- 使用六团队时间序列逐行比较 V1 湿度交换有效增益与候选物理空气流率，共 129,887 条可用记录、79 条跳过记录；未拟合任何参数。
- 各团队物理流率/V1 有效增益的中位比值约为 `152.24–176.45`，且团队内分位范围较宽。这证明 V1 的单一湿度交换增益不能静默复用为共享热/水汽/CO₂空气质量流，但不等于候选通风方程已验证。
- 机器结果：[v2a_air_transport_identifiability_audit_20260919_r2.json](../results/v2a_air_transport_identifiability_audit_20260919_r2.json)，报告：[agc_b5_shared_airflow_identifiability_20260919_r2.md](agc_b5_shared_airflow_identifiability_20260919_r2.md)。有效面积、流量系数、窗高、网阻和泄漏仍只能以有效组合或情景先验表达。

## 2026-09-19 B0 六团队候选配置追溯复核

- 当前源码审计六团队基准候选配置：活动数值追溯全部闭合；每队排除状态派生值后拥有 152 个稳定追溯 ID，其中 136 个组件参数 ID、16 个情景输入 ID。
- `reference` 的 LED opt-in 配置活动数值未追溯项为 `0`，六队基准配置排除状态派生值后的参数签名一致。
- 机器结果：[agc_b0_all_team_candidate_config_traceability_20260919_r1.json](../results/agc_b0_all_team_candidate_config_traceability_20260919_r1.json)，报告：[agc_b0_all_team_candidate_config_traceability_20260919_r1.md](agc_b0_all_team_candidate_config_traceability_20260919_r1.md)。该证据只关闭指定候选配置的追溯覆盖，不关闭 B0 全局注册表、参数可辨识性或预测验证。

## 2026-09-19 B7 六团队短时自由运行集成试跑

- 六个团队均完成首个连续时段的 3 个五分钟区间，固定 1 秒内部步长，共 900 个子步/队；最大绝对守恒残差约为 `2.44×10^-9–2.75×10^-9`。
- 该试跑确认六队都能通过同一套候选“控制器—执行器—FluxBundle—中央求解器”自由运行链，并输出命令、实际执行器、守恒残差和观测差值记录。
- 它不是留出预测验证：窗口仅用于集成 smoke，实际天气按时间对齐输入，隐藏管温使用明确先验，后续执行器由候选动态生成；不支持参数辨识、团队排名、完整命令链恢复或生产适用性。
- 机器结果：[agc_v2_b7_six_team_free_run_smoke_20260919_r1.json](../results/agc_v2_b7_six_team_free_run_smoke_20260919_r1.json)，报告：[agc_v2_b7_six_team_free_run_smoke_20260919_r1.md](agc_v2_b7_six_team_free_run_smoke_20260919_r1.md)。

## 2026-09-19 B7 六团队一小时自由运行扩展

- 将原短时 smoke 入口参数化为 `--interval-count` 和 `--start-index`，不改变默认三段配置；使用同一入口扩展到六队各连续 12 个五分钟区间，共 3,600 个 1 秒子步/队。
- 六队均完成运行，最大绝对守恒残差约为 `2.50×10^-9–2.95×10^-9`；该结果比三段 smoke 覆盖更长的控制器—执行器—物理链路，但仍不是 24 小时留出预测。
- 该窗口使用各队首段历史记录、时间对齐实测天气和显式隐藏状态先验；后续执行器由候选动态生成，不能解释为 AGC 真实执行器响应或预测性能。
- 机器结果：[agc_v2_b7_six_team_free_run_smoke_20260919_1h_r1.json](../results/agc_v2_b7_six_team_free_run_smoke_20260919_1h_r1.json)，报告：[agc_v2_b7_six_team_free_run_smoke_20260919_1h_r1.md](agc_v2_b7_six_team_free_run_smoke_20260919_1h_r1.md)。

## 2026-09-19 B0 reference + LED opt-in 参数追溯补充

- 对当前 `reference` 候选配置启用 LED opt-in 进行不推进状态的构造审计：232 个活动数值均有参数、情景输入或派生关系的追溯元数据；显式组件参数绑定 142 个，情景输入绑定 16 个。
- 其余数值叶字段主要是参数镜像、空气容量派生值、先验范围端点和诊断回显，不能重复计作独立校准参数；仍有 5 个几何未知项。
- 审计状态保留为 `audit_only_partial_explicit_parameter_bindings_not_registry_closed`，因此没有把“无未追溯活动数值”误写成“全局 B0 已闭合”。
- 机器结果：[agc_b0_candidate_config_traceability_20260919_r1.json](../results/agc_b0_candidate_config_traceability_20260919_r1.json)，报告：[agc_b0_candidate_config_traceability_20260919_r1.md](agc_b0_candidate_config_traceability_20260919_r1.md)。

## 2026-09-19 B8 预测控制 fail-closed 门控

- 新增纯门控模块 `greenhouse_digital_twin/control/predictive_control_gate.py`，要求 B5 参数验证、B6 状态估计验证和 B7 预测验证均显式达到 `passed/validated/promoted`，且整体状态达到 `validated`、晋级状态达到 `eligible/promoted`，否则在创建预测控制器前拒绝。
- 当前机器审计明确拒绝 B8：B5=`not_passed`、B6=`research_candidate`、B7=`not_passed`，整体仍为 `experimental/hold`。
- 该改动没有实现或执行 MPC，也没有改变现有规则控制器；它把“B8 必须等待 B5–B7 联合门槛”的设计约束变成可测试的 fail-closed 接口。
- 机器结果：[agc_b8_readiness_gate_20260919.json](../results/agc_b8_readiness_gate_20260919.json)，报告：[agc_b8_readiness_gate_20260919.md](agc_b8_readiness_gate_20260919.md)。

## 2026-09-19 B5 六团队正式候选门禁复核

- 将 formal candidate gate 改为可指定输出且拒绝覆盖既有结果，然后用当前源码重跑 3 个候选配置、完整范围和连续 late-30% 时间分割；六团队共形成 180 个阈值失败项。
- `metered_energy_default` 的 full/late-30% 温度 RMSE 为 `2.953/3.059 °C`，RH MAE 为 `18.120/18.520` 个百分点，CO₂ RMSE 为 `258.433/337.692 ppm`。
- `pipe_temperature_proxy` 只将 full 温度 RMSE 略降至 `2.909 °C`，但 late-30% 温度 RMSE 升至 `3.186 °C`，RH 误差升至 `19.452/20.241` 个百分点；不能据此选择该候选。
- `below_eave_inventory_experimental` 的温度与 RH 也未通过联合门槛。所有候选仍为 observed-output replay，未做参数拟合或晋级。
- 机器结果：[v2b_formal_candidate_gate_20260919_r1.json](../results/v2b_formal_candidate_gate_20260919_r1.json)，报告：[agc_b5_formal_candidate_gate_20260919_r1.md](agc_b5_formal_candidate_gate_20260919_r1.md)。

## 2026-09-19 B0 当前工作区快照 r2

- 当前完整工程回归为 `571 passed / 0 failed`，耗时 `405.09 s`；该数字覆盖本轮新增 B5/B8 门控测试。
- `docs/data_manifest.json` 中 24 个数据文件哈希全部匹配；快照记录当前源码、测试、实验、官方文档和参考仓库固定版本的 SHA-256。
- 工作区仍没有可用 Git commit 作为历史基线，因此快照继续采用 SHA-256 清单、V1 默认配置不变和回归测试作为冻结方法。
- 机器结果：[agc_b0_current_snapshot_20260919_r2.json](../results/agc_b0_current_snapshot_20260919_r2.json)，报告：[agc_b0_current_workspace_snapshot_20260919_r2.md](agc_b0_current_workspace_snapshot_20260919_r2.md)。预测验收字段仍为 `not_passed`。

## 2026-09-19 B0–B8 当前状态复核 r1

- 生成了当前工作区批次状态机器摘要，纳入本轮 `571 passed` 完整回归、B5 formal gate 的 180 个失败项、B8 fail-closed 门控和最新 B0 快照。
- 摘要明确区分“工程模块已实现”“候选路径可运行”“验证门槛已通过”和“模型可晋级”；当前没有任何证据支持将整体状态提升为 `validated` 或 `default`。
- B3 管路/表面凝结保持候选，不添加无观测依据的体相过饱和汇；B8 继续等待 B5–B7 联合通过。
- 机器结果：[agc_b0_b8_current_state_20260919_r1.json](../results/agc_b0_b8_current_state_20260919_r1.json)，报告：[agc_b0_b8_current_state_20260919_r1.md](agc_b0_b8_current_state_20260919_r1.md)。
## 2026-09-19 B0/B3 可选候选运行配置闭合审计

针对当前已经存在、但不应误认为已验证的 B2/B3 候选，新增了仅构造配置、不推进状态的闭合审计：基础 LED、灌溉情景、雾化情景、表面液膜候选和管路凝结候选。五种配置均可生成、均保持 `model_status=experimental` 与 `promotion_status=hold`，但审计状态均为 `review_required`。

审计结果显示，候选配置的状态所有权和候选开关已经可追踪；同时仍有未知几何、隐藏节点初值、管壁温度/凝结水证据和情景参数等待审计项。补齐 CO₂、雾化、灌溉和管路候选的组件级参数绑定后，五种配置的 `invalid` 参数覆盖发现均为 0，但整体仍是 `review_required`，因为未知证据和情景先验仍然存在。这说明参数登记闭合不等于物理方程验证或 AGC 校准。该审计没有推进状态，也没有修改 V1 默认路径。

详细结果： [B0/B3 可选候选运行配置闭合审计 r3](agc_b0_b3_optional_candidate_runtime_closure_20260919_r3.md)，机器结果：[JSON](../results/agc_b0_b3_optional_candidate_runtime_closure_20260919_r3.json)。

## 2026-09-19 B3 作物—根区闭合审计

对已有六团队多节点候选回放增加了独立结构审计，检查根区水量账本、蒸腾—潜热配对、作物 CO₂ 化学计量、短波分配和总通量残差。六个团队均完成，所有结构检查通过；根区初始水量、LAI 和碳池仍是先验，灌溉、雾化和表面液水仍明确未纳入。因此该结果只关闭结构守恒审计，不关闭作物真实性、参数校准或预测验证。

详细结果： [B3 作物—根区闭合审计](agc_b3_crop_root_closure_audit_20260919.md)，机器结果：[JSON](../results/agc_b3_crop_root_closure_audit_20260919.json)。

## 2026-09-19 B1 固定步长包络审计

基于当前多节点、共享通风、短波、蒸腾和作物候选链，新增场景级固定步长审计：0.25、0.5、1 和 2 s 完成，边界余额和通量合同通过；5 和 10 s 由显式 CO₂库存正性边界错误拒绝。相对 0.25 s 结果的温度差在步长增大时依次为 0、0.00273、0.00823 和 0.01948 °C，说明该场景具有可见的细化收敛趋势。该结果只定义当前合成场景的数值包络，不是全局 V2 步长上限，也不是 AGC 预测验证。

详细结果： [B1 固定步长包络审计](agc_b1_fixed_step_envelope_audit_20260919_r1.md)，机器结果：[JSON](../results/agc_b1_fixed_step_envelope_audit_20260919_r1.json)。

## 2026-09-19 B7 天气强迫可用性边界审计

对六团队天气对照结果增加了独立边界审计。六个团队的逐时实测天气回放和起始天气持久化情景均完成；逐时回放使用 283 个天气输入向量，持久化情景使用 1 个起始向量；天气记录的可用时间均明确标记为未发布。审计确认两者都是条件天气强迫，且未来实测执行器仍被提供，因此不能称为端到端天气预报验证。

详细结果： [B7 天气强迫边界审计](agc_b7_weather_forcing_boundary_audit_20260919_r1.md)，机器结果：[JSON](../results/agc_b7_weather_forcing_boundary_audit_20260919_r1.json)。

## 2026-09-19 B0 六团队参数追溯复审

在补充候选组件绑定后重新构造六团队配置：六个基础配置的活动数值参数追溯均闭合，团队参数签名仍为 1，每个团队包含 152 个稳定追溯 ID、136 个显式组件参数 ID 和 16 个情景输入 ID；LED opt-in 的活动未追溯数为 0。该结果只关闭当前候选配置的登记缺口，不关闭未知几何、参数可辨识性或模型验证。

详细结果： [B0 六团队参数追溯复审](agc_b0_all_team_candidate_config_traceability_20260919_r2.md)，机器结果：[JSON](../results/agc_b0_all_team_candidate_config_traceability_20260919_r2.json)。

## 2026-09-19 B0 官方文档版本冲突审计

两版官方文档均存在且哈希已记录：主文档 `20240614_2` 与对照文档 `20240628`。灌溉累计分钟表述、排液单位/分母和 Table 4 控制通道三项差异均保持 `requires_user_confirmation`，没有自动合并或裁决。

详细结果： [B0 文档版本冲突审计](agc_b0_document_version_conflict_audit_20260919.md)，机器结果：[JSON](../results/agc_b0_document_version_conflict_audit_20260919.json)。

## 2026-09-19 B5 共享通风参数相关性诊断

对六团队记录增加了不拟合参数的描述性相关诊断：候选通风率与平均窗位相关系数为 0.559–0.837，与风速为 0.255–0.438，与室内外温差为 -0.444–-0.293。该结果支持继续保留风压/热压联合候选结构，但不能证明有效窗面积、流量系数或热压系数已经可辨识；没有改变默认模型或校准状态。

详细结果： [B5 共享通风参数相关性诊断](agc_b5_air_transport_correlation_audit_20260919_r3.md)，机器结果：[JSON](../results/v2a_air_transport_identifiability_audit_20260919_r3.json)。

## 2026-09-19 B4 控制链边界审计

对六团队、五种延迟情景的 30 个 shadow replay 案例进行机器审计。设定值—`ControlIntent`、VIP 只读隔离、环境输入—候选气候计算机、候选命令以及同时间实际输出描述性对照均已具备；但候选命令到执行器动态、`RealizedActuatorState` 和环境因果响应仍未闭合。结果不能解释为 Priva 复原、执行器延迟辨识或控制性能验证。

详细结果：[B4 控制链边界审计](agc_b4_control_chain_boundary_audit_20260919.md)，机器结果：[JSON](../results/agc_b4_control_chain_boundary_audit_20260919.json)。

## 2026-09-19 B4 候选命令—执行器—物理运行链审计

基于六团队各连续 1 小时的 V2 自由运行结果，72 个五分钟区间均通过候选链结构审计：候选气候计算机命令经过约束和执行器动态后形成 `RealizedActuatorState`，并进入通量/守恒运行。该结果证明候选软件链的状态所有权和可追踪性，不证明 AGC 实际设备响应；候选执行器参数仍是实验性情景，真实命令链、延迟和独立命令响应留出仍未验证。

详细结果：[B4 候选命令—执行器—物理运行链审计](agc_b4_candidate_command_actuator_chain_audit_20260919.md)，机器结果：[JSON](../results/agc_b4_candidate_command_actuator_chain_audit_20260919.json)。

## 2026-09-19 B7 天气情景时域指标审计

对现有六团队天气强迫敏感性结果进行独立机器审计：实测未来天气回放和窗口起始天气持久化两种情景均覆盖 5 分钟、30 分钟、1 小时、6 小时和 24 小时，以及温度、RH、CO₂、PAR 四类指标。审计确认逐时天气使用 283 个输入向量、持久化情景使用 1 个起始向量；由于两种情景均提供未来实测执行器输出，该结果仍不是可部署天气预报或端到端自由运行验证。

详细结果：[B7 天气情景时域指标审计](agc_b7_weather_horizon_metrics_audit_20260919.md)，机器结果：[JSON](../results/agc_b7_weather_horizon_metrics_audit_20260919.json)。

## 2026-09-19 B7 窗口起始天气持久化自由运行候选

新增六团队端到端候选自由运行：窗口起点天气向量被预声明并在 1 小时内保持不变，后续执行器由候选动态生成。六队均完成 12 个五分钟区间、每队 3,600 个 1 秒子步；天气输入向量审计均为 1，最大绝对守恒残差约为 `1.60×10^-9–1.76×10^-9`。该结果证明候选运行链没有使用未来天气向量，但不等于可部署天气预报验证；历史设定值未来可用性和真实设备响应仍未验证。

详细结果：[B7 持久化天气自由运行候选](agc_b7_weather_persistence_free_run_20260919.md)，机器结果：[JSON](../results/agc_b7_six_team_weather_persistence_free_run_20260919_r2.json)，审计结果：[JSON](../results/agc_b7_weather_persistence_free_run_audit_20260919.json)。

## 2026-09-19 B5 共享通风滞后诊断

对六团队候选通风率与温度、RH、CO₂未来 5/10/15/30 分钟变化进行了不拟合的描述性滞后诊断。相关性整体较弱且跨团队不稳定：温度约 `-0.165–-0.054`，RH 约 `-0.071–0.074`，CO₂约 `-0.096–-0.011`。该结果不能辨识通风参数或执行器延迟，但为后续滞后感知、混杂控制和留出校准提供了诊断证据。

详细结果：[B5 共享通风滞后诊断](agc_b5_air_transport_lag_diagnostic_20260919.md)，机器结果：[JSON](../results/agc_b5_air_transport_lag_diagnostic_20260919.json)。

## 2026-09-19 B1 多节点固定步长稳定性矩阵审计

对 15 个多节点候选场景和 10 个固定步长共 150 次运行进行独立审计。0.25、0.5 和 1 秒在全部场景完成；2 秒首次出现水量库存正性边界失败，矩阵共完成 115 次、拒绝 35 次。当前证据支持这些候选场景的保守测试包络为 1 秒，但不构成全局 V2 步长上限或 AGC 预测稳定性验证。

详细结果：[B1 多节点固定步长稳定性矩阵审计](agc_b1_multinode_stability_matrix_audit_20260919.md)，机器结果：[JSON](../results/agc_b1_multinode_stability_matrix_audit_20260919.json)。

## 2026-09-19 B2 侧幕权限与输出边界审计

对六团队数据、语义注册表和候选控制/执行器边界进行审计。当前可核实的是迎风/背风屋顶窗、节能幕和遮光幕；未发现侧幕字段或控制权限。系统保持侧幕未注册、未建模且不从其他设备推断的 fail-closed 边界。该结果不证明温室不存在侧幕，只证明当前 AGC 发布数据和仓库接口没有足够证据支持其接入。

详细结果：[B2 侧幕权限与输出边界审计](agc_b2_side_screen_authority_audit_20260919.md)，机器结果：[JSON](../results/agc_b2_side_screen_authority_audit_20260919.json)。

## 2026-09-19 B2 CO₂质量流边界审计

新增 [B2 CO₂质量流边界审计](agc_b2_co2_mass_flow_boundary_audit_20260919.md) 及机器结果 [JSON](../results/agc_b2_co2_mass_flow_boundary_audit_20260919.json)。审计确认当前候选链条把 `co2_injection_request`、`co2_applied_request`、`co2_supply → indoor_air` 质量通量和 `co2_dose` 资源账本分开，中央库存只消费通量；通风交换和作物吸收也未并入注入源。六团队均有浓度、执行状态和累计施放分钟字段，但没有公开的瞬时 CO₂质量流字段，累计阀时不能直接解释为质量流，`energy/co2_dosage` 的单位及区间语义也未被静默推断。因此该审计关闭了候选边界重复记账风险，但保留实际质量流、剂量率和命令响应辨识为开放项，状态仍为 `experimental/hold`。

## 2026-09-19 B2 灌溉、排液与雾化边界审计

新增 [B2 水边界语义审计](agc_b2_water_boundary_semantics_audit_20260919.md) 及机器结果 [JSON](../results/agc_b2_water_boundary_semantics_audit_20260919.json)。六团队均包含灌溉持续时间、灌溉间隔 VIP/设定值和排液量字段；当前数据未发现雾化、喷雾或加湿器实际输出通道。审计确认候选灌溉命令与实际水流、根区通量和供水资源账本分离；排液累计差分在计数器下降时不记账，未知可用时间时仅允许回顾性使用；雾化只允许显式情景脉冲进入候选模型。当前仍保留两个语义缺口：`semantic_registry.py` 将排液标为 `metered_cumulative`，而 `schema_map.json` 标为 `measurement`；`water_flow_duration` 尚未注册精确的字段类型和区间边界。该结果关闭边界混用风险，但不等于现场灌溉流量、根区库存或雾化实际输出已验证。

## 2026-09-19 B3 水网络候选组合审计

新增 [B3 水网络候选组合审计](agc_b3_water_network_candidate_audit_20260919.md) 及机器结果 [JSON](../results/agc_b3_water_network_candidate_audit_20260919.json)。六个团队各运行一个显式 30 s 灌溉脉冲和 5 s/min 雾化脉冲，审计确认灌溉供水、根区吸收/蒸腾、雾化蒸发、雾化液态排出、幕间水汽交换和通风水汽输运能够作为独立水路径进入中央求解器；六团队水量残差均低于 `1e-7 kg m⁻²`。该结果只证明候选组合和账本结构可运行，不证明 AGC 实际灌溉/雾化输出、根区可观测性或参数校准。

## 2026-09-19 B0 未确认语义注册审计

新增 [B0 未确认语义注册审计](agc_b0_semantic_conflict_registration_audit_20260919.md) 及机器结果 [JSON](../results/agc_b0_semantic_conflict_registration_audit_20260919.json)。`energy/co2_dosage`、`water_flow_duration` 和排液量现在在语义注册层与 schema 映射层均被显式标记为开放语义；灌溉持续时间暂标为 `unknown`，不会自动变成命令、单次灌水量或瞬时流量。该审计只关闭“未确认字段被标成 clear”的记录错误，不关闭官方文档冲突本身。

## 2026-09-19 B1 当前 V1 默认回放对照审计

新增 [B1 当前工作树 V1 默认回放对照审计](agc_b1_v1_default_replay_current_audit_20260919.md) 及机器结果 [JSON](../results/agc_b1_v1_default_replay_current_audit_20260919.json)。当前工作树重新运行六个团队的 V1 observed-output replay，与冻结历史结果逐字段比较，共 42 个冻结字段全部精确匹配，历史结果文件未被写回。该证据关闭了 B1 的“完整 V1 回放对照”开放项，但不证明 V2 候选物理等价或预测性能。

## 2026-09-19 B1 长时段耦合收敛诊断

新增 [B1 长时段耦合收敛诊断](agc_b1_long_horizon_coupled_convergence_audit_20260919.md) 及机器结果 [JSON](../results/agc_b1_long_horizon_coupled_convergence_audit_20260919.json)。当前合成多节点场景在 1 h 和 6 h、0.5 s 与 1 s 步长下均完成；最大温度步长差分别约为 `1.49e-4 °C` 和 `3.28e-5 °C`，最大守恒残差约为 `3.34e-9`。这只关闭了该合成场景的长时段数值诊断，不关闭跨配置、天气和执行器组合的全局收敛开放项。

## 2026-09-19 B5 参数可辨识性边界审计

新增 [B5 参数可辨识性边界审计](agc_b5_parameter_identifiability_boundary_audit_20260919.md) 及机器结果 [JSON](../results/agc_b5_parameter_identifiability_boundary_audit_20260919.json)。审计确认六团队滞后相关结果仍是描述性诊断，管路凝结灵敏度结果明确为 `not_identified_from_AGC` 且未按残差排名选系数；正式候选门控仍有失败项并保持 `hold`。这强化了“灵敏度不等于校准、滤波不等于预测”的边界，但没有产生参数后验或独立留出成功。

## 2026-09-19 B4 AGC 命令—回读链覆盖审计

新增 [B4 AGC 命令—回读链覆盖审计](agc_b4_agc_command_readback_coverage_audit_20260919.md) 及机器结果 [JSON](../results/agc_b4_agc_command_readback_coverage_audit_20260919.json)。六团队均有设定值/VIP和设备输出字段，但未发现逐记录原始命令写入、控制器读取时间、可用时间、命令来源或明确 applied-command 字段。由此确认现有数据只能支持设定/阈值—设备输出观测边界；V2 候选命令—执行器链不能被描述为 AGC 实测命令回读。

## 2026-09-19 B6 状态估计器证据边界审计

对主空气 EKF 候选和合成 EKF/UKF 对比结果进行独立机器审计。观测时间门禁、乱序拒绝、延迟近似、快照协方差与观测消费账本、修正账本分离以及隐藏状态限制均通过；合成结果不包含 AGC 精度声明。B6 仍保持研究性候选，未进入 AGC 留出验证或模型晋级。

详细结果：[B6 状态估计器证据边界审计](agc_b6_estimator_evidence_boundary_audit_20260919.md)，机器结果：[JSON](../results/agc_b6_estimator_evidence_boundary_audit_20260919.json)。

## 2026-09-19 B6 AGC 可用时间边界审计

对六个团队发布 CSV 的字段头进行逐团队审计。结果显示，发布数据只有 `time`，没有逐记录 `available_time`、`controller_read_time` 或等价的采集/上线时间字段。因此发布行时间只能作为样本时间证据，不能被解释为零延迟。当前语义注册表保留“无原始 LetsGrow 日志时可用时间未知”，主空气 EKF 对未知可用时间明确拒绝，闭环入口也要求可用时间不晚于控制器读取时间。

该审计确认的是数据—估计器边界和 fail-closed 行为，不是延迟分布辨识，也不是 AGC 滤波精度验证。B6 仍为 `experimental` / `hold`。详细结果：[B6 AGC 可用时间边界审计](../results/agc_b6_agc_availability_boundary_audit_20260919.json)。

补充的延迟情景门控审计覆盖 `0/5/10/20/30` 分钟：记录只有在声明的 `available_time` 边界到达后才进入观测队列，未知可用时间始终不被接纳。该结果是可复现的情景门控验证，不是 AGC 延迟辨识或滤波精度验证。机器结果：[B6 延迟情景门控审计](../results/agc_b6_delay_scenario_gate_audit_20260919.json)。

进一步复核六团队数据质量与 B6 观测边界：缺失值、范围异常和 IQR 筛查仍保留在审计画像中，Reference 异常没有被静默删除；EKF 对缺失/非有限值及未知可用时间均有明确拒绝路径。该结果只证明异常与中断处理可审计，不证明传感器噪声标定或滤波精度。机器结果：[B6 观测质量边界审计](../results/agc_b6_observation_quality_boundary_audit_20260919.json)。

## 2026-09-19 B7 时间留出自由运行边界一致性审计

复核最新三团队时间留出自由运行结果：其确实是 24 小时连续自由运行，并提供 `5m/30m/60m/6h/24h` 指标；后续实测执行器没有作为预测输入回放，天气仍是未来实测条件边界。因此修正了旧的 “first-hour/未覆盖 6h 与 24h” 过时表述，并保留 `not untouched final test`、未验证天气预报和未完成隔间留出的限制。机器结果：[B7 时间留出边界审计](../results/agc_b7_temporal_free_run_boundary_audit_20260919.json)。

新增隔间留出筛查：按切分注册表对 `ideas` 和 `trigger` 两队在共同截止点进行了 24 小时候选自由运行，覆盖 `5m/30m/60m/6h/24h`，后续实测执行器未回放，留出段未拟合参数。结果完成且残差有限，但该切分仍是回顾性定义，不能称 untouched final test；模型仍保持 `experimental / hold`。机器结果：[B7 隔间留出筛查](../results/agc_v2_b7_compartment_holdout_screen_20260919.json)，[审计](../results/agc_b7_compartment_holdout_screen_audit_20260919.json)。

本轮全仓库回归：`609 passed, 0 failed`（478.08 s）。该计数覆盖新增 B6/B7 审计测试；它证明工程回归通过，不改变 B5–B7 的预测性证据边界，也不触发模型晋级。

补充 B7 分层边界审计：六团队已有日/夜和五类实测动作状态分层，但这些分层属于“实测执行器条件回放”，不是自由运行或隔间留出结果，也不能用于因果动作归因。自由运行分层和联合预测门槛仍开放。机器结果：[B7 分层边界审计](../results/agc_b7_stratification_boundary_audit_20260919.json)。

新增三团队时间留出自由运行分层：将已完成的 `tomatonuts/mugrow/agrifusion` 24 小时 trace 与天气按区间起点对齐，生成日/夜及候选执行器 active/inactive 描述统计。该结果仍受回顾性切分、未来实测天气和团队/控制器混杂限制；`ideas/trigger` 隔间留出尚未生成同粒度 trace 分层。机器结果：[B7 自由运行分层](../results/agc_v2_b7_temporal_free_run_stratified_metrics_20260919.json)。

现已补齐 `ideas/trigger` 隔间留出 trace 分层：两队均完成 288 个 5 分钟区间、天气逐区间对齐无缺失，并生成日/夜及五类候选执行器 active/inactive 描述统计。该结果关闭“隔间留出没有分层 trace”的工程缺口，但不改变回顾性切分、未来实测天气和非因果解释边界。机器结果：[B7 隔间留出分层](../results/agc_v2_b7_compartment_holdout_stratified_metrics_20260919.json)。

新增 B7 不确定性/故障边界审计：现有管温初值、共享通风参数、积分步长和天气强迫敏感性结果已统一登记，均未被解释为 AGC 校准或模型晋级；当前仍没有执行器卡滞/延迟/限速故障和传感器故障恢复情景，因此这些保持开放。机器结果：[B7 不确定性/故障边界审计](../results/agc_b7_uncertainty_fault_boundary_audit_20260919.json)。

补充低成本 B7 执行器故障候选边界：在正常执行器动态之后增加无隐藏状态的 `stuck`、`rate_limited`、`one_step_delay` 和 `lag` 情景，统一生成带诊断的 `RealizedActuatorState`；CO₂通量生成器只读取故障后的实际状态，未读取命令值。该结果验证的是软件链和情景可复现性，不是 AGC 现场故障识别；传感器故障恢复、概率传播和端到端故障预测另行按候选边界登记。机器结果：[B7 执行器故障情景审计](../results/agc_b7_actuator_fault_scenarios_audit_20260919.json)。

新增 B7 传感器故障候选边界：在 `SensorModel` 输出之后增加 `missing`、`bias`、`stuck` 和 `outlier` 情景，并验证故障记录可以恢复为正常观测；`PhysicalState`、`FluxBundle` 和观测时间字段不被故障包装器直接改写。该结果只是观测层故障注入与恢复的工程测试，AGC 没有发布传感器故障标签，完整联合不确定性验证仍未完成。机器结果：[B7 传感器故障情景审计](../results/agc_b7_sensor_fault_scenarios_audit_20260919.json)。

新增 B7 概率不确定性传播最小切片：用固定种子对 CO₂候选通量的效率和输送尺度先验进行 2,000 次显式样本传播，登记 `min/p05/median/p95/max`。该结果证明传播过程可复现，但先验不是 AGC 后验，也没有覆盖全温室联合状态、天气、执行器和传感器不确定性；完整联合传播仍开放。机器结果：[B7 概率不确定性传播审计](../results/agc_b7_probabilistic_uncertainty_propagation_audit_20260919.json)。

新增传感器故障与概率传播后，全仓库回归为 `621 passed, 0 failed`（475.74 s）。该结果只证明新增候选接口、快照/观测边界和既有测试没有回归，不改变 B7 的预测门槛或模型晋级状态。

补充 B7 可用天气预报接口边界：新增 `provided_forecast_weather` 模式，输入必须为 `(Disturbance, issue_time)`，且发布时间不得晚于控制器读取时间；未来发布时间、缺失预报和天气时间戳错配均直接拒绝。该接口已通过合成边界审计，但当前 AGC 数据没有真实预报源，因此尚未进行 forecast skill 验证，也没有把未来实测天气冒充预报。机器结果：[B7 预报天气边界审计](../results/agc_b7_forecast_weather_boundary_audit_20260919.json)。

预报接口改动后的全仓库回归为 `625 passed, 0 failed`（477.37 s）。该回归只证明软件兼容性，不证明外部预报数据质量或预测技能。

补充 B4/B7 命令—通量边界审计：合成命令经过约束和 CO₂执行器速率限制后，通量生成器只能从 `RealizedActuatorState` 读取实际值；`FluxContext` 不携带命令对象，实际状态时间戳必须等于子步结束，中央求解器随后推进物理状态。该结果关闭候选软件链的直接命令入通量风险，但不关闭 AGC 命令回读、独立命令响应留出或 Priva 行为验证。机器结果：[B4 命令—通量边界审计](../results/agc_b4_command_flux_boundary_audit_20260919.json)。

新增命令—通量边界测试后的全仓库回归为 `626 passed, 0 failed`（475.56 s）。该回归不改变 AGC 现场命令响应和预测验证边界。

进一步用真实 AGC 的一个连续区间运行 `provided_forecast_weather` 集成路径：合成预报发布时间早于区间开始 30 分钟，完整 V2 链输出了 `forecast` 证据、实际执行器状态和守恒残差。该结果证明接口可以接入运行器，但仅是单区间集成测试，不代表真实 AGC 预报源或 forecast skill 已验证。机器结果：[B7 预报天气集成审计](../results/agc_b7_forecast_weather_integration_audit_20260919.json)。

预报集成测试加入后的全仓库回归为 `627 passed, 0 failed`（480.81 s）。

进一步扩展至六个 AGC 团队各一个连续区间：六队均通过 `provided_forecast_weather`，均输出 `forecast` 证据、实际执行器链和守恒摘要。该结果关闭了 forecast 接口的单团队覆盖缺口，但仍只有合成预报和单区间，真实预报源与 forecast skill 验证继续开放。机器结果：[B7 六团队预报集成审计](../results/agc_b7_forecast_weather_six_team_integration_audit_20260919.json)。

六团队预报集成测试加入后的全仓库回归为 `628 passed, 0 failed`（481.19 s）。

新增 B1 跨配置长时段数值审计：三种多节点结构/幕状态压力场景均运行 6 小时；0.5 秒步长全部完成，`warm_open_dry_gradient` 在 1 秒步长因 `top_air` CO₂库存显式 Euler 正性边界失败。失败保留了节点、净通量和正性极限，没有裁剪或静默重试，因此当前跨这三类配置的保守固定步长证据为 0.5 秒，而不是全局宣称 1 秒。共享通风、真实天气和实际执行器组合仍未覆盖。机器结果：[B1 跨配置长时段审计](../results/agc_b1_cross_configuration_long_horizon_audit_20260919.json)。

新增 B1 共享通风—天气—实际执行器稳定性边界审计：六团队各完成 24 小时、5 分钟天气/执行器输入与 5 秒内部步长回放；同一干空气质量流同时服务显热、水汽和 CO₂通量，中央守恒残差均低于 `1e-9`，原始数据未修改。该证据关闭了“该组件组合尚无实际执行器/天气稳定性覆盖”的局部开放项，但仍不证明 AGC 几何校准、整温室预测能力或全配置收敛。机器结果：[B1 共享通风稳定性审计](../results/agc_b1_shared_airflow_realized_weather_stability_audit_20260919.json)。

新增 B1 预注册整状态收敛阈值：固定记录温度、空气水量、CO₂库存和中央求解器残差的候选阈值，并对现有合成 1 小时/6 小时比较及固定步长场景执行审计；已完成比较均通过，但跨配置 `warm_open_dry_gradient` 的 1 秒正性失败仍显式保留。该结果只建立局部数值验收边界，不代表全配置或 AGC 条件已收敛。机器结果：[B1 收敛阈值注册表](../results/agc_b1_whole_state_convergence_tolerance_registry_20260919.json) 与 [B1 收敛阈值审计](../results/agc_b1_whole_state_convergence_tolerance_audit_20260919.json)。

新增 B1 六团队轨迹级收敛审计：在相同 5 分钟天气和实测屋顶窗位边界下，对 2.5 秒与 5 秒内部步长保留并比较 289 个边界点；六团队均完成，最大温度差 `0.0091 °C`、最大湿度比差 `4.24×10^-6`、最大 CO₂差 `0.155 ppm`，均在预注册数值阈值内。该结果仅验证共享通风组件的数值轨迹一致性，尚未覆盖完整多节点通量网络或独立留出预测。机器结果：[B1 实测天气轨迹收敛](../results/agc_b1_measured_weather_trajectory_convergence_20260919.json)。

新增 B1 六团队多节点轨迹收敛审计：在选定的 1 小时实测天气/实际执行器窗口中，对完整候选多节点链的 0.5 秒与 1 秒内部步长进行比较；覆盖玻璃、地面、土壤、冠层、热幕、顶部空气和主空气节点，以及室内/幕上水汽和 CO₂。六团队均通过预注册阈值，最大热节点差约 `0.00213 °C`、最大 CO₂差约 `0.00645 ppm`。该证据仍不是整季预测或独立留出验证，候选参数和隐藏状态初始化仍为分析情景。机器结果：[B1 多节点轨迹收敛](../results/agc_b1_multinode_trajectory_convergence_20260919.json)。

新增 B1 多窗口多节点收敛审计：在早期、中段和后段三个互不重叠的 30 分钟窗口中，六团队均完成 0.5 秒/1 秒多节点轨迹比较并通过同一预注册阈值。该结果把证据从单窗口扩展到多个时间位置，但仍未覆盖完整 24 小时、多天气条件或独立留出隔间。机器结果：[B1 多窗口多节点收敛](../results/agc_b1_multinode_multiwindow_convergence_20260919.json)。

新增 B1 步长策略决策审计：当前默认保持固定步长；跨配置出现正性边界时只拒绝该步长并保留诊断，不允许默认自适应重试或状态裁剪。自适应求解器若后续引入，必须作为单独候选重新建立收敛、守恒和审计合同。机器结果：[B1 步长策略决策](../results/agc_b1_step_policy_decision_20260919.json)。

新增 B7 时间/隔间联合留出 gate：联合检查两个 24 小时 retrospective artifact 的无未来执行器回放、无留出拟合、团队集合互斥和模型 hold 边界。当前覆盖 5 个团队，`reference` 尚未覆盖；因为两个源文件都明确不是 untouched test，联合 gate 保持 `untouched_final_test_ready=false`，不把 retrospective screen 误报为最终泛化验证。机器结果：[B7 联合留出 gate](../results/agc_b7_combined_holdout_gate_20260919.json)。

在此基础上新增固定步长安全策略候选：从正性边界诊断读取允许步长，按 0.8 安全因子给出建议值；超限时只拒绝该固定步长，不执行状态裁剪或隐式自适应重试。该策略尚未改变 V2 默认积分器，正式自适应求解器仍需单独决策和验证。

固定步长策略测试加入后的全仓库回归为 `631 passed, 0 failed`（482.90 s）。

新增 B5 晋级门槛 fail-closed 审计：形式化候选门槛的 180 条失败记录与首条温度 RMSE 超阈值证据保持完整，`promotion_status=hold`、`model_status=experimental`；B8 readiness 同时保持 `ready=false` 并包含 `b5_parameter_validation=not_passed` 阻塞项。该审计明确敏感性分析不等于参数验证，也不允许用滤波或残差排序静默替代独立留出验证。机器结果：[B5 晋级门槛审计](../results/agc_b5_promotion_gate_fail_closed_audit_20260919.json)。
