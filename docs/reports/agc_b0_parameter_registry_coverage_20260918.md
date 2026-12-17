# AGC B0 参数与假设注册表覆盖审计

日期：2026-09-18  
状态：`partial_fragmented_registry_indexed`  
模型状态：`experimental`；晋级状态：`hold`

## 结论

仓库已有多份有效注册表，但它们服务于不同版本和用途，不能直接拼接后称为完整的 AGC 参数注册表。本次新增只读来源索引，保留 6 份 JSON 注册表和 1 份代码内活动作物注册表，共 249 条原始记录，得到 161 个不同参数名。重复名称刻意不合并，避免把 V1 运行参数、V2 结构参数、文献参考点和分析者情景混作同一数值。

机器可读索引：[agc_b0_unified_parameter_index_20260918.json](../results/agc_b0_unified_parameter_index_20260918.json)；生成器：[build_b0_unified_parameter_index.py](../../experiments/build_b0_unified_parameter_index.py)。索引是审计入口，不是运行配置、校准参数集或晋级依据。

## 已有注册表覆盖

| 来源表 | 条目 | 已记录内容 | 主要缺口/解释边界 |
|---|---:|---|---|
| `parameter_registry_v1.json` | 78 | 数值、单位、来源说明、描述、上下界、旧版状态/证据 | 无显式面积基准、来源版本、统一校准状态、可辨识性和默认资格字段；上下界是参数约束，不自动等于统计先验 |
| `parameter_scenarios_v1.json` | 78 | low/base/high、理由、证据状态 | 缺逐项单位、面积基准和源版本；标记为 provisional engineering range，不等于文献置信区间 |
| `parameter_registry_v2_thermal_priors.json` | 8 | 参数字段映射、单位/面积基准、参考值、来源、局部敏感性情景、默认禁止状态 | 是隐藏热节点的部分先验补充，无 AGC 运行值；只有 5/8 项有局部敏感性数列，情景不是置信区间 |
| `v2_multinode_parameter_registry_20260917.json` | 34 | 参数/聚合参数名、单位、来源说明和未知校准状态；固定来源版本位于表级 | 无运行值和逐项上下界；若干字段以通配符聚合，面积基准与逐参数来源映射仍需拆细 |
| `v2_shared_airflow_candidate_parameters_20260917.json` | 11 | 参数名/单位、AGC 未知项、部分候选情景和来源；GreenLight/Greenhouses 版本在表级 | 不能把参考 seed 当 AGC 几何；无统一面积基准字段，候选上下界并非每项都有 |
| `agc_v2_thermal_prior_scenario_registry_20260917.json` | 9 | 热节点参数、单位/面积基准、参考锚点、敏感性情景、校准/采用/默认状态 | 是情景层参考表，不提供统一运行值；热节点以外的设备/控制/传感器仍未覆盖 |
| `VanthoorCropParameters.configuration_payload().parameter_registry` | 31 | 活动作物候选参数值、单位、面积基准、来源、GreenLight commit、非 AGC 校准状态 | 范围未由固定文献给出，明确保持空值并待敏感性分析；作物参数默认值仍不是 AGC 标定 |

以上行级覆盖率由生成器对原始键统计；代码内作物注册表直接从当前模型配置载荷读取；表级 source version、reference anchor 等另行保存。不能将“字段存在”当作其来源内容真实、数值适用于 AGC 或已经验证。

## 全模型注册仍缺的统一契约

后续规范化注册项应至少保留：

- 稳定参数 ID、所属模型/组件/方程和本地代码字段；
- 数值、单位、控制体/面积基准；缺值使用明确 `unknown`，不可零填充；
- 来源文档/固定仓库版本、方程或条目位置、证据级别；
- 文献参考点、分析者情景、数值上下界、校准结果分别存放，不互相冒充；
- 校准状态、可辨识性/相关参数组、运行默认资格；
- 初始化与缺参回退/拒绝策略、适用条件、替代情景及本地验证记录。

目前尤其需要逐模块审计通风、防虫网、加热/管道、LED 光热分配、幕布光学/渗透、雾化/灌溉、根区/作物、传感器和控制器记忆参数。某些字段存在于代码 dataclass 或单个实验配置，并不等价于已进入可审计的统一注册表。

## 采用边界与下一步

GreenLight 固定 commit 用于状态/方程和文献来源锚点；Greenhouses Modelica Library 固定 commit 用于组件接口与热质流连接。外部参考默认值不得自动进入运行配置。初步运行配置追溯已实现，见[候选配置追溯审计](agc_b0_candidate_config_traceability_20260918.md)：同名命中不等于闭合绑定，仍需稳定参数 ID 和参数级单位/面积基准。后续应把该检查接入晋级门槛；缺项时拒绝称为“可追溯配置”，必要的合成测试参数仍须明确标为 synthetic scenario。

本次只增加来源索引与候选配置追溯审计，不修改运行模型参数、V1 默认路径、原始数据、历史结果或冻结基线。验证结果：B0 定向测试 7 项通过；全量测试 426 项通过（68.11 s）；参考知识库校验 `VERIFY OK`；24 个发布数据文件 SHA-256 与清单一致；两个机器可读 JSON 均可解析。上述工程与完整性检查不构成模型预测验证或候选晋级证据。
