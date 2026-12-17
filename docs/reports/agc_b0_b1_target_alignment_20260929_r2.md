# AGC 玻璃温室 B0 当前基线与 B1 接口决策（r2）

日期：2026-09-29  
用途：刷新 B0/B1 现状、裁定下一步实施边界；详细合同继续以[文件级接口设计 r1](agc_b0_b1_file_level_interface_design_20260929_r1.md)为主体。  
状态：B0 未关闭；B1 接口已定义、配置级验收未关闭；`model_status=experimental`、`promotion_status=hold`。

## 1. 本版结论

用户提出的端到端目标合理，但当前代码状态描述中有两点必须以仓库事实修正：

1. “V2 只是包裹 V1、需要重建通量内核”不成立。V2 已有独立运行时和中央通量积分器；V1 仍是兼容/常规默认轨道，V2 明确 opt-in。现阶段不得平行造 solver 或 FluxBundle。
2. “P1 接口测试通过即可称完整建模”也不成立。配置级实际边、源汇唯一性、跨模块遗漏/重叠、长时数值边界及留出预测尚未整体验收。

本轮因此只刷新事实、证据版本和下一步边界；没有修改物理方程、V1 默认、数据、阈值或模型状态。B1 下一项应是**逐配置闭合和实际模块组合验收**，只有该审计发现接口表达障碍时才做窄合同扩展。

## 2. 当前冻结证据与 B0 状态

当前工作区快照 [r112](../results/agc_b0_current_snapshot_20260929_r112.json)记录 676 个运行/测试源码文件；24/24 发布数据文件与既有数据 manifest 的 SHA-256 匹配，0 项不符。工作树没有可作为该版本基线的 Git commit；采用版本化审计产物和哈希清单，不覆盖历史快照。V1 冻结对照仍按原独立路径保留。

B0 的字段与参数审计不能误读成已经关闭：

- 参数元数据缺口登记 [r12](../results/agc_b0_parameter_metadata_gap_register_20260929_r12.json)仍有 862 个 `not_registered` 字段项，涉及 86 条记录；200 条登记记录目前没有未登记字段。`not_registered` 不等于已确认的 `unknown` 或 `not_applicable`，不得静默补默认值。
- 人工确认登记 [v1](../results/agc_b0_manual_confirmation_register_20260929_v1.json)包含 17 个审查项、91 个团队—字段描述缺口；尚无项目被标为已解决，并保留一项元数据差异及一项单位冲突。它是待确认队列，不是运行时语义授权。
- 字段级时间/权限证据、两版本官方文档差异及未决的计量单位/区间含义仍以各自审计记录为准；缺少逐记录 `available_time` 时，不得当作零延迟。
- GreenLight 和 Greenhouses Library 的来源版本与许可证已固定在 source registry。其状态仍为 `candidate`：分别用于方程/状态来源追踪和组件/端口组织，不提供 AGC 校准参数，也不授权把其完整求解器或 Modelica 组件接入核心。

因此，B0 的“可复跑数据与基线证据”已具备较强覆盖；“全设备/字段/参数假设闭合及人工未决项处置”仍开放。未知项不阻止独立候选模块开发，但会限制声明和配置适用范围。

## 3. 现有代码边界与目标差距

代码入口复核：`V2Runtime.step_interval`（[`core/v2_runtime.py`](../../greenhouse_digital_twin/core/v2_runtime.py)）通过子步上下文生成通量并调用中央状态更新；`CentralConservationSolver`（[`climate/conservation_solver.py`](../../greenhouse_digital_twin/climate/conservation_solver.py)）是 V2 物理状态唯一积分者；组件组合由 [`climate/composite_flux.py`](../../greenhouse_digital_twin/climate/composite_flux.py)执行。V1 façade/模拟器仍单独保留，V2 Unified 通过另一显式运行入口提供。参考知识库固定归档复核为 `VERIFY OK`。

| 目标链路 | 已存在的仓库能力 | 尚未验收的差距 |
|---|---|---|
| 设定/反馈/权限 | `ControlIntent` 将 setpoint 与 VIP/feedback 分开；有约束、命令和运行模式候选 | 缺逐记录发送/送达/控制器读取时间；不能声称重建 Priva 比例带、优先级或联锁 |
| 执行器 | 独立 actuator/effect 候选和实测回放适配器 | 每种 AGC 设备的真实动态、部分命令链和容量仍不齐；合成阶跃不等于现场响应辨识 |
| 设备到物理通量 | 共享通风、多节点热、管路、幕、作物、水/CO₂/辐射等候选组件已存在 | 候选组件的组合边是否覆盖真实 AGC 拓扑、源汇是否唯一以及参数适用性仍需逐配置核对 |
| 中央积分/恢复 | V2 typed bundle、固定拓扑 solver、事件切分、账本、快照/恢复已存在 | 已闭合的账本只证明发出的边与状态增量一致，不证明物理边齐全；存在配置/步长失败边界 |
| 传感器/估计 | observation queue、传感器响应、延迟和 EKF/UKF 研究接口已有 | 逐字段观测方程/位置/时间语义与延迟未全冻结；隐藏状态可观测性有限，滤波不能代替结构正确性 |
| 预测/虚拟控制 | 四类运行模式与虚拟闭环/MPC 候选接口存在 | 六队连续时段、隔间留出、条件天气与运行天气预测尚未整体验收；同化性能须与自由运行预测分报 |

这与附件提出的两条链路一致：运行链由可用设定/事件经候选控制器、约束、执行器和物理通量到中央状态；观测链由真实/模拟状态经传感器和可用时间到估计器。控制器必须通过观测/估计端口消费信息，不得直接读仿真隐藏真值。

## 4. B1 现有接口合同与文件责任

```text
可用输入/事件 + 固定配置 + PhysicalState
  → actuator stepper → RealizedActuatorState
  → FluxContext(start state, dt, disturbances, geometry, parameters, topology/config IDs)
  → FluxGenerator / CompositeFluxGenerator → 一份 typed FluxBundle
  → CentralConservationSolver.advance（唯一状态更新）
  → PhysicalState + FluxLedger + diagnostics
  → sensor sampling / ObservationQueue / checkpoint
```

| 已有文件/接口 | 当前责任 | 当前决策 |
|---|---|---|
| `core/v2_config.py` / `V2RuntimeConfig` | V2 配置、拓扑与运行身份 | 本轮不新造配置层；先从现有配置导出确定性活动组件/参数/拓扑清单 |
| `climate/conservation_solver.py` | `ControlVolumeTopology`、`FluxContext`、typed 流和唯一中央积分 | 保持唯一 solver；若逐配置审计发现表达不了某种库存/边，再提出最小兼容扩展 |
| `climate/composite_flux.py` | 有序组合组件、依赖与声明级域冲突检查 | 域声明不是方程唯一性证明；补的是实际边对账，不是再造组合器 |
| `core/v2_runtime.py` | actuator step、flux 生成、中央更新及事件切分的权威顺序 | 保持当前时序；不允许组件写状态、不自动缩步掩盖失败 |
| `data/physical_state.py`、`data/inventory_state.py` | V2 隐状态/库存所有权 | 只在新控制体无法由当前状态表达且有明确守恒边界时新增状态；未知值不补零 |
| `core/v2_snapshot.py` | V2 状态、事件/观测队列及运行上下文恢复 | 以实际完整活动配置扩展恢复验收；不得与 V1 snapshot 合并 |
| `core/unified.py`、`core/simulator.py` | V1 冻结兼容轨道 | 不改默认、不覆盖基线；任何未来切换另立评审和回退门 |

接口硬约束：同一空气质量流驱动通风显热、水汽和 CO₂；内部边两端等量反号；相变水质量与潜热共享配对 ID；管路能量先进入相应热库存再向环境放热；一次子步只有一份物理 bundle 被 solver 消费一次。固定拓扑不能随幕位瞬时增删空气体积。实测、估计和隐藏真值分开保存；`available_time=None` 不等于零延迟。

## 5. 设备拓扑与外部参考采用边界

本地 2024-06-14_2 比赛资料优先，2024-06-28 作为并列版本审计。建模目标需保留：迎风/背风独立屋顶窗；混水阀后水温测点与管路热状态的区别；独立节能幕/遮光幕及侧幕跨隔间影响；防虫网通风阻力；LED 各能量去向；CO₂剂量/通风损失/作物吸收分账；雾化脉冲和不可观测实际输出；灌溉、根区蓄水与排液；玻璃/地面/栽培台、冠层、必要的幕间空气与传感器响应。园区级锅炉/CHP/储热只在官方拓扑确认且进入模型边界时显式展开，否则是外部源汇。

GreenLight 提供模型状态、方程组织和方程—文献追踪参考；Greenhouses Library 提供 Cover/Canopy/Floor/Pipe/Screen 等组件责任及热质端口概念。可借鉴的是可追溯方程级重写和组件边界，不是外部默认几何/参数，更不是直接导入其求解器或让第三方组件绕过本地 solver。隐藏玻璃/冠层/幕面温度可以使用明确标注的先验候选参与敏感性分析，但不能声称由 AGC 观测辨识。

## 6. B0/B1 下一批实施顺序和验收

### B0：当前可继续推进的关闭队列

1. 逐项处理 17 个人工确认项：能由官方证据解决的补来源链接/版本；无法解决的显式保持 `unknown/unavailable`，附影响模块、替代情景和责任状态。不能为清零统计而臆造。
2. 将仍有 862 个未登记字段项按运行活跃度与风险分批处理；先覆盖将进入 B1 代表配置的活动参数，然后再扩展到非活动候选和全部来源行。把 `scenario bound`、工程边界、统计先验和实测值严格分开。
3. 对每个代表配置输出 B0 子清单：字段语义/权限/时间证据、活动参数来源/单位/面积基准/初始化/fallback、未决项及影响。所有 V1/V2 配置和失败回退都显式标识。
4. 没有外部官方补充证据的冲突保留并列记录；不得更改发布原始数据、V1 冻结结果或验收阈值来“关闭”审计。

### B1：先做配置闭合，不先造新接口

1. 固定一份参考 V2 配置和有限代表矩阵（基础实测回放、单动作激活、代表组合、敏感性边界）；记录 configuration/topology/runtime fingerprint、运行模式、队伍/时间窗。
2. 每个配置机器输出状态清单、节点/容量/初值证据、活动组件、参数绑定、外部边界、declared edges、observed edges、激活条件与 `observed / zero_only / not_activated / missing_under_activated_conditions / unexpected` 对账状态。
3. 先把每个物理域拆开核账：热、干空气、水、CO₂、短波/光子、长波、相变、作物、资源。基础实测回放无激活动作时保持 `not_activated`；候选脉冲通过只记为 hypothetical scenario。
4. 用实际组合 FluxGenerator 做窗位独立性、共享通风同流、加热储能/散热唯一性、两层幕、LED/作物、CO₂/通风、雾化/相变/排液、灌溉/根区/排液的单动作和预注册组合验证。
5. 对连续—分段恢复逐项比较 PhysicalState、FluxLedger、执行器/控制器状态、事件/观测队列、传感器记忆与资源累计；保留已知步长失败，不通过自动缩步或事后放宽阈值改判。
6. 只有上述运行矩阵显示现有类型无法表达必要物理量/权限/时间语义时，才补合同字段，并附迁移/序列化/拒绝条件测试。工程闭合后仍单独进行留出预测，不能自动把 candidate 晋级。

本批门槛：V1 冻结回放可运行且数据 hash 不变；V2 配置及实际边可确定性复现；内部交换闭合、边界只计一次；失败状态明确；报告分别陈述工程测试、物理守恒/数值、参数辨识、预测和 promotion。不是 B0 全关闭或 B1 全通过的声明。

## 7. 当前轮复核记录与未做事项

- 更新 B1 雾化排液边证据对账到[综合对账 r4](agc_b1_activation_evidence_reconciliation_20260929_r4.md)：18/18 个假设 `5 s/min` 雾化运行观察到未蒸发液体排液边，450 个子步非零，多域闭合通过；基础 AGC 执行器回放仍保持 `not_observed_activation_unproven`。因此能修正“候选边未证明”的旧判断，但不能改写成“AGC 实际雾化已验证”。
- 定向测试：`5 passed`（雾化排液证据对账与 activation reconciliation）；参考知识库 `VERIFY OK`；`git diff --check` 无输出。
- 当前 snapshot r112：676 个运行/测试源码记录，24/24 发布数据 SHA-256 匹配；全仓测试本轮未运行。
- 本轮未新增状态/solver/FluxBundle/配置体系；未改变 V1 默认、外部参数先验、预测阈值、历史结果或模型晋级状态。

## 8. 决策

把附件视为项目目标与近期工作方向，不把其中对旧实现的描述当作当前事实。完整温室数字孪生仍是长期 B0–B8 目标；当前最近的可审计里程碑是 B0 活动语义/参数队列收口与 B1 固定配置级边/状态闭合。现有 B1 接口设计足以指导下一步实现；优先补配置级证据，不平行开发新内核。GreenLight 与 Greenhouses Library 继续作为候选方程/组件参考，所有 AGC 隐状态、物性和控制规则保持候选，直到有本地数据与预注册留出验证支持。
