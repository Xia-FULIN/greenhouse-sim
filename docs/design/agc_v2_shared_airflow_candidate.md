# AGC V2 共享通风通量候选模型

状态：`candidate / experimental`；全局晋级：`hold`。  
用途：给 V2 `FluxGenerator` 一个明确的通风候选，不更改 V1 默认通风增益。

## 数据流与控制边界

```text
RealizedActuatorState(roof_leeward, roof_windward)
       + indoor PhysicalState + outdoor disturbances + explicit geometry/prior
       → shared_airflow_output
       → one dry-air mass flow
       ├─ sensible heat
       ├─ water vapor
       └─ CO2
       → FluxBundle → CentralConservationSolver
```

生成器只接受迎风、背风两个实际屋顶窗输出，不读取设定值或 VIP，不更改 `PhysicalState`。执行器约束和动态仍由运行器上游负责。未配置完整几何时抛出含 `fallback_missing_geometry` 的契约错误，由调用配置选择其他路径；不在 V2 中暗中切换到 V1。

## 方程和单位

候选体积流量按地面积归一：

```text
q = Cd * f_net / 2
    * (A_lee,roof / A_floor * u_lee + A_wind,roof / A_floor * u_wind)
    * sqrt(Cw * v_wind² + g * h * |Tin - Tout| / (2 * Tmean))
    + cleak * max(v_wind, 0.25)
```

`q` 单位为 `m³ m⁻² s⁻¹`（等价 m/s）；`Cd`、`f_net`、`Cw`、`cleak`、`u` 为无量纲候选系数/比例，`A` 为 m²，`g` 为 m s⁻²，`h` 为 m，温度差和 `Tmean` 必须以 K 计算，风速为 m s⁻¹。`cleak` 必须使用新字段 `leakage_velocity_factor` 明确提供；旧字段 `leakage_coefficient_m_s` 的名字带有误导性，不能进入 AGC V2 候选。

风压—热压主式对应 GreenLight Vanthoor (2011) Eq. 8.65 及 Greenhouses Library 的 `NaturalVentilationRate_2.mo`。这两个实现以一个 roof opening fraction/area 表达屋顶开口。本地对 AGC 两组屋顶窗采用 `Σ(A_i u_i)` 代替单一 `A_roof u_roof`，属于保持两路实际窗位独立的线性开口面积推广，不是上游逐字给出的双窗相互作用方程；窗间压差耦合仍未建模。泄漏项 `max(v_w,0.25) c_leakage` 可在 Greenhouses Library 源码中核实，`c_leakage` 在该乘法和流量单位下为无量纲。

```text
m_dot = rho_dry_air * q                         [kg dry air m⁻² s⁻¹]
Q_sens = m_dot * cp_air * (Tout - Tin)          [W m⁻²]
M_water = m_dot * (wout - win)                  [kg water m⁻² s⁻¹]
M_CO2 = m_dot * (CO2out - CO2in) * k_inventory  [kg CO2 m⁻² s⁻¹]
k_inventory = CO2 capacity / dry-air inventory  [kg CO2 kg⁻¹ dry air ppm⁻¹]
```

`rho_dry_air` 由当前主空气干空气库存除以显式有效空气体积得到。`k_inventory` 使用现有 `PhysicalState` 的 CO2 库存—ppm 映射，因此是为兼容当前状态转换保留的有效映射，不是分子量推导结果，也未由该通风模块重新辨识。诊断字段会明确披露这个映射。根据 ADR-003 已选定的固定体积 gross-turnover 契约，室内外 `AirTransportFlux` 等量记录进、出周转，不能被解释为净干空气库存变化；真实几何与流率仍是未校准候选。

在固定温室控制体体积的候选语义下，`AirTransportFlux` 以等量 `outdoor_air → indoor_air` 与 `indoor_air → outdoor_air` 两条 gross-exchange 记录成对输出；求解器的净干空气输运因此为零，且不改变干空气库存。显热、水汽和 CO₂仍分别以同一 gross `mass_flow` 乘以对应状态差生成有向净通量。该记账与 V2 幕间空气交换的成对节点流一致；不表示现场压力/质量边界已由 AGC 数据辨识。

共享干空气流量为非负交换量。显热、水汽、CO2 的每条类型化记录也保持非负，并按各自梯度将 `source_node` / `target_node` 定向到真实供体和受体；等价的“指向室内”有符号净通量另存于诊断字段。这避免出现数值为负、但端点仍写成“室外→室内”的审计歧义。

## AGC 几何映射与缺参策略

AGC 官方设备描述确认有迎风和背风屋顶窗，但当前可用证据没有给出逐窗有效开口面积或经纱网修正的流量系数。因此 V2 使用独立字段：

- `leeward_roof_vent_area_m2`
- `windward_roof_vent_area_m2`
- `vent_height_m`
- `effective_air_volume_m3_m2`
- `leakage_velocity_factor`
- `discharge_coefficient`
- `wind_pressure_coefficient`
- `insect_screen_factor`

迎风/背风窗面积必须分别提供；通用候选中“lee → side vent”映射不能用于 AGC 两组屋顶窗。`insect_screen_factor` 指乘在通风量上的有效减弱比例，不是 AGC 网孔尺寸或未经测量的网布孔隙率；GreenLight Eq. 8.70 对其网布孔隙率 `zeta` 使用 `zeta*(2-zeta)` 转换。数值缺失必须保留 unknown；开关窗、网布和流量参数没有 AGC 校准结论。源码中的 `Cd=0.75`、`Cw=0.09`、`c_leakage=1.5e-4` 是上游模型种子先验，不自动等于已采用的 AGC 参数。上游库对 Boulard–Baille 年份分别出现 1993/1995 的文档不一致，本地将具体方程定位到 Vanthoor 2011 Eq. 8.65，而不替上游年份冲突作裁定。

## 溯源和许可边界

- GreenLight 固定提交 `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f`：`greenhouse_vanthoor_2011_chapter_8.json` 中 `fVentRoof2`（Vanthoor 2011 Eq. 8.65）、`fLeakage`（Eq. 8.71）、`etaInsScr`（Eq. 8.70）。
- Greenhouses Modelica Library 固定提交 `89ae0e8097eb0751abce2013d304fa5f9c09b885`：`NaturalVentilationRate_2.mo` 的风压/浮力、泄漏项和 Venlo 参考默认值；`docs/flows.rst` 的通风空气流连接形式。
- 本实现为本地 Python 方程重写，不复制这两个仓库的代码、完整默认几何或参数文件；上游来源不构成 AGC 参数校准或预测验证证据。
- 每条输出通量记录保存候选模型 ID、上游提交和来源说明；`FluxBundle.diagnostics` 记录共享质量流及其自然通风分量。

## 本地验收和剩余工作

已测试：同一质量流进入三种通量；热量方向随温差变化；水汽、CO2随边界浓度差改变；两个屋顶窗独立影响流量；几何冲突/缺失时拒绝静默启用；经 V2 子步运行器更新状态。

尚未完成：AGC 六隔间逐条数据回放、窗面积/流量系数敏感性范围、不同风向与压差的专门验证、实测流量校准、长时段步长收敛和跨隔间留出。当前公式是候选，不能据此将温度、RH、CO2残差共同解释为真实通风因果效应。
