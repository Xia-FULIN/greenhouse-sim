# T7 现有数据约束下的子系统模型决策矩阵（r31）

本版在保留 r5 既有组件裁决的基础上，补入当前来源绑定的全时段执行器共变、控制参数—实测输出对应和事件描述复核，并补齐独立的自然通风条目。没有改变物理默认、V1回放路径或模型晋级状态。

## 全时段控制与执行器证据

六队完整CSV共 129,966 行，manifest匹配；129,876 个完整五分钟区间中，单通道变化 38,233，多通道同区间变化 26,019，未检出阈值变化 65,624。

17组设定值/ViP—实测输出字段按官方元数据逐队核对；事件分析历史汇总可由当前源码和数据复现。描述性严格事件片段为通风 245、幕 68、LED 85。这些计数不构成因果响应、独立预测或物理参数辨识。

## 自然通风：结构可守恒，流量参数未辨识

裁决：V1_legacy_for_reference; shared_airflow_candidate_scenario_for_conservation_only_not_calibrated。

最小结构：Keep frozen V1 as the retrospective reference. If the candidate physical boundary is exercised, one shared air-mass flow must drive sensible heat, water-vapor and CO2 transport; effective opening geometry and flow coefficients remain explicit bounded scenarios, never three separately fitted climate gains.

停止条件：Do not promote the tested fixed-geometry M1 scenario: existing exposed T6 conditional comparisons show RH degradation and no consistent joint multi-output gain; this is not independent prediction validation. Do not infer physical airflow from window position or contemporaneous setpoint/output changes. Retain the shared-flow structure only as a conservation candidate until a preregistered team/time-block evaluation gives stable joint T/RH/CO2 gain across plausible effective-flow values; otherwise keep it scenario-only and retain V1 for reference. These channel counts alone do not justify adding top-air or window-flow hidden states.

## 组件裁决（状态不变）

| 子系统 | 采纳状态 | 当前边界 |
|---|---|---|
| natural_ventilation | candidate | V1_legacy_for_reference; shared_airflow_candidate_scenario_for_conservation_only_not_calibrated |
| screens_and_top_air | candidate | effective_single_zone_candidate; multi_node_scenario_only |
| hydronic_heating | experimental | derived_interval_proxy_for_historical_replay; measured_pipe_temperature_UA_scenario; valve-driven_hydronic_state_chain_scenario_only_not_replayable_from_published_outputs |
| co2_supply_and_crop_exchange | candidate | metered_interval_supply_plus_shared_ventilation_plus_aggregate_net_exchange |
| led_and_radiation | candidate | measured_LED_and_PAR_with_derived_energy_proxy_and_fixed_radiant_scenarios |
| crop_transpiration_and_canopy | experimental | low_order_paired_water_latent_heat_scenario |
| irrigation_and_root_zone | candidate | observed_boundary_accounting_then_optional_single_inventory_candidate |
| fogging | watch | unobserved_boundary_scenario_only |
| control_sensor_and_delay | experimental | observed_output_replay_and_surrogate_virtual_control |

## 子系统停止条件

### natural_ventilation

Do not promote the tested fixed-geometry M1 scenario: existing exposed T6 conditional comparisons show RH degradation and no consistent joint multi-output gain; this is not independent prediction validation. Do not infer physical airflow from window position or contemporaneous setpoint/output changes. Retain the shared-flow structure only as a conservation candidate until a preregistered team/time-block evaluation gives stable joint T/RH/CO2 gain across plausible effective-flow values; otherwise keep it scenario-only and retain V1 for reference. These channel counts alone do not justify adding top-air or window-flow hidden states.

### screens_and_top_air

Do not retain top-air/screen-temperature/liquid-film states unless multi-output main-zone held-window gains persist across initialization and permeability/condensation prior ranges; never fix RH failure by clipping or relaxing the state bound.

### hydronic_heating

不得用派生代理声称交付热量或 UA 已验证。不得从设定值、VIP、管温或派生能耗代理推断供热阀位，也不得将缺失阀位补为零。除非本地证据边界改变，否则阀位动态和管路热储能不得进入实测输出回放。没有未参与选参的时间窗上稳定的多输出增益，且没有独立观测到的供热输入边界时，不增加额外管路或辐射状态。

### co2_supply_and_crop_exchange

Do not infer valve delivery from VIP/binary actuation or fit per-window crop uptake. Do not split uptake and respiration unless existing measurements make the terms identifiable; exclude or explicitly flag unresolved reset-crossing intervals for mass closure.

### led_and_radiation

Do not treat the lighting-energy channel as independent validation of LED power or fit lamp efficiency from it; do not double-count it with LED-derived energy. Do not add a lamp-temperature state or freely fit heat partition from indoor temperature alone. Retain more radiation bands only if PAR and thermal outputs improve jointly across held conditions.

### crop_transpiration_and_canopy

If plausible priors change the sign or ranking of T/RH/CO2 response, keep the mechanism as a scenario. Do not add tCan, dynamic LAI or stomatal submodels without stable held-out multi-output gain and independent state constraints.

### irrigation_and_root_zone

Until duration, delivered volume, and denominator are reconciled, do not fit root-zone capacity or silently convert duration to mass. Do not add multi-compartment soil states unless held-out drainage/water prediction and ledger closure improve robustly.

### fogging

Do not calibrate or promote nonzero fogging without a realized output or independent water/mass-balance evidence.

### control_sensor_and_delay

Do not infer controller internals or causal actuator/sensor delays from cross-correlations. Keep 0/5/10/20/30-minute delays as scenarios; defer EKF/UKF until observability, timing, and boundary semantics are established.


## 统一晋级门

新增状态或自由参数必须同时满足观测可约束（或明确固定先验情景）、等价参数响应稳定、按连续时间块/隔间留出的联合多输出实际收益、初值/边界稳健和复杂度成本门。未通过时退回简单结构或保留情景；这不等于物理机制不存在。当前仍维持冻结 V1 回顾性参考，所有新候选 `experimental / hold`。

机器矩阵及逐文件 SHA-256：`docs/results/agc_t7_existing_data_component_model_decisions_20261021_r3.json`。

## 新增：慢热结构参数等价性与停止决定

### 事实核验

已对既有训练目标 0.1% 描述性容差内的67/375组P1参数，在固定的3个评估隔间×4个120分钟窗口上运行，共804个组合，失败0。使用当前源码重跑后，121个加载源码文件哈希和7个输入文件哈希全部匹配；与早期结果逐组合、逐输出、逐预测时距精确一致。窗口和数据有既往开发暴露，因此这不是独立验证。

### 裁决

聚合慢热结构只保留为有界先验情景，不在同一批窗口上继续加密参数网格，也不增添玻璃、顶部空气、冠层、地面、幕布等独立隐藏温度状态。参数网格在训练目标上存在大量近等价解；条件输出差异并非处处同向，多输出 RMSE 改变量小且混合。继续提高训练拟合不足以选择唯一物理解释。

这里不是 Raue 意义上的正式剖面似然区间：当前残差似然假设未经验证。当前源码精确复现只补强可复现性，不消除数据暴露，不证明物理储能不存在，也不构成独立预测或决策效用验证。

| 新增子系统 | 状态 | 推荐边界 |
|---|---|---|
| thermal_storage | candidate_scenario_only | V1回顾性参考；P1聚合结构仅有界情景；不设多节点默认 |

机器结果和来源哈希见 `docs/results/agc_t7_existing_data_component_model_decisions_20261021_r6.json`。候选状态保持 `experimental / hold`，V1默认不变。

## 自然通风：近等价流量尺度的当前源码复核

原先训练目标5%描述性带选出的0.05和0.1两个面积倍率保持冻结；在原有3队×10个窗口上复跑60个组合，全部完成。当前输入manifest哈希及127个加载源码哈希通过，逐窗口/时距/输出误差对象及汇总与旧结果精确一致。窗口此前已暴露，因此这只是当前版本的可复现性检查，不是独立验证。

最佳尺度0.05触及六点搜索网格下界；它不能解释为真实AGC窗面积或换气率。单一面积倍率无法区分有效开口面积、流量系数、防虫网阻力、泄漏和有效混合空气体积。M1保留为情景，V1仍作回顾性参考。共享空气质量流同时服务显热、水汽和CO₂的守恒结构仍有物理一致性，但当前实证不支持将M1参数化晋级为默认，也不否定共享流机理本身。候选保持 `experimental / hold`。

机器矩阵：`docs/results/agc_t7_existing_data_component_model_decisions_20261021_r7.json`。

## 供热边界：当前源码复核

在同一批60个既有窗口、既有参数与互斥热输入下，当前源码复跑的基线逐窗与冻结 T6 r7 完全一致；UA候选的逐窗输出、汇总指标和窗口方向计数与此前 r2 完全一致。输入数据与manifest及冻结T6一致，129个本地加载源码哈希全部匹配。该证据只证明这批已暴露条件传播结果可复现，不是独立预测验证，也不说明UA参数或实际供热量正确。

停止条件不变：发布能耗列是同刻管温—室温差公式的派生代理，不能与管温UA通量叠加；管长、管径、效率仍是分析者情景。没有实际阀位、泵状态或独立交付热量观测，不回放阀位驱动水力链，也不增加管路储能/辐射隐藏状态。若未来已有观测条件不变且候选没有稳定的未参与选择时段预测或决策收益，退回最简边界。

机器矩阵：`docs/results/agc_t7_existing_data_component_model_decisions_20261021_r10.json`。模型仍为 `experimental / hold`，V1默认路径不变。

## 幕间交换：当前源码复核与复杂度停止

同一批六队已暴露的幕位事件窗口，幕间双向干空气交换启用/关闭两臂均完成；五个记录的分析源码哈希与工作区匹配，六队CSV均匹配manifest。与旧r2相比，代码更新后的逐窗数值记录不完全相同，因此本版仅报告当前源码的结果，不沿用旧r2的效应数字。

差值定义为‘关闭交换 − 启用交换’的队内端点RMSE；正数表示关闭臂误差更高。下表是六队等权描述均值，不是跨队独立样本推断：

| 输出 | 六队等权平均差值 | 关闭臂更差 | 关闭臂更好 |
|---|---:|---:|---:|
| 温度 | +0.1184 °C | 3/6 | 3/6 |
| RH | -3.43 百分点 | 2/6 | 4/6 |
| CO₂ | -24.29 ppm | 2/6 | 4/6 |

方向在团队/输出间混合，不能证明物理交换不存在，也不识别顶部空气状态是否必要。现有数据没有顶部空气温湿度；事件窗口此前已参与开发，且设备共变。保持单区有效幕效应为最小默认候选，顶部空气/幕温/液膜状态只作先验情景；不据此拟合渗透率或增加状态。只有按连续时间块留出、跨先验范围和初始化仍有稳定联合多输出收益时才保留复杂状态，否则回退简单结构。

机器矩阵：`docs/results/agc_t7_existing_data_component_model_decisions_20261021_r12.json`。模型仍为 `experimental / hold`，V1默认路径不变。

## 作物蒸腾/冠层：当前数据与源码停止审计

当前六队字段覆盖审计与既有数据审计逐项相同；未发现直接蒸腾或潜热字段。Agrifusion 同刻微气候温湿度有 10,190/22,621 行（45.05%），其余五队没有此联合覆盖；该信号代表局部空气，不是冠层温度。Plant mass、plant density 与 Vivent 分别是稀疏质量/密度及微伏生理信号，不能替代瞬时水汽通量。

当前源码下以同一60个已暴露窗口重跑 V1 聚合蒸腾/光合气候反馈开关，基线与冻结 T6 r7 60/60 窗逐窗一致；129个加载源码哈希全部匹配，逐窗结果和团队/总体指标均与先前r2完全相同。旧的附加比较器有 7 个源码哈希已失配，已明确排除其匹配数作为当前结论依据。

作物反馈消融的差异依赖输出与时距：120分钟关闭反馈后温度RMSE仅改变约−0.000006°C，RH增加0.132个百分点，CO₂增加17.803 ppm；较短时距 CO₂ 方向不同。它只表明当前已暴露条件传播依赖固定作物先验，不能判断真实蒸腾有无，也不是自由运行预测验证。更重要的是该试验评估 V1 低阶聚合反馈，不验证 V2 的 GreenLight/Vanthoor 多参数冠层方程。

裁决：保持一个成对水汽—潜热 aggregate 为显式、默认关闭的情景，不拟合蒸腾系数，不增加冠温、动态LAI、气孔阻力或根区水库存状态。Agrifusion微气候只用于本队局部空气观测检查；需要时间块留出且跨先验/初始化稳定的联合输出收益后，才重开复杂度评估。

机器矩阵：`docs/results/agc_t7_existing_data_component_model_decisions_20261021_r13.json`。模型仍为 `experimental / hold`，V1默认路径不变。

## CO₂剂量：当前源码共同支持复核

当前 schema/adapter/script 与六队数据哈希核验后，129,888/129,888 个合格样本精确对齐天气，覆盖 6 队；描述性共同支持统计与上一版本一致。该结果不提供剂量效应：没有精确零剂量对照，近零值不是已知检测限，计量区间端点及跨复位语义未解决。因此不拟合剂量响应，CO₂供给、通风损失和作物净交换继续分项、候选/情景化。

## LED→PAR：当前源码周块复核

六队低辐射且 blackout 幕闭合的 59,884 条记录中，32,743 条进入12周留出评分。共享有效LED项 RMSE=4.237，无LED基准 RMSE=53.844；团队特异斜率相对共享项只改善 0.032 RMSE，且仅 5/12 周胜出。保留单一、有域限制的 PAR 观测预测增量；不把它接成灯具物理热/光分配，不新增团队参数或灯温状态，并防止与已有 LED 光子通量重复计入。该回顾性周块结果不是独立验证。

整体状态仍为 `experimental / hold`；上述当前源码复现加强的是产物可追溯性，不提升模型验证或晋级状态。

## 灌溉、根区与雾化：当前源码复杂度停止复核

现有供水/排液序列审计、根区候选事件与基质探头响应审计、雾化遥测边界审计均以当前源码重算，并与已保存结果逐项完全一致；六队数据哈希匹配。此处的“完全一致”是再现同一证据，不是新增独立数据或新增可辨识信息。

根区输入仍有 `water_flow_duration` 的 shot-count 与 minute/measurement 语义分支；排液在日内出现下降，不能按简单单调累计量闭账；相对介电率探头没有支持转成体积含水率/库存的本地校准。故不将供水时长换算成水质量、不把排液简单差分成真实流量，也不推荐新增自由根区库存状态。保留原始探头回放及边界情景。

雾化方面，六队字段元数据和数据列仍无雾化执行遥测或专用水表。湿度亏缺 setpoint/VIP 是控制相关字段，不能还原实际雾率；没有遥测也不能证明田间雾化为零。只保留明确命名的关闭/有界开启情景，不用 RH 残差拟合雾化增益。

模型继续 `experimental / hold`。若未来仅靠当前数据仍无法给出闭合输入质量和库存映射，这些项应长期停留在情景/观测诊断层，而非为形式上的完整链路增加不可约束状态。

## 控制/传感器时间语义：当前源码复核

B5 通风滞后诊断以当前源码和六队数据重跑，逐队结果与此前 r3 一致，记录的全部输入及代码哈希均匹配；使用精确 UTC 端点和连续五分钟质量分段。该分析的输入是 V1 经验通风率代理，不是 P1 共享空气质量流；相关值描述代理与后续气候观测变化的同现，不识别控制命令到执行器、雾化到湿度或传感器采样到读取的因果延迟。

B6 可用时间和情景门控审计也与保存结果精确一致：发布数据没有逐记录 `available_time` 或控制器读取时刻；0/5/10/20/30分钟情景均为接口边界测试通过，不是 AGC 延迟分布估计。因此未知可用时间继续 fail-closed；这些情景可用于敏感性分析，不可用于选出所谓“真实延迟”。EKF/UKF 与延迟参数仍不晋级，状态为 `experimental / hold`。

## 收获与经济结果：当前数据下的停止规则

六队 `harvest_date` 日序参数与各自发布序列末行本地日序相符，但不是独立采收执行遥测。人工 Harvest 是回顾性结果，逐株字段覆盖和汇总分母存在差异，且植物是隔间内子样本。成本比较 Notebook 读取 IDEAS/Reference 的登记序列，按日换算每盆运行成本，不读取 Harvest、也不计算完整利润；Notebook 本身未登记入 manifest，使用机器绝对路径。密度/时间敏感性输出已登记但其生成程序/完整假设未追溯。

因此保留终点结果描述与可检查的成本诊断，不增加连续产量/经济隐藏状态；敏感性输出只作情景，不作为物理参数拟合或决策效用验证。只有现有数据支持完整复算，且预先锁定的留出预测/决策增益跨隔间、时间块和近等价参数场景稳定，才重开复杂度。结果仍为 `experimental / hold`，V1 默认不变。详细边界见 `agc_t7_harvest_economics_boundary_20261021_r2`。

## T5 参数区间适用性与停止决定

当前用途下的复杂度筛选决定已完成，但正式统计参数区间没有完成，也不应从现有结果声称完成。T5 残差审计显示重尾、部分输出剩余窗口内自相关及明显窗口尺度差异；profile 结果是有限网格描述剖面，工作 VAR(1) 似然未通过误差结构支持门。现有七个队伍/天气 CSV 哈希仍匹配 manifest，相关6项测试通过。

决策：维持 V1 作为简化参考，聚合热储能保留为有界情景；停止在同一批已暴露窗口上继续加密或扩展参数网格。此决定不等于结构态不存在，也不声称 Raue 式似然比区间。若未来确实需要正式统计区间，先用现有数据提出并校准误差/协方差模型，再冻结参数化、剖面方案和验证分割；否则维持当前情景表示。全局状态仍 `experimental / hold`。

## T1 数据角色与暴露边界

当前 manifest 24/24 文件哈希匹配，但不代表所有文件都是独立原始观测。团队总表是六队 CSV 的重打包；GDD 摘要的来源/基温依据未闭合；图像检测表有71条带文件名记录和1条空行，原图及计数质控未能在当前工作区验证；设备响应摘要和密度/经济表按既有专项审计继续隔离为来源未解或情景。暴露账本仅是已有哈希绑定证据下界，不能证明未触碰的外部留出存在。

门控：不得将重打包或来源未解派生物计为独立样本、校准标签或验证真值；同一数据内切分只能报告为内部评价。隐藏节点须在预先冻结的内部时间/团队留出上，对可观测目标产生跨先验与初始化稳定收益，否则退回简单结构或保留情景。此项只收紧证据/样本角色边界，不改变 V1 默认或模型状态。

审计依据：`docs/reports/agc_t1_supplementary_data_use_boundary_20261021_r1.md`；机器矩阵及来源哈希：`docs/results/agc_t7_existing_data_component_model_decisions_20261021_r19.json`。全局仍 `experimental / hold`。

## r20 可复现性说明

r19 首次聚合测试在生成不可变文件后再次运行时，测试夹具撞上版本防覆盖保护并失败；这不是模型或数据审计失败。r20 保留 r19 文件不变，修复后的测试将目标文件路径置于 pytest 临时目录，不写入版本化结果。该修复只验证审计矩阵契约，不改变数据结论或模型状态。

## r21 验收口径

当前来源矩阵通过构建时 SHA-256 登记；测试只读生成的不可变结果，不重复调用写入型构建器。T1结论、V1默认和 `experimental / hold` 状态不变。

## r24 当前时间语义来源复核

B5 六队精确时间戳滞后分析在不更改窗口、筛选、参数或指标的前提下，以当前源码重算；逐队指标与 r4 完全一致，记录的 140 个加载源码输入哈希均匹配。B6 可用时间和延迟情景边界与保存结果精确一致。该证据仅确认数据配对及软件门控可复现，不识别真实动作或传感器延迟；`available_time` 未知继续 fail-closed。

本版本只把时间语义子结论绑定到当前源码。基础 r21 矩阵的其他来源哈希保存在 `historical_source_artifact_sha256_unrevalidated`，不把它们冒充当前源码重跑。模型保持 `experimental / hold`，V1 默认不变。

## r25 补充设备响应 profile 重建边界

当前发布包中的 IDEAS 与天气数据可按本地 notebook 候选单元重建 profile 的五列：Tout, Vent_Pos, Energy_Screen, Blackout_Screen, Lighting；逐箱误差仅为浮点舍入量。该 notebook 不在 data manifest 且不导出 CSV，因此这证明候选计算可复现，不证明官方发布表由其生成。重建范围只有 IDEAS 单队、8个 Tout 箱的描述性均值；不是动作孤立响应。Heating_Activity 的数值缩放虽与供热能量/600秒吻合，但单位和意图未记录；change 表生成链仍未知。两表不用于执行器参数拟合、因果动作识别、模型选择或预测验证。

本版本仅更新时间与补充摘要来源边界；没有新增温室状态或改变默认。历史 r24 对 B8 builder 和 r24 注册测试的旧哈希移至 `superseded_source_artifact_sha256`，其余来源哈希逐项复核后重新绑定。其他继承来源哈希仍单独保留为未重新核验历史材料。模型继续 `experimental / hold`。

## r26 来源封存

r26 仅因 B8 注册器更新而重新绑定当前来源。r25 注册测试已作为被替代的历史测试留档；其余 r25 当前来源哈希逐项匹配后复用。没有改动模型方程、模型默认、数据或 adoption 状态；B5/B6 延迟仍未知，补充摘要仍不作为执行器响应证据。

## r27 来源封存

r27 只重新封存 r26 的登记来源：其余输入/分析来源逐项核对后保持不变；变化仅涉及计划记录与 B8 捕获器注册代码。没有重跑温室轨迹、参数拟合或经济情景，没有改变 harvest 结论：继续作为回顾性结果层，不增加动态产量/经济隐藏状态；经济效用仍未建立，模型状态保持 `experimental / hold`。

## r28 来源封存

r28 仅更新 harvest 边界矩阵的来源登记。与 r27 相比，过期项严格限定为 B8 捕获器与其登记测试文件；这些文件不参与 harvest 数值或结论生成，原 SHA-256 保留在 `superseded_source_artifact_sha256`。其余数据、审计、结果和模型来源仍逐项当前哈希校验。未重跑温室、未重拟合参数、未改变 harvest 结论；动态产量/经济状态不进入推荐结构，状态仍 `experimental / hold`。

## r29 当前来源重封存

本次唯一失配来源为 `tests/test_b8_harvest_economics_r28_registration.py`、`tests/test_t7_component_model_decisions_r28.py`；它们只改了过期拒收契约测试，不参与数据筛选、数值结果或模型裁决。旧摘要哈希移至 `superseded_source_artifact_sha256`，其余 r28 活跃数据、分析、方程、结果和来源哈希逐项匹配当前工作区。没有重跑温室、重拟合参数、改变模型方程/默认、改变结论或使用新数据。该重封存只恢复矩阵的来源可追溯性，不构成新的物理或预测验证；状态继续 `experimental / hold`。

## r30 观测缺口与语义歧义分栏

本版仅把 CO₂ 交换、根区水量两条链中原先混写的“未观测/未解决”拆开：未观测指现有发布通道没有直接测量或校准量；未解决指通道虽存在，但计量、重置或时间边界无法唯一解释。该区分没有新增数据、重跑轨迹、拟合参数或改变物理方程/默认；相关量仍不得伪装为已观测通量，动态库存继续留在情景或禁用层。更新细目以机器矩阵 `observability_boundary_revision` 和对应子系统字段为准。

## r31 残差工作误差模型与停止复杂度的绑定

当前源码复核仅重放既有 12 个两小时训练窗。P1−V1 条件高斯 VAR(1) 工作分数在 15/30 分钟块为正、在 60/120 分钟块为负，模型排序随分块长度反转。该分数对误差相关结构和块边界敏感，且残差并非纯测量噪声；因此正式剖面似然区间不适用，不能据此挑选聚合热储能参数或继续加密网格。热储能保留为有界情景，V1 仍是回顾性参考。这不否定慢热惯性的物理存在。此版只绑定已有当前源码审计，没有新增切分、拟合或全天回放，也不改变方程、默认或晋级状态。机器证据及哈希见矩阵 `residual_error_model_admissibility`。
