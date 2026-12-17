# ADR-003：V2 空气交换与库存语义

## 状态

**已决：** 采用固定体积控制体下的 gross dry-air exchange 记账，作为 V2 共享通风候选契约。  
**运行状态：** `candidate / experimental`；V1 默认模型及其独立湿交换增益保持冻结。  
**晋级：** `promotion_status=hold`。本 ADR 不确认任何 AGC 通风参数，也不推翻既有候选在留出数据上的失败结果。

## 问题与适用边界

AGC 提供窗位和风速等代理，但没有本项目可用的逐时有效通风质量流，也缺实际窗有效面积、压降/排放系数和有效混合体积。V1 的独立湿度有效增益，与当前工程几何生成的通风流在量级上明显不同；已运行的固定共享通风候选也未通过冻结的气候向量留出门槛。

因此需要分开回答两个问题：

1. **接口记账语义：** 一条换气率如何保持固定体积空气控制体的干空气质量不被错误累加？此项可以依守恒定义。
2. **AGC 换气参数/预测性能：** 真实窗几何、流量系数、防虫网阻力和候选通风率是否适用于 AGC？现有证据不能确认，仍须作为未知参数并验证。

## 决策

V2 共享通风组件只计算一个非负 gross dry-air exchange rate：

```text
m_dot_exchange [kg dry air m-2 s-1]
```

在固定体积、充分混合的一阶控制体近似下，`AirTransportFlux` 记录同一速率的外部入流和出流：

```text
outdoor_air → indoor_air : +m_dot_exchange
indoor_air  → outdoor_air: +m_dot_exchange
```

两条记录表示等量替换/换气周转，不代表模型声称实际窗流场为单向、空间均匀或瞬时平衡。中央求解器逐节点应用完整的 `AirTransportFlux`；对固定体积拓扑，所有空气节点的合计干空气净流率必须为零，否则拒绝该通量包。因而这对边界记录不会造成室内干空气净库存增长；主空气体积和压强在此低阶模式下固定。

同一 `m_dot_exchange` 必须驱动室内外组分差形成的净输运：

```text
Q_sensible = m_dot_exchange · cp_air · (T_out - T_in)
M_water    = m_dot_exchange · (w_out - w_in)
M_CO2      = m_dot_exchange · (x_CO2,out - x_CO2,in) · conversion
```

每种通量根据其梯度独立确定 source/target 方向；因此热、水汽、CO₂通量的方向不必相同，但其交换能力必须来自同一个空气流率。通风模块不能并行叠加 V1 的三个独立热/水汽/CO₂“通风增益”。

本决策仅适用于采用固定体积/恒压近似的共享通风候选。多空气节点间的真实内部质量输运应按源节点和目标节点的配对库存变化守恒；若将来显式模拟压力、体积变化或非平衡进出流，需另行定义可变干空气库存，不得沿用本 gross-turnover 简化而不作说明。

## 证据、参考与适用性

- **AGC 优先证据：** 比赛文档确认迎风/背风屋顶窗及传感器/控制通道边界，但没有足以恢复逐记录实际空气质量流的完整几何和流量数据。它决定本地拓扑，不能据此校准 `m_dot_exchange`。
- **Greenhouses Modelica Library（固定归档版本）：** `docs/flows.rst` 将通风换气率用于对流热交换、室内外水汽交换及 CO₂通风交换，并把自然通风率与泄漏分开。这支持以同一个交换率连接多个守恒量的组件结构；其方程假设和参数不因此成为 AGC 实测值。
- **GreenLight（固定归档版本）：** GreenLight 的温室状态/方程定义包含屋顶通风、泄漏及有效几何参数，可用于核对状态与方程来源；不能证明该参数化适合本比赛隔间，也不能覆盖 AGC 缺失几何。
- 两个上游仓库都不是 AGC 数据，外部实现不复制入本地核心；当前本地方程为接口一致性重写。仓库许可证记录保留在 `docs/knowledge_base/source_registry.yaml` 与源卡中。

## 本地实现与测试

- `greenhouse_digital_twin/climate/shared_ventilation.py` 计算单一候选 `mass_flow`，并由它生成热、水汽、CO₂净交换；几何不全时明确拒绝，不回退到参考项目默认窗面积。
- 同一模块以相等的 outdoor→indoor 和 indoor→outdoor `AirTransportFlux` 记录 gross exchange；通量诊断记录共享流率及其来源。
- `greenhouse_digital_twin/climate/conservation_solver.py` 对固定体积拓扑验证空气节点总干空气流率为零，并将完整 `AirTransportFlux` 应用于各节点库存；未配平的外边界流量显式拒绝。水和 CO₂质量仍由其明确物种通量更新。
- `tests/test_v2_shared_ventilation_flux.py` 检查一个流率同时服务三种交换、梯度反向时各通量正确换向、双屋顶窗的影响、几何缺失失败，以及进入 V2 runtime 后干空气库存不变。
- `tests/test_v2_conservation_kernel.py` 检查开放边界的热、水、CO₂通量更新及内部多节点交换守恒和输入顺序不变。

## 保留的替代解释与晋级门槛

空气流率公式接口选定，不代表空气流率已识别。通风几何、泄漏、网阻、有效空气体积与未观测设备作用仍可能与湿度或 CO₂残差混杂。历史结果中 V1 湿度有效增益与物理候选量级差异以及候选留出失败继续有效；不得通过改 ADR 消去。

共享通风只能在以下证据齐备后重新评估是否替代某一默认通量路径：

1. 形成有来源的 AGC 有效几何/阻力情景，或获得直接换气/流量证据；
2. 固定候选参数和连续时间、跨隔间留出方案；
3. 共同检查温度、湿度/VPD、CO₂、守恒、步长收敛和边界事件；
4. 与冻结 V1 基线及当前候选作同一数据边界下的对照；
5. 预测门槛联合满足后单独审议模型晋级。

在此之前：V1 `legacy` 继续作为默认对照；V2 共享换气记账为 `experimental candidate`；不得称作 AGC 校准或验证通过。
