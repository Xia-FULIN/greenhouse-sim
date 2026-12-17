# V2 多节点热结构与幕间空气交换候选模型

日期：2026-09-17  
状态：`candidate / experimental`；`promotion_status=hold`  
默认启用：否；V1 与既有 V2 默认配置不变。

## 用途与边界

新增的 `MultiNodeThermalFluxGenerator` 是 V2 的通量生成器，不拥有状态更新权。它读取 `PhysicalState`、显式参数、天气边界和实测/模拟的节能幕实际位置，输出 `FluxBundle`；温度、干空气、水汽和 CO₂库存只由 `CentralConservationSolver` 更新。

当前实现是 B3 的一个**局部热网络候选**，不是完整温室/作物模型。已实现主空气与幕上空气、玻璃、冠层、地面、土壤、节能幕和遮光幕之间的部分显热/长波关系及幕上下空气/水汽/CO₂混合；也已有独立短波、玻璃凝结、管节点和根区库存候选。新增的 `CanopyTranspirationFluxGenerator` 让根区水、空气水汽和冠层潜热在同一个 `FluxBundle` 中闭合，但仍是简化蒸腾过程。双幕间独立空气腔、侧幕完整拓扑、凝结液膜/滞留、作物光合作用与生长反馈、完整根区—冠层水力状态和传感器模型仍未完成，故不得称为完整 B3。

## 固定节点和初始化

一次运行固定使用 `indoor_air`、`top_air`、`glass`、`canopy`、`floor`、`soil`、`thermal_screen`、`blackout_screen`。两种幕具有彼此独立的热容量、温度、显热/长波连接和执行器实际状态；两种幕位分别调节各自连接，不增删节点。聚合 `structure` 热容量不进入该拓扑，避免与显式表面容量重复计能。当前两层幕共用主空气/幕上空气作为相邻空气区，未建立夹层空气独立节点；相邻区映射仍是候选简化。

`initialize_multinode_state` 需要总空气体积、顶层空气体积、明确的顶部空气湿度比/CO₂先验，以及玻璃、冠层、地面、土壤、热幕和顶部空气的温度先验与来源。它按先验把既有总干空气、水汽和 CO₂库存分配至主空气和顶部空气，且检查分配后总库存不变。此分配是隐藏状态初始化假设，不是传感器观测或 AGC 识别结果；缺少有效体积或先验时初始化失败，不静默复制观测值。

## 方程和通量方向

### 节点显热

对显式连接的节点 `i,j`：

\[
Q_{i\to j}=K_{ij}(T_i-T_j)
\]

`K_ij` 单位为 `W m-2 K-1`，且全部通量以地面面积为基准。每条连接在账本中只生成一次；中央求解器自动对两端施加相反符号。对室外空气与深层土壤边界的热流为单边界热交换。

### 长波辐射

候选采用 GreenLight Vanthoor (2011) 第 8 章四次方温度差结构及 Greenhouses Library `Radiation_T4` 的端口关系：

\[
Q_{i\to j}=F^{*}_{ij}\,\epsilon_i\epsilon_j\,\sigma
\left[(T_i+273.15)^4-(T_j+273.15)^4\right]
\]

此处 `F*` 是用户配置的**按温室地面面积折算的有效交换因子**，不是未经面积换算的纯视角因子。当前简化网络没有解析各表面的真实几何视角、遮挡矩阵或每个节点的独立面积；有效因子需作为候选先验单独登记，不能由上游默认值冒充 AGC 参数。天空温度是显式扰动。AGC 发布 `channel_info.json` 对 energy/blackout screen 的 position 字段说明“0 means not used”；官方夜间遮光规则与六队实测数据支持较大 blackout 数值代表更高部署状态，但没有直接定义 100% 必然等于几何全闭，也没有证明位置百分比与有效覆盖面积线性。本地 `position/100` 作为闭合分数仍是候选代理假设，证据状态记为 `official_zero_endpoint_plus_observational_direction_inference`；它影响幕布辐射阻隔、节点分配与交换。

覆盖层对流按幕位在固定节点之间连续分配：幕全开时主空气—玻璃导度生效；幕全闭时幕上空气—玻璃导度生效。热幕—主空气/幕上空气的显热导度乘以闭合比例。节点不增删，幕位为 0 时热幕节点仍保留状态，但热幕相关显热和长波连接退至零。

### 幕上下空气交换

分别按两幕实际位置与候选材料流量参数计算热幕和遮光幕的穿流速度 `f_th`、`f_bl`，再依 GreenLight Katzin 2021 扩展 Eq. 7.38 采用串联层限制 `f_screen=min(f_th,f_bl)`；同一最终风量转换为质量流，用于两区热、水汽和 CO₂交换。单层速度结构参考 Greenhouses Library `AirThroughScreen`：闭幕材料渗透项与开幕缝隙浮力项相加。注意两来源对开幕缝隙项形式不同：Modelica 版本显式含幕宽，GreenLight 方程注册表版本不含；本候选采用含显式幕宽的 Modelica 单层形式，再采用 GreenLight 的 `min` 双层组合，因此是可追溯的混合候选，不是对任一上游完整方程的逐式等价实现。幕宽、两种幕材料系数均需显式给定，仍为文献/场景先验。当前合成试验中 `k` 值为 `0.01` 和 `0.005 m s⁻¹ K⁻⁰·⁶⁶`；压力测试范围为 `0.000161–0.01`，低端参考 Modelica 文档的材料样例，高端仅为本地合成压力测试边界。它们不是 AGC 现场识别值，也不应直接作为默认参数。

当前仍只有主空气与幕上空气两个固定空气库存节点；两幕之间没有独立空气节点。此映射符合 GreenLight 参考中的幕上下空气抽象，但 AGC 现场双幕几何未被确认。幕上下等量反向的干空气周转记录保持两个分区总干空气不变。**同一最终质量流** `m_dot` 同时生成：

\[
Q=m_{dot}c_{p,air}(T_{top}-T_{indoor}),\quad
\dot m_w=m_{dot}(w_{top}-w_{indoor}),\quad
\dot m_{CO2}=m_{dot}(x_{top}-x_{indoor})
\]

其中 CO₂质量通量由显式的 ppm—质量转换比例换算。三类记录都由同一 `m_dot` 计算，禁止另配互不相关的温度、湿度和 CO₂幕间“增益”。该机制只描述双幕作为串联阻力的幕上下混合/输运，不等于屋顶窗—室外的 `shared_airflow` 模型，也没有补全各空气分区的室外干空气质量边界。

### 玻璃内表面凝结（局部候选）

参照 Greenhouses Library `Cover` 的玻璃能量/水汽端口边界，当前实现一个显式的候选质量传递关系：

\[
\dot m_{cond}=k_{cond}\,\alpha_{zone}\,\max(0,w_{air}-w_{sat}(T_{glass},p))
\]

`k_cond` 是按地面面积计的待定有效传质系数；`alpha_zone` 随幕位把凝结源区分配到主空气或幕上空气。水汽库存经 `WaterMassFlux` 从该空气区流向 `condensate` 边界，潜热以 `LatentHeatFlux` 从该边界进入玻璃节点，采用显式汽化潜热常数。当前假设凝结水立即排走；没有玻璃水膜库存、滴落延迟或再蒸发。因此玻璃路径只验证空气水汽移除与玻璃潜热账本的耦合，不代表完整凝结过程。

### 节能幕与遮光幕凝结（局部候选）

GreenLight Vanthoor 2011 Eq. 8.44、Eq. 8.42 为热幕凝结/潜热给出传质结构；Katzin 2021 Eq. 7.39、7.41 对遮光幕给出相应方程。候选从主空气水汽分压 `vpAir` 与幕温饱和分压之差计算非负凝结率，按实际幕闭合度缩放换热系数，并分别产生 `indoor_air → condensate` 的 `WaterMassFlux` 和 `condensate → thermal_screen/blackout_screen` 的 `LatentHeatFlux`。潜热使用显式汽化潜热；同一凝结率同时决定空气水汽移除和幕节点热输入，中央求解器统一更新。

Greenhouses Modelica `ThermalScreen.mo` 说明幕面潜热端口、凝结水输送/滴落及忽略幕面液水储存的组件边界；`Cover.mo` 说明覆盖层可忽略蒸发，因为凝结水通常排出。当前实现不复制其源代码。它采用 GreenLight 的温度相关对流系数和压差传质函数，但将凝结水直接记到 `condensate` 排水边界，不模拟幕面液膜、向另一侧再蒸发或滴落延迟；也尚未建立玻璃凝结水膜状态。每个子步按玻璃、节能幕和遮光幕分别输出 `surface_condensate_outflow` 资源增量，记录被排出的水量及来源表面；中央求解器另计算空气与根区全部内部水库存的聚合残差。此账本是模型边界通量记录，不等同于 AGC 实测排水量。当前实现不含冠层、地面凝结；属于 `candidate/experimental`，不能视为 AGC 凝结参数识别。

### PAR/NIR 短波能量分配（单次通过候选）

新增 `ShortwaveEnergyFlux`，与以光子数表示的 `ShortwavePhotonFlux` 分离：前者参与节点能量方程，后者只更新 PAR 诊断状态。`ShortwaveRadiationFluxGenerator` 将实测/情景全局辐射按显式 PAR 比例拆为 PAR/NIR，并按“覆盖层→节能幕→遮光幕→冠层→地面”单次通过顺序分配吸收、透射和反射；幕层先后顺序是待核实的安装拓扑假设：

\[
G_{in}=G_{cover,abs}+G_{cover,refl}+G_{energy,abs}+G_{energy,refl}
+G_{blackout,abs}+G_{blackout,refl}+G_{canopy,abs}+G_{floor,abs}+G_{floor,refl}
\]

冠层截获率采用 Beer–Lambert 形式 `1-exp(-k*LAI)`；所有光学量和入射捕获系数由调用方显式给出。节点吸收通过 `ShortwaveEnergyFlux` 分别进入玻璃、节能幕、遮光幕、冠层和地面；反射损失记至天空边界。启用遮光幕实际输出时必须显式提供遮光幕透射率和吸收率，不复用节能幕参数；缺参会拒绝计算。各幕 0% 时视为打开、100% 时应用配置材料光学量。模型将每层幕的反射能量记至天空边界，不模拟层间多次反射。PAR 光子通量用显式 `umol/J` 换算，表示冠层截获 PAR，不代表某个观测传感器位置的完整测量方程。

GreenLight 固定版本将 `tauCovPar/Nir`、反射率、吸收率、LAI 相关 canopy 光学和屏位耦合起来；Greenhouses 文档也区分 PAR/NIR 光学性质。本地单次通过模型没有实现 GreenLight 的 canopy-floor-cover 多次反射、侧向/角度效应、散射 NIR、幕间多次反射/互反射或 LED 光谱。因此它是守恒的结构起点，不是成熟光学等价移植，也没有 AGC 参数校准。

### 管路热节点与加热候选链

当前保留两种互斥的管路输入模式。观测回放模式 `PipeHeatTransferFluxGenerator` 将唯一的 `heating_pipe` 实测/已实现管温转换为 `heating → indoor_air` 显热边界。自由运行候选 `HydronicPipeFluxGenerator` 则把 `pipe` 加入固定热节点拓扑，依据显式供水温度情景、模拟阀位和供水等效导度产生 `heating → pipe` 输入，随后由 pipe 状态经对流和长波交换向温室节点散热；长波目标现覆盖独立节能幕与遮光幕节点，并按两个实际幕位及显式 FIR 透射率调节到幕、玻璃和天空的长波路径。该路径结构参考 GreenLight 章 8 与 Katzin 2021 扩展中的 `rPipeThScr`、`rPipeBlScr`、`rPipeCovIn`、`rPipeSky`，参数仍为调用方先验。二者不能在同一仿真同时启用，避免对同一供热重复记账。

\[
Q_{pipe,air}=1.99\pi D L |T_{pipe}-T_{air}|^{0.32}(T_{pipe}-T_{air}),\quad
Q_{supply}=u_{valve}UA\max(0,T_{supply}-T_{pipe}),\quad
C_{pipe}\dot T_{pipe}=Q_{supply}-Q_{pipe,air}-\sum_j Q_{pipe,j},\quad
C_{pipe}=\tfrac{\pi L}{4}[(D_o^2-D_i^2)\rho_s c_s+D_i^2\rho_w c_w]
\]

这里 `D` 为对流式外径，`L` 为按温室地面面积归一的管长；容量式中的 `D_o/D_i`、钢/水热物性、供水等效导度 `UA`、管发射率和各长波有效交换因子均需显式登记范围、来源与证据等级。长波边界用 `Q_pipe,j=F_pipe,j*epsilon_pipe*sigma*(T_pipe,K^4-T_j,K^4)` 的节点对形式。GreenLight 固定归档的 `greenhouse_vanthoor_2011_chapter_8.json` 给出 `hPipeAir`、`capPipe`、`rPipeCan/Flr/CovIn/ThScr/Sky`；Greenhouses `HeatingPipe.mo` 则展示有限体积水力管组件和管口/热端口分离。当前用等效 `UA*(T_supply-T_pipe)` 代替实际水流与混水阀，并把辐射视因子/遮挡合并为显式 floor-area 系数。缺少 AGC 管路几何时，GreenLight 容量式所需输入由候选情景提供，不能回填为 AGC 测量。

AGC 暴露的是混水阀后管温测点，而非独立管壁温度；它只可作为观测回放值或管节点初始近似。阀位与供水温度在 AGC 数据字段中尚未确认为已发布的实际输出，因此 Hydronic 模式中的 `heating_valve_position_pct` 是模拟执行器输出、`heating_supply_temperature_c` 是情景边界，不得标为实测。新增 `V2HydronicHeatingActuatorStepper` 将受约束的无量纲 `heating_request` 映射为已实现阀位情景：最大阀位、阀位速率和初始阀位均须显式配置并带来源；没有实际初态时不启动。供水温度仍必须通过运行时扰动显式传入，执行器不会生成或猜测它。该接入闭合了命令到阀位状态的候选软件链，不等于 AGC 现场执行链已确认，也未证明映射/供水先验正确。中央求解器拒绝把观测管温边界模式和 hydronic 管节点模式混入同一个通量包；两种模式分别通过 `heating_input_mode` 标识。

## 冠层蒸腾候选（方程级移植）

新增 `CanopyTranspirationFluxGenerator` 按 GreenLight 固定归档 Vanthoor (2011) Eq. 8.47–8.52 和 Greenhouses Library `MV_CanopyTranspiration.mo` 的组件边界实现：叶片饱和水汽压与主空气水汽压之差，经叶片边界层阻力、辐射/CO₂/VPD/温度修正的气孔阻力换算为质量传递率。与 `ShortwaveRadiationFluxGenerator` 组合时，短波组件将“到达冠层上方”的PAR+NIR辐射作为显式诊断驱动，由复合层按声明的 provider→consumer 依赖注入蒸腾组件；该量是模型派生值，不是 AGC 直接观测。独立运行时，才允许通过场景扰动显式提供同名量。蒸腾组件仅输出 `root_zone → indoor_air` 水质量通量，以及 `canopy → evaporative_cooling` 潜热汇，中央求解器对空气水汽、根区水和冠层热量各更新一次。根区可用水按本子步库存限制，避免过量蒸腾。该候选当前直接用一条 root-to-air 通量表达蒸腾，没有叶片液态水库存。

参考差异明确暴露：Modelica 文件活动简化方程的 VPD 阻力上限为 3.8；GreenLight 存档方程注册表为 5.8。参数 `vapor_resistance_cap` 因此显式可配置，两个取值生成不同运行指纹；代码未将其中一个宣称为 AGC 真值。其余公式常数按上游 Vanthoor 表 8.1 作为文献先验，非 AGC 校准参数。复合层只允许唯一 provider、检查缺失/循环依赖，并在结果中记录派生驱动值与来源；同名外部扰动不能覆盖短波推导值。模型 adoption 为 `candidate/experimental`、晋级 `hold`；尚缺数据校准、跨隔间验证、根区水分胁迫、冠层液态水、光合作用/生长反馈和完整长时段复合运行验证。

## 参数、先验和来源

- 方程参考固定于 `GreenLight@e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f` 与 `Greenhouses-Library@89ae0e8097eb0751abce2013d304fa5f9c09b885`。
- GreenLight 提供状态命名、辐射/显热方程结构及论文映射；Greenhouses Library 提供 `Radiation_T4`、`AirThroughScreen` 端口/传热结构。
- 参数值由调用方显式提供，测试夹具数值仅为合成测试值。无运行时默认温室参数。
- 热容量、显热导度、长波有效交换因子、发射率、幕红外透射率、幕间流量系数、玻璃凝结有效传质系数、短波PAR/NIR分配与材料光学、幕宽、压力、比热和顶部空气体积均需登记单位、先验上下界、来源、校准状态和替代情景。
- 所有本地参数状态为 `literature_prior_not_AGC_calibrated`，未执行该网络的 AGC 参数校准或预测验证。

## 已有工程测试与尚缺验收

单元与合成运行测试覆盖：总库存守恒初始化、隐藏状态先验来源记录、参数拓扑完整性、双幕串联限流后同一幕间干空气流派生热/水汽/CO₂三类通量、两种幕各自状态/显热连接、开闭幕下覆盖层对流分配和幕面连接变化、玻璃/热幕/遮光幕凝结的空气水移除与对应表面潜热入账、短波 PAR/NIR 能量账本闭合及双幕独立再分配/遮光幕光学缺参拒绝、短波派生冠层辐射经显式依赖驱动蒸腾、供热命令→阀门状态→管节点→幕位相关长波通量→中央求解器推进、蒸腾同率扣减根区水/增加空气水并移除冠层潜热，以及快照恢复和内部交换守恒。上述合成运行均使用显式 synthetic 参数，不是 AGC 设备识别或预测验证。

已增加三种隐藏状态/幕位/边界压力情景的 1 h 多节点步长扫描，见 `docs/reports/agc_v2_b3_multinode_scenario_stability_r1_20260917.md`；该扫描只覆盖热湿/CO₂幕间网络，不含共享屋顶通风、短波、作物或管路耦合。尚需补充跨更多隐藏节点先验和参数组合的耦合扫描、完整综合链长时段刚性/极端边界测试、快照—恢复后的多节点确定性续跑、幕位语义与 AGC 字段映射复核、各隐藏状态跨隔间留出诊断；短波还需多次反射/双幕模型及 LED 光谱和电—光—热实测边界。工程测试通过不构成物理预测验证或模型晋级依据。

## 参考

- Vanthoor, B. (2011), *A Model-Based Greenhouse Design Method*, Chapter 8, equations 8.38–8.40 and Tables 8.3–8.4; pinned GreenLight source archive above.
- Greenhouses Modelica Library, `Radiation_T4.mo`, `HeatAndVapourTransfer/AirThroughScreen.mo`; pinned source archive above.
- GreenLight pinned archive: `extension_greenhouse_katzin_2021_vanthoor_2011.json` (`tBlScr`, `rBlScr*`, `rPipeBlScr`, `fBlScr`, `fScr=min(fThScr,fBlScr)`, `mvAirBlScr`, `lAirBlScr`) and `greenhouse_vanthoor_2011_chapter_8.json` (`rThScr*`, `tThScr`, `fThScr`, `mvAirThScr`, `lAirThScr`, `cond`); used for separate curtain states, serial air-flow limitation, curtain condensation, and radiative links.
- Canopy transpiration references: GreenLight `greenhouse_vanthoor_2011_chapter_8.json`, Vanthoor (2011) Eq. 8.47–8.52/Table 8.1; Greenhouses Library `Flows/VapourMassTransfer/MV_CanopyTranspiration.mo`. The VPD resistance-cap discrepancy (3.8 vs. 5.8) is retained as a selectable candidate parameter.
- 本地证据优先级、方程审查与许可边界见 `docs/knowledge_base/source_registry.yaml` 及对应 pinned archive 的许可证文件。这里只重写方程结构，不复制上游实现代码。
### 作物碳—生物量候选闭环（V2 初步）

V2 新增 `CropCarbonFluxGenerator` 与 `CropGrowthFlux`。它将仓库原有的低阶生物量增长/维持闭合以显式候选参数重接到 V2：当步冠层吸收 PAR 由短波组件诊断输出，经组合器作为 `canopy_absorbed_ppfd_umol_m2_s` 输入；候选根据 PPFD、空气 CO₂浓度、当前 biomass 和 LAI 生成毛生长率与维持损失率。CO₂同化/呼吸通量按登记的碳质量分数及 44.01/12.0 分子量换算，和生物量通量配对；`CentralConservationSolver` 同步推进室内 CO₂库存、`crop_biomass_kg_m2` 与 `canopy_lai`。

低阶候选不是 GreenLight 作物方程移植：它是本地既有 `crop/growth_state.py` 的 V2 兼容闭合，保留以便对照。其 V1 参数和碳分数均未被认定为 AGC 校准值；它不表达器官碳库、收获或温度响应。本候选要求初始 biomass/LAI 均已知，LAI 从给定状态连续按净生长增量更新，维持损失按当前 biomass 与子步长封顶。下述 Vanthoor Chapter 9 路径是另一个互斥候选，不得与此低阶闭合同时注册。

### Vanthoor Chapter 9 简化番茄碳库候选

现另增独立 `VanthoorChapter9CropFluxGenerator`，按固定 GreenLight `crop_vanthoor_2011_chapter_9_simplified.json` 逐式重写 Chapter 9 方程：电子传递率与净光合（Eq. 9.10–9.23）、缓冲碳水向叶/茎/果分配（Eq. 9.24–9.28）、生长/维持呼吸（Eq. 9.43–9.45）、叶修剪与果实采收平滑项（Eq. 9.46–9.47），以及温度积算和 24 h 冠层温度记忆。状态以 `mg CH2O m-2 floor` 保存于缓冲、叶、茎、果四库；LAI 由叶碳库与 SLA 派生；净 CO₂通量按 CH2O/CO₂摩尔质量换算并进入同一个 CO₂库存；叶片修剪与果实采收累积至显式 harvest counter。中央求解器验证池总变化、CO₂净摄取与 harvest 输出的碳账本关系，更新上述作物状态，不允许组件直接改写物理状态。

缺失作物初态时，只有显式调用 `initialize_vanthoor_crop_state(..., initialization_policy="pinned_greenlight_reference_initial_state_prior")` 才会应用归档文件记载的初值（buffer 20,000、fruit 312、leaf 4,368、stem 1,560 mg CH2O m-2，温度积算 0、24 h 温度 20.5°C）；初始化证据会写入状态诊断，不解释为 AGC 观测。方程的温度输入要求固定拓扑中实际启用的 canopy 热节点；吸收 PAR 必须来自短波通量组件；干空气/CO₂库存仍以实际状态计算。Greenhouses `Canopy.mo` 的独立热端口/水汽端口及“LAI 来自 crop-yield model”的结构，与此状态/组件分离兼容，但它本身不提供这些 Chapter 9 碳库方程。代码为公式级重写，没有复制上游实现。31 个参数均输出单位、面积基准、固定版本来源、校准状态；原文未给出区间的参数显式记为“无范围、待敏感性扫描”，不伪造上下界。文献参数先验状态下仍为 `experimental / hold`，不表示 AGC 已辨识，也未完成产量或作物生理验证。

长时段集成试验审计发现，固定 GreenLight 平滑叶修剪表达在所选初值下约 1198 s 令叶碳状态越界：叶碳很低时参考平滑速率仍为正。默认 `harvest_boundary_policy="reference_smooth"` 保持原式并继续由中央求解器拒绝负碳库；新增 opt-in `stock_limited_candidate` 在通量生成阶段按当步可用叶/果碳限制实际收获通量，并同时记录参考速率与限幅速率。该限制是本地互补边界候选，不是 GreenLight 方程。虽可避免负状态，1 h 合成试验仍把叶库/LAI 消耗到零，说明数值可行不等于作物生理可信；AGC 矮生番茄的修剪制度和状态数据尚未足以选择该候选。对照与失败时刻见 `docs/reports/agc_v2_b3_integrated_crop_harvest_boundary_20260917.md`。

### 隐藏热节点初始化情景（可选，不作校准）

多节点 AGC 回放默认仍使用首条主空气观测构造隐藏节点温度。新增 `greenlight_reference_state_init_candidate` 仅作为显式 opt-in 对照：按固定 GreenLight Katzin/Vanthoor 状态定义文件的 `init` 字段设置 `top_air=16.5°C`、`glass=16.5°C`、`canopy=20.5°C`、`floor=16.5°C`、`thermal_screen=16.5°C`、`blackout_screen=16.5°C`；土壤温度没有对应的 GreenLight 状态初值，必须继续由本地调用方提供显式情景值。管温在 AGC 回放中仍由其独立测量/输入链处理，不由该 profile 覆盖。

以上数值只证明所固定 GreenLight 模型定义中存在这些状态初值，不证明它们适用于 AGC 温室、当前季节或当前回放起点。将 16.5°C 顶部空气温度与主空气观测的同一湿度比直接配对，曾产生 118.5% RH 并触发状态边界拒绝。该 profile 明确采用本地初始化规则：顶部空气湿度比至多取候选温度下 100% 饱和湿度比，同时保持主空气观测湿度比不变。原单空气适配器的总水库存是“整个体积湿度均等于主空气观测”的推算，并非全温室总水量实测；选择不同顶部先验时，应重建起点总水库存，而不能把差额塞回已观测主空气。对每个候选起点记录原均匀湿度推算库存、新分区推算库存及差额，该差额只属于积分开始前的初始条件假设变更，不进入物理通量或滤波修正账本。干空气仍沿用既有固定总库存分区，其几何、体积和质量本身仍是候选，不宣称已经辨识出两区实际压力/质量。

此规则不是 GreenLight 湿度先验，也不表示隐藏区湿度已被识别；运行记录需列出分区湿度比和总空气水库存。每次运行还需记录 profile、真正的起点逐节点值、来源、是否实际用于本次新状态初始化及证据等级；已有多节点状态/快照不得被该 profile 重置。回放起点状态必须在步进循环前保留，不能将末状态写入 `initial_*` 字段。默认 `observed_main_air` 路径和中央求解器总库存守恒规则不变。历史 `agc_b3_greenlight_state_init_smoke_20261007_r1` 使用旧的总水守恒再分配方案，保留作历史失败设计证据，不能代表修正后的当前候选；新的实验必须绑定代码/原始数据哈希并重新运行。

Greenhouses Modelica 的 `T_start=298 K` 用于 `T(start=T_start)`，且组件默认 `steadystate=false`，属于 Modelica 初始化求解设置，不能解释为测得或推荐的 AGC 物理初态。两个 profile 均保持候选/实验状态，不能据此闭合隐藏状态可辨识性或 B3/B7 验收。
