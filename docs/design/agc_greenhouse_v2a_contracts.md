# AGC 温室机理闭环仿真器 V2-A：目标契约

版本：V2-A contract draft 2026-08-28  
状态：`draft_for_compatibility_migration`  
原则：先定义语义和证据等级，再增加类型和适配器；本文件不改变 V1 默认方程、参数或 AGC 字段含义。

## 1. 领域边界

```text
ControlIntent
  → HiddenControllerOutput (optional)
  → PhysicalCommand
  → CommandAfterConstraints
  → RealizedActuatorState
  → Coupled FluxBundle
  → PhysicalState update (once per internal substep)
  → ObservationRecord / ObservationQueue
```

`setpoint` 和 `ViP` 是控制意图或只读约束信息，不是物理状态输入。`ObservedActuatorOutput` 是测量到的设备结果，不自动等价于原始命令。`ResourceLedgerDelta` 只记录资源变化，不反向修改环境状态。

## 2. GeometryAndControlVolume

所有面积、体积和长度必须携带值、单位、来源和证据等级。允许的证据等级为：`measured`、`documented`、`estimated`、`provisional_prior`、`unknown`。

| 几何量 | 当前 V1 | V2-A契约 | 当前证据 |
|---|---|---|---|
| 地面面积 | 部分使用可选面积 | `floor_area_m2` | AGC跨隔间完整面积证据未闭合，当前 `unknown/provisional_prior` |
| 空气体积/平均高度 | `effective_air_volume_m3_m2` | `air_volume_m3` 或 `air_height_m` + 面积 | 当前为每平方米有效体积先验 |
| 覆盖面积 | 未独立建模 | `cover_area_m2` | `unknown` |
| 冠层面积/LAI基准 | LAI和每平方米抽象 | `canopy_area_m2`、`lai_reference_area` | 冠层吸收结构存在，但面积真值不足 |
| 管道换热面积 | 未完整权威化 | `pipe_heat_transfer_area_m2` | `unknown` |
| 幕布有效面积 | 用位置比例影响传输/散热 | `screen_effective_area_m2` | 位置有观测，面积基准未完整证明 |
| 通风有效面积 | 由开度、风和浮力近似 | `vent_effective_area_m2` | 需设备/几何证据 |
| per-m²归一化 | 主要是地面面积抽象 | 每个通量显式声明 basis | 当前只有字段/注释层面声明 |

未知量不得被标为 `measured`。在缺少几何证据时，兼容适配器可以继续使用 V1 每平方米变量，但必须输出 `provisional_prior` 或 `unknown` provenance。

控制体至少区分：室内空气、结构/覆盖、管道、能量幕、遮光幕、冠层和根区。任何跨控制体过程必须声明 source node、target node、符号和 SI 单位。

## 3. ControlIntent 与命令层

### 3.1 ControlIntent

包含：目标时间、团队/隔间、setpoint、ViP、策略意图、来源和可用时间。它不允许直接进入 `update_climate_state`。

### 3.2 PhysicalCommand

包含设备可执行请求及单位，例如加热归一化请求、通风开度百分比、LED激活百分比、CO₂注入请求和灌溉持续时间。它是控制器输出，不是设备实际状态。

### 3.3 CommandAfterConstraints

包含原始命令、裁剪/速率限制/联锁后的命令、裁剪原因、仲裁版本和时间。V1 `ClippedAction` 是该契约的兼容视图。

## 4. RealizedActuatorState

每个执行器的实际状态都必须记录：

- `value`、`unit`、`timestamp`；
- `source` 和 `evidence_level`；
- `measured / estimated / simulated / unobserved`；
- 速率限制、容量、饱和和联锁状态；
- 资源增量；
- 诊断信息。

V1 中的 `pipe_temperature_c`、`opening_pct`、`activation_pct`、`applied_request` 和 `applied_duration_s` 可以通过适配器转换。AGC 实际输出只有在字段定义支持时标为 `measured`；模型内部响应必须标为 `simulated`，不能因为与观测字段同名而升级。

## 5. Typed FluxBundle

V2-A 的最终通量集合为：

| 类型 | 示例单位 | 典型来源 → 目标 |
|---|---|---|
| `AirTransportFlux` | kg dry air m⁻² s⁻¹ | 室外空气 → 室内空气 |
| `SensibleHeatFlux` | W m⁻² | 加热/LED/太阳/结构 → 空气或结构 |
| `LatentHeatFlux` | W m⁻² | 空气/凝结界面 → 空气或结构 |
| `WaterMassFlux` | kg water m⁻² s⁻¹ | 灌溉 → 根区，根区 → 冠层，空气 → 凝结 |
| `CO2MassFlux` | kg CO₂ m⁻² s⁻¹ | CO₂设备/室外 → 空气，空气 → 冠层 |
| `ShortwavePhotonFlux` | μmol m⁻² s⁻¹ | 室外/LED → 冠层/传感器 |
| `LongwaveRadiativeFlux` | W m⁻² | 覆盖/天空/结构 → 结构或空气 |
| `ResourceLedgerDelta` | J、kg、m³、kWh | 设备 → 资源账本 |

每条记录必须携带：`value`、`unit`、`area_basis`、`source_node`、`target_node`、`sign_convention`、`calculation_source` 和 `evidence_level`。

PAR 不得与热通量相加。CO₂资源消耗不能复用为空气 CO₂库存变化。资源账本只能被通量汇总读取，不能反向修改物理状态。

## 6. PhysicalState

V2-A 目标是将守恒库存设为主状态：

| 状态 | V2-A目标 | V1兼容字段 |
|---|---|---|
| 水汽 | kg water m⁻² 或等价含湿量库存 | `humidity_ratio` |
| CO₂ | kg 或 mol CO₂ m⁻² | `co2_ppm`，通过显式适配器转换 |
| 根区水 | kg water m⁻² | `root_zone_water_fraction`，通过有效深度/容积转换 |
| 温度 | °C，必须由拓扑拥有的空气/结构热节点表示 | `air_temperature_c`；`thermal_storage_temperature_c` 仅为 V1 兼容字段，V2 运行前须显式映射到有容量节点并清除该字段 |
| RH/VPD/ppm/体积含水率 | 观测或派生量 | 现有字段和 diagnostics |

`data/physical_state.py` 现已提供该主状态的独立实现；`PhysicalState.from_legacy/to_legacy` 将库存与旧字段明确分开，类型化中央更新通过该对象推进库存。该路径仍不替换 V1 默认方程。旧 `thermal_storage_temperature_c` 不由 V2 中央求解器积分；经 V1 适配器进入有明确拓扑的 V2 运行时，必须由调用者指定目标热节点，适配器记录映射并清除兼容字段。任何转换必须暴露所用空气体积、压力、密度、有效深度和面积基准。

## 7. ObservationRecord 与 ObservationQueue

目标记录字段：

- `physical_time`：被测物理状态时间；
- `sample_time`：传感器采样时间；
- `available_time`：数据可被控制器读取的时间；
- `controller_read_time`：控制器实际读取时间；
- `delay_s`、`bias`、`noise_model`、`missing_reason`；
- `interval_start`、`interval_end`、`interval_boundary_convention`；
- `value`、`unit`、`source_file`、`row_number`、`evidence_level`。

V1 的 `Observation.timestamp` 和 `ObservedActuatorOutput.timestamp` 只作为 `sample_time` 的兼容输入；缺少可用时间时必须标注 `unknown`，不能假定零延迟已经被验证。

## 8. SimulationSnapshot

目标 snapshot 包含：

1. PhysicalState；
2. 全部 RealizedActuatorState 和累计资源账本；
3. 控制器/仲裁器记忆；
4. ObservationQueue；
5. 仿真时钟和事件队列；
6. 随机数状态（如使用）；
7. schema、版本和参数 profile。

V1 `SimulationSnapshot` 保留为低层兼容 snapshot。迁移后的组合 snapshot 必须通过“连续运行”和“保存—恢复—继续运行”逐项比较。

## 9. 当前字段迁移表

| V1字段/对象 | V2-A目标 | 迁移方式 | 风险 |
|---|---|---|---|
| `Action` | `PhysicalCommand` | 包装适配器，先不改 `step` 签名 | 命令单位仍需逐设备声明 |
| `ClippedAction` | `CommandAfterConstraints` | 增加 provenance/联锁字段 | 旧调用方兼容 |
| `GreenhouseState` | `PhysicalState` +派生视图 | 增加 inventory/provenance 字段 | 默认方程不能同步改变 |
| actuator flat dict | `RealizedActuatorState` | 设备输出适配器 | 防止状态与通量混合 |
| climate flat dict | `FluxBundle` | 中央耦合层包装 | 单位、节点和符号必须完整 |
| `co2_ppm` | CO₂ inventory | 可逆 ppm↔kg/m²转换 | 几何和空气容量未知 |
| `root_zone_water_fraction` | 根区水库存 | 可逆体积↔质量转换 | 有效深度为先验 |
| `Observation` | `ObservationRecord` | 增加时间语义字段 | AGC可用时间缺失 |
| `SimulationSnapshot` | `CompositeSnapshot` | 外包 controller/queue/clock | 需要控制器状态接口 |

## 10. 契约采用边界

本契约不改变 AGC 原始字段语义、不改变 V1 验收阈值、不升级任何候选参数。以下信息若要从 `unknown` 改成 `measured`，必须有新的 AGC 官方证据或用户明确批准：隔间面积、空气体积、CO₂质量流量、灌溉流量、管道/覆盖换热面积、观测可用延迟和结构热状态。

## 11. 当前兼容实现状态

已实现但尚未接管 V1 默认状态更新的兼容组件包括：`data/contracts.py`、`data/flux_adapters.py`、`data/inventories.py`、`data/inventory_state.py`、`data/inventory_projection.py` 和 `climate/coupling.py`。`SimulationResult.flux_bundle` 已把每个内部子步的耦合诊断输出挂载到结果对象，但该旁路不回写状态；`InventoryState` 可以按显式质量通量推进并回写 V1 兼容字段，同样保持实验性隔离；按节点方向消费 `FluxBundle` 时不会从空气水汽通量重复推断根区水；`InventoryCoupledSimulator` 提供库存主状态反馈候选，但必须显式 opt-in。空气、CO₂、光子和水等耦合输出已使用类别专用通量类型，同一空气质量通量可同时生成水汽和 CO₂交换。新增 `observed_co2_dosage_to_mass_flux` 仅接受显式的区间剂量、区间时长和保留效率，将计量边界转换为 `co2_supply → indoor_air` 的质量通量；由于保留效率未被 AGC 独立测量，默认证据等级为 `estimated`。新增 `confirmed_irrigation_shot_to_mass_flux` 仅接受调用方已确认的灌溉事件、每盆体积、盆密度和作用时长，将其转换为 `irrigation → root_zone` 的质量通量；二者都不接受模糊控制请求，也不改变默认运行路径。它们通过 `v2a_contract_audit.json`、`v2a_conservation_audit.json`、`v2a_regression_audit.json` 和当前完整测试套件 147 个函数测试验证 JSON 可序列化、单位/节点/符号字段存在、观测可用时间筛选、归一化 CO₂请求不被伪造为质量通量、库存往返转换、中央更新次数和通量输入顺序稳定性；组合快照测试还验证控制器记忆与执行器状态恢复的一致性。当前状态为 `experimental`；物理公式迁移仍需单独的高影响边界确认和 V1 并列回放。




本轮补充：`GreenhouseSimulator.step_typed_flux` 提供逐子步 `FluxBundle` 的实验性中央更新重放，但不改变默认 V1 求解器。当前完整测试数量已更新为 156 个；物理公式迁移仍需单独的高影响边界确认和 V1 并列回放。


