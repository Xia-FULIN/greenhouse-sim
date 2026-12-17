# AGC 温室机理闭环仿真器 V2-A：第一性原理架构审查

审查日期：2026-08-28  
审查范围：V1 当前工作区与 V2-A 目标架构  
审查方式：先读取 AGC 本地证据、schema、审计结果和本地参考知识库，再检查实现；本阶段不修改物理公式。

## 审查结论

V1 已经形成“执行器更新—中央气候更新—诊断输出”的基本边界，且设定值不会直接写入气候状态。核心短板不是没有模块，而是模块之间的物理语义还主要依赖命名、注释和扁平字典约定，尚未由类型化契约强制表达。

最重要的差距有三项：

1. `SimulationSnapshot` 不是完整闭环快照：缺少控制器记忆、观测延迟队列、仿真时钟/事件队列和随机状态。
2. `update_climate_state` 和 simulator 的 actuator payload 是扁平字典，热、空气、水汽、CO₂、光子、长波和资源账本没有统一的带节点/单位/面积基准的 `FluxBundle`。
3. CO₂中心状态仍以 ppm、根区状态仍以体积含水率/比例为主，几何控制体和 per-m² 面积基准尚未完整权威化。

这些问题首先是架构和可审计性问题，不应通过增加自由参数解决。当前正式预测验收失败仍然成立，V2-A 重构不能改变既有阈值，也不能把观测强迫结果当作自由运行验证。

## 控制对象和信息流

| 类别 | 当前实现 | V2-A审查判断 |
|---|---|---|
| 受控对象 | 温室空气温度、湿度状态、CO₂、PAR，以及作物/根区状态 | 已有，但物理库存表示需加强 |
| 控制动作 | `Action` 中的加热、通风、幕、LED、CO₂、灌溉请求 | 已有；缺少意图/仲裁后命令的类型边界 |
| 执行器状态 | 各 actuator 对象内部的实际请求/位置/累计量 | 已有并可部分快照化 |
| 扰动 | 室外温度、RH、辐射、风、室外 CO₂、长波通量 | 已有；时间可用语义需扩展 |
| 反馈 | 观测回放、状态校正、规则控制器输入 | 已有；缺少延迟队列和可用时间模型 |
| 中央更新 | `update_climate_state` 每个内部子步调用一次 | 当前基本满足 |

## 状态所有权和快照

`GreenhouseState` 是不可变领域状态，包含温度、含湿量、CO₂ ppm、PAR、管温、幕位、作物/根区字段和部分实际执行器字段。`GreenhouseSimulator` 仍拥有执行器对象内部状态，`SimulationSnapshot` 额外保存数值型执行器状态。

这足以支持已存在的低层“保存—恢复—继续”测试，但不满足完整闭环恢复：`RuleBasedController._last_irrigation_timestamp` 不在快照中；观察器的内部记忆、观测延迟、事件队列和控制器状态也没有统一快照协议。该差距将在不改变 V1 方程的情况下优先修复。

## 执行器和中央耦合

当前顺序是：裁剪动作 → 逐执行器更新 → 汇总 actuator 字典 → 一次中央气候更新 → 重建带实际执行器状态的 `GreenhouseState`。因此 V1 已经具备中央守恒边界的雏形。

但是，设备输出同时包含设备状态、环境效果和资源增量，例如 `heat_flux_w_m2`、`ppfd_umol_m2_s`、`ventilation_fraction_per_s` 和 `irrigation_water_kg_m2` 都进入同一个字典。下一步必须把这些值拆到具有单位、节点、面积基准、符号和来源的类型化通量中，并保留旧字典作为兼容视图。

## 物理库存和几何

当前模型采用每平方米抽象，温度能量、空气水汽、CO₂ ppm、根区水分比例和资源累计量通过参数转换相连。这种抽象可以继续用于 V1 兼容，但 V2-A 的内部目标应是：水汽为质量/含湿量库存，CO₂为 kg 或 mol 库存，根区水为 `kg water/m²`；RH、VPD、ppm 和体积含水率作为观测或派生量。

目前 `effective_air_volume_m3_m2`、`root_zone_effective_depth_m` 和可选 `observed_compartment_area_m2` 等几何量包含工程先验或可选值。AGC 缺少部分面积、流量、管道换热面积、冠层面积和有效通风面积，因此 GeometryAndControlVolume 必须显式允许 `unknown` 或 `provisional_prior`，不得把这些值标成 measured。

## 观测时序

当前 `Observation` 和 `ObservedActuatorOutput` 有采样时间、来源和行号，但 observed-output replay 是边界强迫，绕过命令到执行器的动态。该边界是正确的，但仍缺少物理状态时间、数据可用时间、控制器读取时间和区间量左右边界的独立字段。

这项差距与 CO₂残差的时间记忆直接相关。V2-A 应先添加 ObservationRecord/ObservationQueue 适配器，再决定哪些延迟可以由 AGC 证据辨识；不能通过把观测值直接塞回状态来消除自由运行误差。

## 外部参考和许可证边界

GreenLight-Gym2 当前保持 `restricted_reference`，只用于动作/观测组织和评估接口参考；其 AGPL 代码不进入本地核心。GreenLight、Greenhouses-Library、Buildings、IBPSA、BOPTEST 和 FMI 仍是隔离参考，不能替代 AGC 字段语义或本地验证。

本审查遵循本地 AGC 数据、schema、审计结果优先原则。外部参考可支持接口和方程结构候选，但不能证明本地参数、设备权限或预测精度。

## 阶段结论与下一步

阶段 1 已完成，证据见 [v2a_gap_matrix.json](../results/v2a_gap_matrix.json)。本阶段没有修改公式、默认参数或 V1 历史结果。

阶段 2/3 已完成第一批兼容层：`data/contracts.py` 提供命令、执行器、通量、资源、观测和几何契约；`data/flux_adapters.py` 将语义明确的 V1 payload 包装为类型化通量；`data/inventories.py` 提供带控制体因子的 CO₂、空气水汽和根区水库存可逆转换；`SimulationSnapshot` 和 `RuleBasedController` 支持保存闭环记忆的扩展入口。随后，`SimulationResult.flux_bundle` 已接入每个内部子步的诊断通量聚合，包括通风空气输运、热通量、PAR、水通量和资源增量；它仍不参与状态更新。新增组合快照测试还验证了控制器记忆与执行器状态恢复后，下一步命令和状态一致；`InventoryState.advance/to_legacy` 则提供了不接管 V1 的显式库存推进和兼容回写；空气、CO₂、光子等通量已在耦合层使用类别专用类型；库存还可按带节点方向的 `FluxBundle` 推进，而不会从空气水汽通量重复推断根区水；同一空气质量通量现在可以在实验耦合层同时生成水汽和 CO₂交换，作物光合吸收作为独立 CO₂汇；逐子步库存重建审计显示 CO₂、空气水和根区水库存差分别约为 `1.1e-19`、`3.5e-18` 和 `7.1e-15 kg/m²`；新增 `InventoryCoupledSimulator` 提供库存主状态反馈候选，但保持显式 opt-in。契约审计和兼容回归当前分别通过，回归数量为 147 个函数测试。上述改动只改善软件结构和可审计性，没有替换 V1 物理方程或默认参数。

随后增加了隔离的 `climate/inventory_balances.py`。它使用同一个空气质量输运通量计算 CO₂和水汽库存变化，并通过零净交换、源减汇和符号测试；对应结果见 [v2a_conservation_audit.json](../results/v2a_conservation_audit.json)。这是物理契约的实验性影子实现，不是 V1 默认求解器的替换，当前仍未完成 AGC 参数辨识和连续轨迹验证。

新增的 `climate/coupling.py` 进一步将通风空气质量输运、通风焓交换、加热/LED/太阳热、蒸腾/冷凝水汽和资源增量包装到同一 `FluxBundle`。契约审计确认空气输运只有一个共享来源，热通量与光子通量不混合；蒸腾潜热已按“空气→冠层”的正向离开通量表达，围护结构损失进入长波通量。新增 `climate/typed_update.py` 提供只接受 `FluxBundle` 的实验性中央更新入口，但 `simulator.py` 默认路径仍保留 V1 flat payload 和状态方程。

根区新增 `crop/root_zone_balance.py` 作为独立库存账本，明确表示“初始库存 + 灌溉 − 实际蒸腾 − 排水 − 末状态 = 0”，并显式报告缺水需求。该模块尚未接管 V1 的体积含水率状态；当前通过溢流和缺水极限测试，属于物理契约实验实现。

本轮补充：`GreenhouseSimulator.step_typed_flux` 提供逐子步 `FluxBundle` 的实验性中央更新重放，避免把累计速率误当作单一区间速率；它不替换 V1 默认方程或参数。`PhysicalState` 现已作为库存主状态契约使用。当前完整测试数量已更新为 156 个。

新增 `data/observation_adapters.py` 将 V1 观测拆分为带单位和 provenance 的 `ObservationRecord`。适配器要求调用方提供单位映射，并把缺少的数据可用时间保留为 `None`，不隐含零延迟；`ObservationQueue` 对未知可用时间的记录不向控制器开放；源文件、行号、团队和空值原因均保留。`RuleBasedClosedLoopRuntime` 现在拥有观测队列和控制器记忆，并通过组合快照测试保存—恢复—继续运行一致；该层尚未改变 V1 回放的时间语义。

阶段 5 的第一批独立审计已加入：`v2a_regression_audit.json` 验证中央气候更新次数与内部子步一致、耦合输入顺序不影响输出；`v2a_timestep_sensitivity.json` 比较 10、15、30 和 60 秒内部子步。参考工况下 30 秒基准与 10/15/60 秒的温度差均小于 `1.5e-4°C`，CO₂差约 `1.22–2.39 ppm`，但该结果只是数值敏感性诊断，不是 AGC 经验验收。

下一阶段应先冻结 `GeometryAndControlVolume`、`ControlIntent/CommandAfterConstraints`、`RealizedActuatorState`、`TypedFluxBundle`、`PhysicalState`、`ObservationQueue` 和完整 `SimulationSnapshot` 契约。若几何面积或 CO₂命令质量语义需要改变 AGC 控制边界，应在实施前向用户提出单一高影响决策问题。





