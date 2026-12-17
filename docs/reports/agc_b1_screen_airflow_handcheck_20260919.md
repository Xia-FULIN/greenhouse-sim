# B1 双幕串联换气公式手算核对

日期：2026-09-19  
状态：候选方程单元核对通过；B1 总体验收仍开放。  
模型状态：`experimental / hold`。

## 核对问题与实现边界

核对 `MultiNodeThermalFluxGenerator` 中双幕串联换气候选，确认给定温度、含湿比、密度、幕位和系数后，流量是否符合代码声明的方程；并确认同一干空气质量流率被用于干空气、显热、水汽和 CO₂的节点间交换。本核对不改变方程、参数或默认运行路径。

## 方程及单位

对第 `j` 层幕，闭合度 `s_j∈[0,1]`，材料系数 `C_j` 的单位为 `m s⁻¹ K⁻⁰·⁶⁶`：

```text
q_j = s_j C_j |T_in - T_top|^0.66
    + (1 - s_j) sqrt(0.5 rho_mean W (1 - s_j) g |rho_in - rho_top|) / rho_mean

rho_i = p / [R_d T_i,K (1 + w_i / epsilon)]
q_serial = min(q_energy, q_blackout)
m_dot = rho_mean q_serial
```

`q_j`/`q_serial` 为 `m³ m⁻² s⁻¹`，`m_dot` 为 `kg dry air m⁻² s⁻¹`。当前实现按 Greenhouses-Library `AirThroughScreen` 形式逐式改写；双幕取较小流量是 GreenLight/Katzin 扩展被本地采用的串联假设。参考来源版本由 `docs/knowledge_base/source_registry.yaml` 固定。该结构参考不证明 AGC 两层幕在所有幕位下可等效为串联最小值。

同一 `m_dot` 生成：

```text
Q_sensible = m_dot cp (T_top - T_indoor)
M_water    = m_dot (w_top - w_indoor)
M_CO2      = m_dot (x_top - x_indoor) * CO2_mass_per_dry_air_per_ppm
```

每种标量通量按其梯度独立决定方向；干空气以等量反向记录表达节点间交换，故两空气控制体的干空气净变化为零。

## 可复现核对案例

测试使用显式合成夹具：`T_indoor=20°C`、`T_top=22°C`、`w_indoor=0.010`、`w_top=0.012`、压力 `101325 Pa`、幕宽 `4 m`；两幕均 50% 闭合，热幕系数 `0.010`、遮光幕系数 `0.005 m s⁻¹ K⁻⁰·⁶⁶`。这些是测试输入，不是 AGC 实测或校准参数。

独立按公式计算并与生成器输出比较：

| 量 | 手算/模型值 | 单位 |
|---|---:|---|
| 热幕层流量上限 | 0.1689181131 | m³ m⁻² s⁻¹ |
| 遮光幕层流量上限 | 0.1649679065 | m³ m⁻² s⁻¹ |
| 串联体积流量 | 0.1649679065 | m³ m⁻² s⁻¹ |
| 共享干空气质量流率 | 0.1945893452 | kg dry air m⁻² s⁻¹ |

`tests/test_v2_multinode_thermal_flux.py::test_serial_screen_airflow_matches_independent_hand_calculation` 逐项核验两层方程、最小值、密度换算与成对空气输运记录，并断言固定数值基准。既有 `test_same_screen_air_mass_flow_drives_heat_water_and_co2_exchange` 进一步验证该质量流率派生显热、水汽和 CO₂通量。边界测试区分了两种情况：温度和含湿比均相等时流量为零；温差为零但含湿比不同、因而湿空气密度不同，候选仍产生浮力交换。限制层幕位也有独立测试。

复跑：

```text
py -3.1 -m pytest tests/test_v2_multinode_thermal_flux.py tests/test_v2_shared_ventilation_flux.py tests/test_v2_conservation_kernel.py -q
```

另外，参数化测试覆盖四个不对称配置：25/75与75/25%幕位、0/100与100/0%端点幕位；交叉使用低/高幕材系数，并包含冷湿、暖干和相同温度但含湿比不同的状态。每个组合独立计算两层流量，再验证实现按当前串联候选选择最小值；同一质量流率在各组合中分别复核显热、水汽和 CO₂通量的绝对值与方向，随后进入中央求解器完成 0.1 s 子步并检查干空气、水、CO₂余额残差。测试不预设体积流量随幕位单调变化，因为幕材项与开口缝隙项方向相反，单调性取决于系数和状态。

结果：`89 passed`。这是方程实现与守恒接口的工程证据，不是该参数对 AGC 适用性的验证、参数辨识或自由运行预测验证。

## 证据分级与后续门槛

- **参考项目事实：** Greenhouses-Library 的屏幕空气交换组件提供组件/方程结构参考；GreenLight提供状态与方程溯源。没有复制其运行时代码或把示例参数登记为 AGC 参数。
- **本地实现事实：** 两层方程计算流量上限后取最小值；随后同一干空气质量流率进入热、水汽和 CO₂交换公式。
- **本地测试结论：** 合成夹具上的解析/手算值与本地生成器一致，且相关中央守恒测试通过。
- **尚未证明：** 实际 AGC 有效幕宽、缝隙、各层独立流量系数、压差/浮力场、上下空气状态以及“两幕串联取最小值”的现实适用性。

晋级前仍需本地 AGC 几何/幕材证据、可观测的幕间状态或其他独立流量约束，以及多条件留出验证。当前模型仍为 `experimental`，`promotion_status=hold`。
