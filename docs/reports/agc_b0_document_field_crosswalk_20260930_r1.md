# AGC B0 官方文档—发布字段证据交叉表

日期：2026-09-30

状态：只读证据审计；不修改字段注册表、原始数据或运行时映射。

## 目的与证据边界

本审计检查两版 AGC 技术文档能否解释当前人工确认登记中的重点通道，并将文档定义与仓库发布数据元信息及测量工作簿列名对照。技术文档用于确认比赛设备与计量规则；`channel_info.json` 是仓库中随数据提供的逐队字段元信息；工作簿用于确认发布列和队伍覆盖。三者证据级别不同，列名相似不构成逐通道官方映射。

本次不把文档中通用设备描述自动映射为每队列定义，也不改写原有人工确认登记。相关人工确认仍应保持打开，直到能够将官方语义可靠映射到具体通道，或由组织方/数据发布方确认。

## 结果摘要

- **CO₂累计阀门开启分钟数：部分语义可确认。** 20240614_2 第13页说明该量是当日阀门开启累计时间、午夜清零，并给出阀门剂量率。数据元信息中的 `compartment/co2_dosage_minutes_cumulative` 标注分钟、描述为“since reset”，与之相符。它不能替代 `energy/co2_dosage`（kg/m²）的来源、聚合区间或转换定义；两者不得混为同一字段。
- **灌溉与排液：版本口径冲突。** 20240614_2 第13页称灌溉按 shots 记录、排液为 L/m²；20240628 第13页称灌溉为午夜清零的累计分钟、排液为 L/(10 pots)。测量元信息分别给出 `water_flow_duration`（分钟）与 `water_volume`（L/m²）。这不足以裁决应采用哪一版计量语义，尤其不能用队伍工作簿的数值范围代替正式版本确认。
- **土壤探头：探头数量和部分测量对象可确认，介电常数单位冲突未解。** 20240614_2 第13页及 20240628 第13页说明有土壤测量/探头；第15/16页室内数据表列出 3 个 Soil temperature 与 3 个 Soil relative permittivity。PDF 将后者单位写为 dS/m，而 `channel_info.json` 将 `relative_permittivity` 三列标为 percent。不得将其直接解释成体积含水率或改成另一单位。
- **植株质量、pot_area、CO₂成本字段：当前文档证据不足以确定逐通道语义。** `mass.plant` 的队伍单位存在 kg/g 差异；`pot_area` 是 m²/plant 的 calculation；CO₂成本字段是 euro 的 calculation。字段名/类别本身不足以决定测量对象、分母或计算区间。
- **时间可用性与控制器实际读取时间仍未知。** PDF 给出部分采样/更新频率和计量重置规则，但没有逐条记录的物理发生时间、发布时间或气候计算机读取时间。

## 逐项交叉表

| 数据通道/主题 | 官方文档证据 | 仓库发布证据 | 判断与安全用法 |
|---|---|---|---|
| CO₂阀门累计开启时间 | 20240614_2 p.13：当日累计阀门开启时间，午夜归零；最大 7.5 g·m⁻²·h⁻¹，即 0.125 g·m⁻²·min⁻¹。20240628 p.13 保留同一描述。 | 六队测量工作簿均有 `compartment/co2_dosage_minutes_cumulative`；元信息为 minute，描述 “Total minutes of CO2 dosed since reset.” | **部分确认**计量含义和日重置规则。只用于累计阀门时间的差分/日累计核查；不能据此推断任意五分钟样本的增量，也不能把未知记录可用延迟设为零。 |
| `energy/co2_dosage` | 技术文档讲 CO₂阀门速率和累计开启分钟数，没有找到与该发布字段一一对应的 kg/m² 字段定义或聚合边界。 | 六队元信息均为 measurement、kg/m²，描述为空；六队工作簿均有该列。 | **未确认**。需查明它是逐间隔质量、日累计/总累计、模型计算量还是其他计量；与 `co2_dosage_minutes_cumulative` 保持为不同变量。 |
| 灌溉供水 | 20240614_2 p.13：按 shots 记录，20 ml/滴头/shot，供水与排液计数午夜清零。20240628 p.13：累计灌溉分钟、每 shot 固定 1 分钟、20 ml/盆，相关计数午夜清零。 | 六队有 `compartment/water_supply/water_flow_duration`；元信息单位 minute、description 为 “The duration of water flow.” | **待确认版本冲突/列映射。** 不能将发布列静默改释为累计分钟或 shots。需要官方确认数据发布字段是否与 20240628 新定义绑定，以及单位/累计边界。 |
| 排液量 | 20240614_2 p.13：cumulated L/m²。20240628 p.13：cumulated L/(10 pots)。 | 六队有 `compartment/water_drain/water_volume`；元信息为 L/m²、description 为 “The volume of water measured.” | **单位与分母冲突未解。** 在确认使用版本、实际计量槽覆盖盆数和重置边界前，不用于盆级或面积级水量守恒。 |
| 土壤温度/相对介电常数 | 20240614_2 p.13：提供 soil probe sensors；p.15 表列 Soil temperature (3x), °C 和 Soil relative permittivity (3x), dS/m。20240628 p.13：WET 多深度传感器测土壤水分、EC、温度，三支探头分别位于不同盆；p.16 表仍将相对介电常数列为 dS/m。 | 有土壤数据的五队工作簿各含 `.`, `.1`, `.2` 三组字段；元信息把基底温度列设为 °C、相对介电常数列设为 percent；多个描述为空。Reference 工作簿不含这些土壤列。 | **测量家族和三通道结构部分确认；具体探头位置、校准曲线和介电常数单位仍未确认。** 不把原始代理量直接作为体积含水率；单位冲突必须保留。 |
| `compartment/mass.plant` | 两版技术文档谈到人工收获的鲜/干重与果实数量，但未将其定义为连续 `mass.plant` 测量列。 | Agrifusion 元信息为 kg 且无描述；Trigger 为 g，描述 “Firefly Standing Scale”。只有两队有此列。 | **未确认**对象、称量范围、零点/去皮、时间语义及单位规范。不可当作冠层/生物量状态直接用于校准。 |
| `dwarf_tomato/pot_area` | 文档描述种植密度/株距和最终评估区域，但当前查验页未建立此字段的算法定义。 | 六队元信息均为 calculation、m²/plant，描述为空；Reference 测量表无该列。 | **未确认**。不能由密度倒数自动认定为 pot_area；需确认面积分子、有效植株数、边缘/通道面积和时间变化规则。 |
| economics 成本字段 | 文档经济章节覆盖成本类别，但本次只核验了默认传感器/数据接口页，未做逐字段公式审计。 | CO₂成本 per_m2/per_pot 等为 calculation，单位 euro；描述为空。 | **本次不裁决**。不属于当前传感器字段语义结论，也不能当作物理边界量。后续须按文档经济章节逐项核验公式和分母。 |

## 数据发布结构核验

只读检查 `all_teams_measurements.xlsx` 得到 6 个工作表：agrifusion、ideas、mugrow、reference、tomatonuts、trigger。各工作表第一行是字段列名，数据区不包含逐字段说明。相对介电常数与 substrate temperature 三列仅见于除 Reference 外的五队工作表。所有六队均有 CO₂累计分钟、灌溉时长、排液量、`energy/co2_dosage` 等列。工作簿中的列存在只能证明数据被发布，不能单独证明累计边界、标定方法或可用时间。

## 版本与下一步

1. 保留 20240614_2 为优先证据、20240628 为并列版本对照；不按“较新版本”自动覆盖旧定义。
2. 在字段语义注册表中可安全记录 CO₂累计阀门分钟的文档语义，但必须将其与 kg/m² 的 `energy/co2_dosage` 分开；逐记录可用时间仍标 unknown。
3. 灌溉 shot/累计分钟、排液分母、介电常数单位、植株称重语义列入组织方/数据发布方确认清单。
4. 不据此更改任何运行时映射、参数、历史分析结果或物理方程。解决元数据问题后再更新注册表，并重跑其下游审计。

## 来源文件与完整性

| 来源 | 用途 | SHA-256 |
|---|---|---|
| `challenge documents/Greenhouse experiment technical document v20240614_2.pdf` | 优先技术文档 | `785423FBE8B1244A00AF56B362461DCDBD621C87567B0C9847B5731E323E1EBF` |
| `challenge documents/Greenhouse experiment technical document v20240628.pdf` | 版本对照 | `D887BC419761579D59F76192C5282DFAD5833AFD01FD8162D929C7D9C93BF9C7` |
| `challenge documents/Answers to FAQ v20240628.pdf` | 针对数据字段术语检索；未发现解决上述口径冲突的直接回答 | `1A9028A4DE4062B369026413CDF91CDD0CCAD7F7089BB1817E8B37D122C89B90` |
| `autonomous_greenhouse_challenge4_timeseries/timeseries/all_teams_measurements.xlsx` | 工作表/列覆盖核验 | `6246EC0A6E46B3EEEBCF8159F616F426C5D1B7FBD679D916656AC7710A15EDAD` |
| `autonomous_greenhouse_challenge4_timeseries/channel_info.json` | 逐队发布字段名、单位和说明核验 | `A0801761154EF82F45EBB82A17810EAC972D15B50FF53BAFD3A0335FCDCA2ED7` |

说明：FAQ 检查限于数据/传感器相关术语；不能据此断言整份 FAQ 对所有议题均无补充。
