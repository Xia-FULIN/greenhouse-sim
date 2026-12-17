# AGC B0 活动候选配置追溯闭合审计

日期：2026-09-18  
状态：`audited_replay_configuration_active_numeric_values_traceable; B0_partial`  
模型状态：`experimental`；晋级状态：`hold`

## 审计问题

六团队 V2 多节点/共享通风候选回放配置中，哪些数值叶是当前运行实际会读取的参数，哪些只是禁用候选、派生/镜像值或兼容字段？不能把全部数值配置叶都当成活动物理参数，也不能因字段名匹配就认定来源闭合。

## 结果

新增机器结果：[r16 LED 候选配置追溯审计](../results/agc_b0_candidate_config_traceability_20260918_r16_led.json)。审计只构造 `reference` 团队的候选运行配置，不推进状态；历史版本 r1–r15 均保留。

| 类别 | 数值叶 | 解释 |
|---|---:|---|
| 全部数值配置叶 | 232 | 含活动组件、重复镜像、派生容量、范围端点和非活动兼容字段 |
| 活动数值配置叶 | 231 | 当前启用 LED 候选配置中的活动参数或有明确父项的派生/镜像值 |
| 活动项具有完整追溯元数据 | 231/231 | 每项均可追至稳定参数 ID、来源条目、单位和面积基准；此项仅是配置追溯闭合 |
| 非活动兼容字段 | 1 | `leakage_coefficient_m_s`；成功的 V2 共享通风步进要求 `leakage_velocity_factor`，缺失时在求通量前拒绝，因此旧字段不参与成功的 V2 计算 |

活动项细分为：141 个组件参数直接绑定、53 个运行时镜像、16 个显式情景输入、12 个先验范围端点、6 个节点热容量镜像、2 个由干空气库存与比热推导的空气容量，以及 1 个参考值诊断回显。它们不是 231 个独立可校准自由参数。

不含 LED 组件的基准配置包含 226 个数值叶：其中 219 个为活动且完整追溯，另 6 个 LED 参数属于已关闭候选配置，1 个为上述兼容字段。审计现在显式区分这两类非活动字段，避免误报为活动参数缺来源。

## 实现与门槛

- `experiments/audit_b0_candidate_config_closure.py` 按本次运行的 LED 开关状态分类候选字段，并输出活动/非活动数值计数及活动项缺少追溯信息计数。
- 禁用 LED 时，其情景参数被标为 `inactive_candidate_parameter`；启用 LED 时，活动组件拥有的参数以组件稳定 ID 为主，运行时重复值归为镜像。若 LED 启用但找不到参数镜像，会报告为未绑定的活动候选参数。
- `leakage_coefficient_m_s` 被标为 `inactive_compatibility_alias`，不根据字段名臆测其单位。V2 共享通风候选要求显式无量纲 `leakage_velocity_factor`；本审计不删除旧字段、不改动 V1 或方程。
- 回归测试要求两种配置下 `active_numeric_values_without_traceability_count == 0`，并核验非活动字段分类。

## 证据边界与未完成项

该结果只覆盖特定 `reference` 团队实际执行器回放候选配置及其 LED opt-in 变体。它不证明数值适用于 AGC、参数可辨识、方程正确或模型具有预测能力；未覆盖的执行模式、其余组件参数版本和全部实验配置仍需独立审计。

B0 仍为部分完成：完整跨模块参数/假设注册表尚未统一；未知几何保持未知；`schema_map.json` 与 2026-09-17 冻结哈希不一致，须保留版本差异记录，不能回写旧 manifest。历史回放、原始数据、V1 默认路径和晋级门槛未修改。

验证：`tests/test_b0_runtime_parameter_traceability.py` 与 `tests/test_v2_shared_ventilation_flux.py` 共 **8 passed**；机器 JSON 可解析。上述是追溯和软件回归证据，不是数据校准或模型验证。
