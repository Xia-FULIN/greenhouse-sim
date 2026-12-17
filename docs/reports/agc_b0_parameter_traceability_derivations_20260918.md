# AGC B0 参数追溯增量：镜像与推导热容量

日期：2026-09-18  
范围：改进现有候选运行配置追溯审计；不改变物理方程、候选数值、V1 默认路径、冻结基线或模型晋级状态。  
状态：`parameter_traceability_expanded; registry_still_partial`  
模型状态：`experimental`；晋级状态：`hold`

## 本地工程问题与判断

候选配置审计中有 242 个叶字段，其中 220 个为数值。直接参数绑定之外还存在组件参数镜像、拓扑容量镜像、先验区间端点、诊断回显和由状态推导的空气热容量。若将镜像数值当作独立参数重复登记，或把名称相似当作来源闭合，都会夸大参数数量与证据完整度。

本次保留 `explicit_parameter_id_binding_count` 的严格含义，同时新增 `traceability_*` 字段用于记载可追溯的父项，不把继承追溯伪装成该叶字段的独立参数绑定。

## 修改内容

- 对同值组件镜像与热节点容量镜像，解析到父参数 ID、注册来源、单位、面积基准、值来源与证据等级；父值不一致时审计失败。
- 对先验区间端点，保留父参数 ID 与单位/面积基准，端点仍作为范围值，不当作额外运行参数。
- 对 `indoor_air` 与 `top_air` 热容量，记录并复算：

  `dry_air_mass_by_node_kg_m2 × air_heat_capacity_j_kg_k → J m-2 K-1`

  初始干空气质量作为运行初始化证据保存，来源标记为候选初始化情景；空气热容量绑定本地 `docs/parameter_registry_v1.json#air_heat_capacity_j_kg_k` 的 V1 engineering prior（1005 J kg⁻¹ K⁻¹，登记范围 900–1200），不是 GreenLight 参数登记行，也不是 AGC 已校准值。
- 机器审计新增分类型追溯计数。直接绑定数量仍为 135；其余可追溯项依类型引用父参数或导出关系，不计入独立参数 ID 数。

## 当前审计结果

原记录 r10 保留为历史快照。最新机器结果为 [r13 配置追溯审计](../results/agc_b0_candidate_config_traceability_20260918_r13.json)，可由 `experiments/audit_b0_candidate_config_closure.py --output docs/results/agc_b0_candidate_config_traceability_20260918_r13.json` 重建。

- 配置叶 242；数值叶 220。
- 独立参数 ID/来源登记直接绑定 135。
- 带可解析参数 ID、来源登记、单位和面积基准的数值叶 203；包括 135 个直接绑定、47 个组件镜像、6 个拓扑容量镜像、12 个范围端点、1 个参考选择诊断回显、2 个由状态与比热推导的容量。
- 16 个运行情景输入仍作为情景值，不冒称通用校准参数；1 个备用泄漏字段保持 fallback alias 角色。
- 几何字段 8 项中仍有 5 项未知，保持显式未知/候选边界。
- 共享通风组件的空气比热绑定现在明确解析到本地 prior、运行值及 900–1200 J kg⁻¹ K⁻¹ 范围；这修复的是来源描述，不改变运行数值。

这份回放配置的单位与追溯统计不等于全项目所有 V1/V2 模块的注册表完整性。仓库注册表仍然分散；AGC 未观测的几何、材料与隐藏状态也没有因本次登记而变得可辨识。

## 参考与采用边界

- GreenLight 固定版本只用于方程/参数登记结构；本地空气比热数值来自 V1 工程先验注册，而不是 GreenLight 参数值。本次没有复制上游代码或把先验宣称为 AGC 实测值。
- Greenhouses Modelica Library 继续用于组件端口和热质流边界的架构参考；本次没有导入 Modelica 运行组件。
- 新增初始化质量只解释候选拓扑容量如何形成，不增加热容量状态、不引入新的物理过程，也不改变状态推进方程。

## 验证和开放项

- `tests/test_b0_runtime_parameter_traceability.py` 与 `tests/test_v2_shared_ventilation_flux.py` 的本轮定向组合：9 项通过，覆盖运行时绑定、prior 来源/范围、单位和热湿/CO₂共享流；当前 r13 机器审计记录该空气比热的运行值 1005、来源条目、范围及 `not_AGC_calibrated` 状态。
- 完整测试结果应以本轮最终命令记录为准；固定参考归档校验须为 `VERIFY OK`。
- 后续仍需逐类补全场景边界来源、剩余未绑定参数和未知几何，并重新核对冻结数据哈希；本结果不关闭 B0，也不代表 B1 物理守恒或预测验收。
