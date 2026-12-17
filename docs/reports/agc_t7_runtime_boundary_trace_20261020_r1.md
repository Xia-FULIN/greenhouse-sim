# T7 运行时边界与证据追踪

审计对象：当前 V1 历史回放与 V2 统一运行时的实际字段流向。目的不是重估参数，而是确认控制意图、已实现设备状态、区间计量和物理通量没有混用，并标出仍与现有数据语义不一致的旧路径。

证据层级：**代码事实**指当前函数/配置的可观察行为；**数据事实**指本地 schema/字段审计；**解释**是这些事实对可支持用途的含义；**处置**是模型采用建议。外部 GreenLight 和 Greenhouses Modelica Library 仅用于方程/端口结构对照，不能证明 AGC 参数或状态值。

## 结论摘要

- 当前 V2 AGC 适配器把可瞬时读取的窗位、幕位、灯位映射为实测物理输出；管温明确作为观测，不假扮执行器位置。区间/累计计量（CO₂剂量、灌溉时长、能源、排液）不进入物理执行器状态。
- V1 `step_observed_output` 仍有历史兼容缺口：它用 `irrigation.max_flow_kg_m2_s × min(dt, irrigation_duration)` 将语义未确认的灌溉时长转成水质量；另外 V1 用单一开窗平均值进入旧模型。冻结基线不可静默改写，但新证据分析不得把这两项说成实测流量/独立双窗流。
- CO₂逐行剂量在 V2 通过显式声明计量语义进入剂量账本；累计阀开分钟与剂量、二值输出不是同一个输入。reset 对齐未解决时，不应声称跨 reset 的 CO₂质量闭合。
- 供热实测能耗优先于 V1 的管温代理；二者是互斥热输入边界。V2 管温进入传感/观测侧，不能单凭温度读数断言热量传递。
- 灯位和 PAR 有实测约束；电能至 PAR/热量的分配仍是情景。作物蒸腾、光合吸收、根区水库存含未观测状态/先验；不能拆成已校准的独立过程。没有 AGC 雾化实际输出。
- 气候计算机仅为 `ClimateComputerSurrogate`。无逐记录 `available_time` 时，控制器拒绝把未知可用时刻的 setpoint/观测当成即时信息；延迟情景不是延迟估计。

## 子系统运行链

| 子系统 | V1 当前运行行为（代码事实） | V2 当前边界（代码事实） | 数据支持与缺口 | 推荐状态/用途 |
|---|---|---|---|---|
| 通风 | V1 兼容路径把迎风/背风开度平均后给旧模型；可选的有效热/湿/CO₂通风增益彼此独立。 | V2 可分别读取两扇屋顶窗的实测开度；共享空气流候选要求实际窗状态和显式几何，单一 `shared_mass_flow` 再分配热、水汽、CO₂。缺几何应走显式 fallback，不继承 GreenLight 默认窗尺寸。 | 窗位覆盖高，但没有有效开口面积/压降/网阻/实测换气量；T6 当前单一几何情景使 RH 明显恶化且参数轴触及扫描边界。 | 现状 V1 兼容；共享流为 `candidate/scenario_only`，当前几何不进入推荐配置。 |
| 幕布/顶部空气 | V1 将幕位用于等效透光/热损折减；运行默认 `screen_heat_loss_reduction=0.35` 是占位值。 | 实测两类幕位保持独立输入；多节点候选可表示上下空气、玻璃/幕布热湿通量，但隐藏温度/液膜需要显式初值与参数来源。 | 有幕位、主区 T/RH/PAR；无顶部空气、幕温、幕面液水观测。multi-node 5 秒全局回放仍有 5 个 top-air RH 边界失败；未获隐藏节点 AGC 验证。 | 主运行采用单区有效项；多节点仅 `experimental scenario`，保留失败。 |
| 供热 | 实测区间能耗可优先作为有效热输入；仅当 meter 缺失时用管温代理，避免重复计热。 | 管温在观测适配器中是 `realized_observation`/温度观测而非阀位；管道候选通过实际执行器状态返回 FluxBundle。 | 能耗与管温有覆盖；有效热效率、管几何和管—空气/表面分配没有被独立辨识。 | 历史条件传播优先 meter；管温—有效 UA 为独立 `candidate`，不能与 meter 同时注热。 |
| CO₂ | V1 读取逐行剂量并用有效剂量—浓度转换；默认不以二值 actuation 状态门控；通风损失与作物吸收仍有旧式有效项。 | V2 分离 `co2_actuation_state` 的瞬时状态与 CO₂剂量计量；计量适配要求调用者显式声明 interval/cumulative 语义，剂量 flux 是单独组件。 | 逐行剂量语义有支持，但累计阀开分钟 reset 时间冲突、边界仍未完全解决；阀门质量流、作物净交换无独立真值。 | 使用语义审核通过的逐行剂量做历史供给边界；不从 VIP/二值状态反推剂量；reset 未解决区间标记不闭合。 |
| LED/光 | V1 根据实测灯位/功率映射光与热，默认热分配 0.35 为占位。 | V2 灯位为物理输出；LED 效应模块读取实测灯状态，短波/热分配及灯位在覆盖层上下的位置均登记为来源明确的候选假设。 | 有灯位、PAR、照明电量；无光谱/灯温/AGC 电能到 PAR 与显热的实测分配。 | 灯位和 PAR 可做条件输入/输出核对；光热分配维持固定情景，LED 热占位参数不称校准值。 |
| 作物/蒸腾 | V1 默认低阶蒸腾和光合 CO₂汇会参与状态传播，LAI/系数含先验。 | V2 GreenLight-style canopy flux 要求 canopy 温度、LAI、有效辐射、根区水和 CO₂库存等明确输入，产出配对水汽/潜热与 CO₂相关通量，不直接改状态。 | plant mass 覆盖约 23.83%，辅助冠层微气候约 7.84%，Vivent 信号约 16.36%，plant density 约 0.01%；不能视作全期冠层/LAI真值。 | 保留受限总蒸腾/净 CO₂交换情景；`tCan`、动态 LAI/气孔模型不进推荐配置。 |
| 灌溉/根区 | V1 历史观察路径把 irrigation duration 乘默认流率转质量；这是未经字段语义确认的 legacy mapping。 | V2 即时物理状态适配器不接收 duration 计量。V2 irrigation actuator 只响应明确的假设命令并根据占位流率产生水流；root-zone flux 使用实际水质量流而非时长本身。 | duration 单位是分钟，但命令/计量区间、体积与 floor-area/盆数映射未解决；基质信号覆盖约 80%，校准与空间分母不明。 | V1 结果冻结并附条件性警告；V2 只对明确模拟命令启用水流情景；AGC duration 仅作计量观测，不作为水质量。根区库存不校准。 |
| 雾化 | V1 没有已确认的雾化物理输出边界。 | fogging actuator/flux 可作为显式候选情景，但不能由缺失字段自动生成动作。 | 发布通道未确认实际雾化输出，也无独立施水质量闭合。 | `unobserved_boundary/scenario_only`；关闭情景不等于确认现场零雾化。 |
| 控制、传感与延迟 | 规则控制器为 surrogate；历史输出回放不等于 setpoint 到执行器的因果重建。 | V2 intent、约束命令、实现状态、物理 flux 和 observation queue 分层；控制器要求可用时刻，未知 availability 被拒绝。 | 没有原始气候计算机命令链、逐记录 controller read/available time 和传感器物理延迟。 | `ClimateComputerSurrogate`；延迟只做明确的 0/5/10/20/30 分钟情景，暂缓 EKF/UKF。 |

## 运行时参数快照（V1 registry）

当前参数登记有 78 项：72 项状态为 `placeholder`、6 项为 `data_initialized`，`calibrated=True` 为 0。所有 78 项均有对应 scenario range，静态检查确认区间没有越出各自通用 lower/upper bounds；这只证明登记和情景范围完整，不证明范围是概率先验或物理可辨识区间。运行时构建器把这些 value 直接放入 `SimulatorParameters`；占位值因此确实可能影响旧回放，不会仅因 metadata 标签而自动关闭。

六项 `data_initialized` 也不是最终校准：太阳热增益是探索性轨迹初始化；湿度通风系数是 pooled bounded diagnostic 初始化；PAR转换及灯具PPFD是描述性系数；CO₂剂量换算来自非边界 one-step fit；CO₂保留率由该换算与空气容量的组合表示、未独立辨识。它们应按参数证据登记说明使用，不得简写成“已校准”。

## 参考架构与采用边界

- GreenLight 固定版本提供状态、方程和文献溯源参照；Greenhouses Modelica Library 提供组件/端口及热、水汽、CO₂通量边界参照。当前 V2 的 typed `FluxBundle`/central solver 更接近后者的接口思想；状态/方程来源登记借鉴前者。没有直接把上游模型代码/参数注入 AGC 默认值。
- GreenLight-Gym2 的 action/observation/reward 分层只适合作为接口参照；其直接动作空间不等于 AGC 控制权限。
- 外部参考只能提供方程结构或组件组织，不能证明本地几何、参数、隐藏状态或控制逻辑；模型状态仍 `experimental / hold`。

## 已核实路径

- V1 观察回放及历史兼容变换：`greenhouse_digital_twin/core/simulator.py::Simulator.step_observed_output`。
- V2 实测物理状态适配：`greenhouse_digital_twin/data/command_adapters.py::observed_output_to_v2_physical_states`。
- V2 计量语义入口：`greenhouse_digital_twin/data/command_adapters.py::observed_output_to_metered_observations`。
- CO₂剂量边界：`greenhouse_digital_twin/climate/observed_co2_dosage.py::ObservedCO2DosageFluxGenerator`。
- 农业过程：`greenhouse_digital_twin/climate/canopy_transpiration.py::CanopyTranspirationFluxGenerator`、`greenhouse_digital_twin/climate/irrigation_effect.py::IrrigationActionEffectFluxGenerator`。
- 设备通量：`greenhouse_digital_twin/climate/led_effect.py::LEDActionEffectFluxGenerator`、`greenhouse_digital_twin/climate/hydronic_pipe.py::HydronicPipeFluxGenerator`、`greenhouse_digital_twin/climate/multinode_thermal.py::MultiNodeThermalFluxGenerator`。
- 现有语义依据：`greenhouse_digital_twin/data/schema_map.json`、`docs/reports/agc_b2_irrigation_duration_semantic_alignment_20260920.md`、`docs/reports/agc_b2_co2_interval_dosage_semantics_20261002_r1.md`、`docs/reports/agc_b4_agc_command_readback_coverage_audit_20260919.md`。

机器可读逐子系统裁决：`docs/results/agc_t7_existing_data_component_model_decisions_20261020_r1.json`。本报告是运行路径解释与取舍记录，不是模型验证结果。
