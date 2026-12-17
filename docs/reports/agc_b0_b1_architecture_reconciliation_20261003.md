# AGC 玻璃温室 B0/B1 架构与边界续审

日期：2026-10-03  
状态：B0 `partial`；B1 `acceptance_open`；模型 `experimental` / `promotion_status=hold`。

## 1. 本轮结论

当前工作不应从零重建 V2 内核。仓库已有独立 V2 运行链：

```text
V2Runtime.step_interval
  → ActuatorStepper
  → FluxGenerator.compute(FluxContext)
  → FluxBundle
  → CentralConservationSolver.advance
  → PhysicalState + FluxLedger
```

V1 `GreenhouseSimulator` 仍是独立兼容路径。下一阶段应补足目标配置的拓扑/参数证据、覆盖缺口和验收，而不是增加第二个通用 `V2Kernel`、manifest builder 或状态求解器。已有接口和对应证据分别见 `docs/design/agc_b1_interface_design_20261001_r1.md`、`docs/design/agc_b1_kernel_status_and_interface_freeze_20261001.md` 及本报告的代码定位。

这不等于完整数字孪生已经实现或验证：模块存在、特定候选配置实际调用、默认启用、参数可辨识、独立预测通过，是不同门槛。

## 2. AGC 官方拓扑：文档事实与模型边界

优先文档为 20240614_2，20240628 作为对照；两份 PDF 的哈希和视觉核查记录见 `docs/results/agc_b0_current_snapshot_20261003_r147.json` 及 `docs/reports/agc_b0_document_field_crosswalk_20260930_r1.md`。本轮对优先文档的舱室图、设备说明和通道表做了页面视觉检查。

| 官方文档事实 | 当前接口/候选模块 | 尚未闭合的模型边界 |
|---|---|---|
| 每个隔间有迎风、背风两组屋顶通风窗；不是“屋顶窗+侧窗”。（20240614_2，印刷页 5） | `actuators/v2_roof_windows.py` 保留分路执行器；`climate/shared_ventilation.py` 接统一候选流量。 | 各窗有效面积、窗高/开度映射、流量系数、风压系数及网阻未由 AGC 数据独立确定。不得把外部温室几何当实测值。 |
| 加热管位于栽培台下；可用气候计算机按供热设定调管温，也可显式控制；实测水温传感器位于混水阀后。（印刷页 5、13） | `actuators/v2_hydronic_heating.py`、`climate/hydronic_pipe.py` 分别表达命令/实现状态和管路换热候选。 | 混水阀后测温不等同阀门命令、流量、回水温度或全管路温度；供回水和管几何仍缺。实测管温回放与自由运行水路状态不可重复注入同一热量。 |
| 顶部有透明节能幕和遮光幕；夜间灯具开启时遮光幕须部署。侧幕不可由队伍显式控制，由气候计算机联动顶部遮光幕及相邻隔间照明策略。（印刷页 5–6） | `actuators/v2_screens.py`、`climate/multinode_thermal.py` 支持独立顶幕候选与幕间交换。 | 侧幕应作为自动联动边界/情景，而非可写执行器；联动的逐记录实现位置、邻隔间策略、各幕光学/长波/渗透参数未全部观测。 |
| 通风口有 0.40 mm × 0.45 mm 防虫网。（印刷页 6） | 通风候选可表示网阻/压降参数。 | 网孔尺寸不是压降系数；压降仍是先验或情景。 |
| 雾化额定能力为 660 g·m⁻²·h⁻¹；为避免滴水使用每分钟最多 20 秒的脉冲—暂停，实际最大能力 220 g·m⁻²·h⁻¹，队伍只能通过湿度亏缺设定间接影响，不能直接操纵脉冲。（印刷页 5） | `actuators/v2_fogging.py`、`climate/fogging_effect.py` 有候选接口。 | 未发布的实际雾化输出不可由湿度残差逐时反推；候选水量/蒸发份额必须按场景报告。 |
| CO₂由开阀供给，额定 7.5 g·m⁻²·h⁻¹；文档描述以温室 CO₂实测与设定比较，由气候计算机开关阀门，团队不能直接访问阀门。（印刷页 5、13） | CO₂ setpoint、VIP、回读和通量接口分离；`actuators/v2_co2.py` 表达候选实现量。 | 累计开阀分钟不能直接当作瞬时质量流；阀门实际动作/剂量率和逐条命令链不完整。 |
| LED 为顶部调光灯；优先版记载 8 盏、每盏 791.4 W，光子输出随设定调节。（印刷页 6） | `actuators/v2_led.py`、`climate/led_effect.py`、短波候选将灯状态与热/光通量分开。 | 灯电功率、PAR、非 PAR、对流/辐射分配及灯体储能须分别登记来源；不能用 HPS 默认热分配代替 AGC LED。 |

以上设备拓扑可以作为目标结构；数值/构件参数不足之处继续标记为候选，不阻止模块接口设计，但阻止“AGC 已校准”结论。

## 3. 控制、观测和计量语义

### 已由文档支持

- 唯一可写通道类型是团队提交的 setpoint；测量值只读；VIP 是气候计算机读回的变量。文档说设定每 5 分钟复制到气候计算机，因此 setpoint 与 VIP 在实践中可能相等，但必须逐通道核对，不能普遍当成同一信号。（20240614_2，印刷页 16）
- 控制器测量存储延迟通常 5–10 分钟，偶尔可达 20–30 分钟；新设定按工作日 07:00 检查/执行，旧设定在收到新指令前维持，周末指令延后处理。（印刷页 16–17）
- 发布数据不含逐记录 `available_time`、`controller_read_time` 或完整原始命令发送/应用链。因此 PDF 中的延迟描述只支持情景边界，不支持把任何观测行设为零延迟或从 setpoint→VIP/实际输出相关时差辨识因果延迟。
- 温室主空气温湿度/CO₂测点在作物高度；幕上没有测量箱。混水阀后管温是可观测设备边界，不是整段管路状态。（印刷页 13）

### B0 当前量化状态

截至 `agc_b0_published_semantic_registry_20261002_r2.json`：83 个发布字段中，20 个进入现有规范映射，63 个仍未映射；全部 83 个有发布单位元数据，66 个有描述，17 个描述缺失；有 1 项跨团队元数据冲突，运行时 adoption 数为 0。另有一个候选语义审计把未映射字段分成：29 项候选 measurement、10 项候选 setpoint、10 项候选 VIP、3 项候选 physical output、11 项 unknown；另有 2 项角色待判。这些是审计分类，不是 63 个字段已获得官方语义确认。

仍需保留的主要人工/外部确认项：

1. 20240614_2 与 20240628 对灌溉计量（shots vs. 累计分钟）和排液分母（L/m² vs. L/(10 pots)）存在冲突；不按“较新版本”自动裁决。
2. `Table 4` 的控制字段对照与具体发布列映射仍有差异；VIP 逐通道含义和回读时序没有完整确认。
3. 63 个未映射字段的权限、面积基准、区间/累计语义与可用时间仍按字段保留未知项；candidate-kind 不自动允许进入运行时。
4. 窗有效几何/压降、幕/玻璃/冠层温度、雾化实际输出等 AGC 观测仍缺。

## 4. B1 接口：现有代码责任边界

| 责任 | 当前主接口/代码 | 复核边界 |
|---|---|---|
| V1 冻结对照 | `core/simulator.py`、`core/unified.py` | V1 继续独立可运行；不能写回 V2 权威状态。 |
| 控制事件、子步调度 | `core/v2_runtime.py::V2Runtime.step_interval` | 将事件、采样时刻和内部步长切成子步；过程模块不得自行推进时间。 |
| 权威状态 | `data/physical_state.py::PhysicalState` | V2 热节点和空气/水/CO₂/根区库存；节点必须有固定控制体和初始化来源。 |
| 通量上下文与组件 | `climate/conservation_solver.py::FluxContext/FluxGenerator`、`climate/composite_flux.py::CompositeFluxGenerator` | 只读状态、几何、天气、参数、实际执行器状态；组件返回类型化通量，不修改状态。重复机理检查依赖显式声明，不能自动发现未声明的等价公式。 |
| 唯一积分与通量账本 | `climate/conservation_solver.py::CentralConservationSolver.advance` | 一次消费一个子步 `FluxBundle`，基于 source/target 在内部节点两端记账；守恒残差通过只证明账本一致，不证明机理方程真实。 |
| 闭环控制与估计 | `core/v2_closed_loop.py`、`core/v2_modes.py`、`sensors/`、`observation/` | 控制器只可读当时可用的 observation/estimate；未知 available time 需延迟情景或拒绝，不读隐藏真值。 |
| 完整运行快照 | `core/v2_snapshot.py`、`V2Runtime.checkpoint/restore` | 覆盖恢复下一步所需的物理状态、执行器、保持命令/扰动、控制器、观测/事件队列、随机状态、资源累计和传感器记忆；每种运行模式应分别证明激活字段恢复。 |

固定拓扑节点在一次 episode 内保持不变；幕位改变交换系数与辐射/光学关系，不得因增删空气体积引入质量跳变。GreenLight 用于方程/状态语义与文献溯源，Greenhouses Modelica Library 用于组件/端口及流连接设计；不复制外部实现，不使用外部默认值覆盖 AGC 未知量。

## 5. 当前证据及含义

- B0 V1/V2 差距矩阵与 B1 接口设计已存在；首要问题不是缺少接口草图，而是配置级验证/来源闭合和未决字段确认。
- 2026-10-03 六队第三日 0.25/0.5 s 多节点实测天气/执行器回放数值比较通过注册阈值：热节点最大差约 0.0172–0.0260 °C，RH 比和 CO₂差也在所登记范围内。原先同日 0.5/1.0 s 的多队失败仍保留。该结果只支持这一个回顾性工况下的步长敏感性，不支持预测性能、参数辨识或模型晋级。
- 上次六队整日快照恢复结果 r4 为旧审计记录；本轮核对发现其 4 个外层源码哈希中，`experiments/run_v2_agc_multinode_airflow_replay.py` 与当前不符。故使用独立产物 `docs/results/agc_b1_six_team_full_day_runtime_snapshot_resume_20261003_r1.json`，在 2024-10-21 至 2024-10-22 的固定 24 小时窗口、5 s 子步和六队上重跑连续运行/完整运行快照分段恢复。
- 新审计现已完成：六队均通过，每队 288 个五分钟区间、4 个 6 小时分块；每队直接与恢复后的最终 `PhysicalState` 和完整 `V2SimulationSnapshot` 精确相等；积分过程总量和最大诊断在 `1e-12` 容差内一致；每队均经历首块 checkpoint 后恢复。六个全局检查均为 true。
- 审计记录中的 4 个外层源码哈希与当前计算完全匹配；分段恢复 checkpoint 的运行指纹另覆盖整个 `greenhouse_digital_twin/**/*.py` 代码树及回放入口。旧 r4 不被覆盖。
- 该结果只支持固定 retrospective 条件实测执行器回放配置下的 24 小时重启确定性；场景未启用控制器与传感器模型，相关快照字段的相等不证明其动力学激活；结果不验证物理方程、AGC 参数校准、自由运行预测、独立留出或模型晋级。

## 6. 执行顺序与门槛

1. 已完成当前源指纹下的六队整日完整快照恢复核验；保留它的条件回放证据边界。
2. 继续 B1 所有状态域 fail-closed、全模式“字段激活 + 恢复”覆盖、当前 V1 冻结对照与更广配置/边界步长覆盖；每项失败和 stale-source 结果保留。
3. B1 工程门与数值门分别闭合后，再按真实 AGC 设备边界集成 B2/B3；缺几何或隐藏状态以来源明确的先验范围/替代情景实现，不把它们登记成测量或校准参数。
4. 延迟、命令/观测语义等 B0 阻塞项只有在本地官方证据或数据发布方确认后才能转为 resolved；不以内部推断消解。

工程测试、数值收敛、守恒检查、数据回放、独立预测验证和模型晋级是独立门槛。全局保持 `model_status=experimental`、`promotion_status=hold`。

## 7. 证据定位

- 官方字段/版本交叉表：`docs/reports/agc_b0_document_field_crosswalk_20260930_r1.md`
- 规范映射与候选字段分类：`docs/results/agc_b0_published_semantic_registry_20261002_r2.json`、`docs/results/agc_b0_unmapped_field_candidate_semantics_audit_20260929_v2.json`
- 目标差距和接口冻结：`docs/reports/agc_b0_v1_v2_target_gap_matrix_20260930_r1.md`、`docs/design/agc_b1_interface_design_20261001_r1.md`
- 数值比较：`docs/reports/agc_b1_third_day_six_team_fine_step_convergence_20261003_r1.md`
- 六队快照恢复审计入口：`experiments/audit_v2_six_team_full_day_snapshot_resume.py`
- 固定参考版本：GreenLight `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f`；Greenhouses Library `89ae0e8097eb0751abce2013d304fa5f9c09b885`。
