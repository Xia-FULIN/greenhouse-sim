# AGC B0 语义注册表补强与 B1 接口合同增量

日期：2026-09-29  
状态：B0 语义证据覆盖补强；官方语义/控制权限仍开放。B1 核心接口已经存在，系统级拓扑闭合与候选物理验收仍开放。模型维持 `experimental / hold`。

## 本轮结论

本轮先对已有的“83 个发布字段”覆盖审计做当前数据、`channel_info.json` 和 `schema_map.json` 的无写入复算。当前 CSV 头和元数据与 2026-09-19 覆盖结果逐字段相同：83 个字段中 20 个已有本地 canonical mapping、63 个仍未映射；此前覆盖审计没有因数据/映射漂移而过期。

随后新增版本化语义注册表 [`agc_b0_published_semantic_registry_20260929_v1.json`](../results/agc_b0_published_semantic_registry_20260929_v1.json)。它从原先只记录路径、类型、单位，扩展为保留官方显示名、原文描述、跨团队逐项元数据、数据文件哈希、候选类别和明确未知的权限/时间/面积语义。该注册表不修改 `schema_map.json`，也不允许自己新增运行时映射。

## 新发现与边界

- 83/83 字段存在官方显示名及单位元数据；只有 66/83 有官方描述，17 个描述缺失。无描述字段主要包括基质测量、盆栽面积、成本、CO₂剂量等；不可用本地推测填充为“官方定义”。
- `compartment/mass.plant` 在 AgriFusion 元数据单位为 `kilogram`，在 Trigger 为 `gram`；Trigger 描述为 `Firefly Standing Scale`，AgriFusion 没有描述。这个冲突字段按 `kind=unknown`、单位 `unknown_conflict_across_team_metadata` 保留，两个原始团队定义分别保存，不取第一条记录当作统一单位。
- `relative_permittivity` 通道虽有 `percent` 单位标签，但该单位与通常对相对介电常数的表达不一致。此处仅记录发布元数据，不擅自“修正”单位或把代理量转换为体积含水率。
- `.1`、`.2` 等重复后缀路径原样保留。后缀本身没有证明探头位置、被测对象或与无后缀字段的映射关系。
- 63 个未映射字段仍保持 `kind=unknown`。候选分类只能用于人工审查；setpoint/VIP/physical-output 的名字线索不能证明写入权限、VIP 官方控制角色或实际执行器因果关系。
- 发布行时间仍不能证明控制器读取时间或数据可用时间。注册表将 `available_time`、`controller_read_time`、累计/区间边界及面积基准保留为未知，不将它们设为零延迟或瞬时量。

原始发布 CSV、`channel_info.json` 及本地 schema 文件均未修改；注册表记录的 8 个源文件哈希均与 `docs/data_manifest.json` 对应项匹配。旧的覆盖结果与候选语义结果仍保留，不覆盖。

### 官方分类工作簿交叉核对

继续将六团队 CSV 表头与官方发布包的 `all_teams_measurements.xlsx`、`all_teams_setpoints.xlsx`、`all_teams_vip.xlsx` 按团队逐字段交叉核对。新增[交叉核对器](../../experiments/audit_b0_official_workbook_field_crosswalk.py)及[机器结果](../results/agc_b0_official_workbook_field_crosswalk_20260929_v1.json)：83 个字段中 52 个只见于 measurements 工作簿，10 个只见于 setpoints，10 个只见于 VIP，另有 11 个天气字段不属于这三个团队工作簿。六团队 CSV 字段与三工作簿并集按团队完全一致，字段级不匹配数为 0。

这是**导出来源类别**证据，不是全部最终语义判定：measurements 工作簿仍可能同时包含环境测量、执行器回读和计量通道；VIP 工作簿名称证明类别归档，不足以解释每个 VIP 的控制逻辑；缺时间可用性及区间边界的证据依旧缺失。交叉核对没有因此把字段并入 `schema_map`。该结果为此前 63 个未知字段中的 10 个 setpoint 与 10 个 VIP 字段提供了直接工作簿类别佐证；其余 43 个未映射字段仍需按字段语义审阅。

据此生成版本化[`候选语义审计 v2`](../results/agc_b0_unmapped_field_candidate_semantics_audit_20260929_v2.json)：63 行仍全部保留，候选计数为 measurement 29、physical output 3、setpoint 10、VIP 10、unknown 11。20 个 setpoint/VIP 行的依据标为 `official_workbook_exclusive_header_membership`，不再只依赖 `_setpoint`/`_vip` 后缀；写入权限仍 unresolved，可用时间仍 unknown，runtime mapping 仍全部关闭。旧 2026-09-20 候选结果保留为历史版本。

## B1 接口合同：已有实现与应保持的边界

本轮检查 [`V2UnifiedGreenhouseModel`](../../greenhouse_digital_twin/core/v2_unified.py)、[`V2Runtime`](../../greenhouse_digital_twin/core/v2_runtime.py)、[`V2RuntimeConfig`](../../greenhouse_digital_twin/core/v2_config.py)，并沿用 [`B0 完整差距矩阵与 B1 下一切片规格`](agc_b0_full_target_gap_and_b1_next_slice_20260919.md) 中的所有权约束。

```text
模式 Runner / Closed-loop Runtime
    → 时间戳事件与约束后命令
    → ActuatorStepper
    → RealizedActuatorState
    → FluxGenerator(s) / CompositeFluxGenerator
    → 唯一 FluxBundle
    → CentralConservationSolver
    → 新 PhysicalState
    → SensorModel / ObservationQueue
    → 可供下一步控制使用的观测/估计
```

| 接口边界 | 当前已具备的合同 | 后续验收仍要求 |
|---|---|---|
| 统一模式门面 | `V2UnifiedGreenhouseModel` 只路由四种显式模式，不另持状态；配置可指纹化；V1 facade 独立 | 每个模式的输入来源、未来数据隔离和报告语义分别做集成验收 |
| 时间/事件 | `V2InputEvent` 要求时区感知时间；命令/事件时间戳匹配；扰动 payload 可哈希 | 事件同刻排序、缺测保持策略、采样/可用/读取时间与区间边界仍需全链验证 |
| 执行器 | `ActuatorStepper` 是 prior→realized 的状态到状态纯接口；命令字段和执行器状态具有显式绑定 | 比赛设备的真实命令链、速率/限位及异常联锁未由发布数据完整确认；保持候选参数/场景身份 |
| 物理过程 | FluxGenerator 生成 typed flux；组件不直接推进 `PhysicalState`；复合 flux 可统一聚合 | 所有真实设备边界和过程只能计入一次；完整玻璃/幕/空气/作物网络的方程、拓扑与来源尚未闭合 |
| 状态更新 | 配置固定 topology/area basis/integrator；CentralConservationSolver 为积分边界 | 库存—通量闭合只证明已登记通量算术一致，不证明漏项不存在、物理方程正确或参数有效 |
| 观测/快照 | SensorModel、ObservationQueue、模式 Runner 和版本化快照/恢复接口存在 | 延迟观测重传播、滤波修正账本、故障恢复和估计状态与真值隔离仍须端到端验收 |

关键判断：不应因为 V2 unified 门面已存在而另建第二套物理内核；也不能把“接口有类型、测试通过”表述为完整数字孪生已完成。当前 B1 工作重点是配置级状态/通量闭合、事件/观测时序、全设备组合故障边界，以及数据驱动的外部验证，不是增加重复中央求解器。

## 验证

- 复算已有覆盖审计：字段清单、分类计数和每行内容与 2026-09-19 产物一致。
- 新注册表生成：83 行；20 个 canonical mapping、63 个 unmapped；无运行时 adoption；源文件与数据 manifest 哈希一致。
- 定向回归：工作簿 crosswalk、semantic registry、既有覆盖审计及候选语义审计测试，共 `6 passed`。
- 未重跑完整 pytest。全仓 `760 passed in 630.86s` 仍只对应快照 r71；本轮没有核心运行时代码或模型方程修改。
- 不形成预测验证、隐藏状态辨识或模型晋级结论。此前 2024-06-14/06-28 文档差异审计及 B0–B8 总体门槛仍开放。

## 下一步

1. 将 17 个缺官方描述字段及 `mass.plant` 跨队单位冲突提交为人工确认项，不自动修元数据。
2. 按字段逐个把官方字段名/描述与 P0 文档证据对照；区分“官方原文”“本地解释”“候选语义”“运行时采用”。
3. 对 63 个未映射字段逐条完成权限、时间、区间/累计、面积基准、fallback 和冲突处理确认；无法确认者继续 unknown。
4. 依据既有 B1 合同，下一实现切片优先闭合统一运行入口的配置级状态/边界审计与 V1 对照，不扩张默认物理模型，不同时调参控制器与物理层。
