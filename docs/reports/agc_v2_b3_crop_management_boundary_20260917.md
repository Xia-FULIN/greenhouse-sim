# AGC B3 作物管理与 harvest 边界证据审计

日期：2026-09-17  
状态：证据审计；模型仍为 `candidate/experimental`，`promotion_status=hold`  
关联审计：[集成作物碳库边界审查](agc_v2_b3_integrated_crop_harvest_boundary_20260917.md)

## 结论

当前证据支持把 AGC 的株距调整和最终采收建模为有时间戳的管理事件；不支持把 GreenLight 的连续叶片平滑 harvest 直接解释成 AGC 实际营养叶修剪。AGC 文档描述叶片相互接触后人工重新排盆，但没有给出摘叶规则、摘叶量或时间序列。故 AGC 候选场景的叶片修剪应默认关闭/为零，作为管理未知保留；GreenLight 连续平滑 harvest 可以保留为方程复现对照，不能作为默认 AGC 管理。

这一判断不是“温室绝对没有摘叶”的证明。它表示在现有官方资料与字段中未发现能支持逐时营养叶修剪的直接证据。

## 核对到的事实

### 官方技术文档

- `Greenhouse experiment technical document v20240614_2.pdf`，印刷页 8（PDF 第 9 页）规定矮生番茄盆栽初始密度为 56 株/m²，允许通过人工重新排盆降至 42、30、20 株/m²；叶片开始相互接触是商业温室重新排盆的背景说明。文档未描述摘除叶片的操作、强度或时点。
- 同一文档印刷页 9（PDF 第 10 页）说收获日由温室工作人员手工采收全部可用果穗，并记录果实鲜/干重及不同成熟颜色的果数。没有给出连续果实采摘计划或营养叶修剪计划。
- 对照版本 `v20240628.pdf` 的印刷页 9–10（PDF 第 10–11 页）补充了裁培模型的 `comp1_Growth_WaterUsePerPot`、最终采收日和 `comp1_Growth_RedFruitsWeight` 等说明。前者是仿真模型输出，不等于 AGC 传感器实测；最终果实重量输出也不是叶片修剪观测。

### 发布数据与字段

- `autonomous_greenhouse_challenge4_timeseries/ReadMe.md` 将数据描述为六个隔间的矮生番茄时序，并明确写明人工采收信息没有提供给比赛团队/算法。当前数据包中另有 `timeseries/Harvest.xlsx`，含若干破坏性取样日期和各队最终采收表；这是稀疏采收/终点结果，不是连续叶片修剪记录，也不能倒灌成比赛时控制器当时可用的信息。
- 六队 CSV 均有 `dwarf_tomato/plant_density` 与 `dwarf_tomato/harvest_date` 字段。当前快照中非缺失株密度事件数为：Agrifusion 4、IDEAS 3、MuGrow 2、Reference 4、Tomatonuts 2、Trigger 3；最终收获日字段每队各有一个值。这些是模型/管理参数通道，不是叶片或植株生物量测量。
- `compartment/mass.plant` 只出现在 Agrifusion 与 Trigger 两队：元数据分别给出 kg 和 g，Trigger 描述为 Firefly standing scale。两队定义不同，且该量不分叶、茎、果或基质/盆的贡献；不得映射为叶片碳库或修剪通量。
- `channel_info.json` 及六队时序 CSV 中没有找到 `comp1_Growth_WaterUsePerPot`、`comp1_Growth_RedFruitsWeight`、leaf-pruning/leaf-harvest 过程通道。因此 2024-06-28 文档中的模型输出不能据此当作此发布时序中的实测通道。

## 对当前作物模型的影响

当前 [vanthoor_crop.py](../../greenhouse_digital_twin/climate/vanthoor_crop.py) 的 `reference_smooth` 保留 GreenLight smooth-harvest 参考表达式；它会在未达到叶库上限时仍给出非零平滑尾部。集成审计表明这会在合成案例中把叶库快速耗尽；`stock_limited_candidate` 虽避免单步库存越界，仍在约 1200 秒将 LAI 降至零。该现象是结构/边界警报，不是 AGC 发生快速修剪的证据。

建议将管理事件和模型内生的 smooth-harvest 分开：

1. **AGC 管理候选：** 株密度按观测到的离散事件更新；叶片修剪事件默认关闭，除非补到管理记录。最终采收日触发一次明确的果实采收/作物终止事件，按可用观测定义移除的状态或记录为终点，不用连续 smooth-harvest 冒充实际操作。
2. **GreenLight 方程复现：** 保留原 smooth-harvest 公式作为独立参考模式，用于复现上游模型和数值对照；不要把它命名为 AGC leaf-pruning policy。
3. **稀疏 harvest.xlsx：** 作为独立观测数据层使用。破坏性取样可能改变后续植株状态，需确认样本是否来自试验区、样本移除范围以及同日时间戳后，再决定是否作为状态跳变；否则只用于终点/抽样产量验证，不参与逐时状态同化。
4. **质量边界：** 叶、茎、果碳库、果实商品鲜重和植株总质量不可互换。任何从 CH₂O 碳库到鲜/干果质量的映射都需要碳含量、含水率/干物率和面积/株数基准，不能只凭现有质量字段换算。

## 建议的验证与补证

- 给六队分别回放株密度阶跃与 harvest-date 事件；记录事件前后状态和库存账本，确认株数/面积换算连续，且不因密度调整凭空增加或删除单位面积生物量。密度变化可以改变每株/每面积表示与遮阴/冠层几何，不应自动等同于剪掉生物量。
- 对营养叶管理运行两个明示情景：`no_leaf_pruning`（AGC 默认候选）与 `literature_or_management_pruning`（仅有来源/事件记录时启用）；GreenLight 原式另外命名为 `greenlight_smooth_harvest_reference`。
- 用 Harvest.xlsx 的破坏性抽样/终点资料做独立、低频检验；不得将同一观测既用于同化又计入留出验证。
- 若要把摘叶加入 AGC 管理链，需取得现场栽培日志、手工操作记录、图像可见叶面积时间序列或按隔间/日期的采摘称重。缺少这些时只能报告情景敏感性。

## 决策记录

| 项目 | 当前决定 | 证据状态 |
|---|---|---|
| 株距/密度变化 | 离散管理事件，保留六队各自时间/密度 | 官方文档 + 发布字段 |
| 最终果实采收 | 显式终点事件；处理方式需遵守状态量单位与观测定义 | 官方文档 + Harvest.xlsx |
| 连续营养叶修剪 | AGC 默认候选关闭；未知，不断言现场绝无修剪 | 没有直接管理/传感器记录 |
| GreenLight smooth harvest | 保留为上游方程参考情景，不作为 AGC 事实 | 方程来源明确，AGC 外部效度未证 |
| `stock_limited_candidate` | 仍为数值边界候选，不晋级；LAI 塌缩说明尚不适用 | 合成测试失败信号 |
| 参数/模型状态 | `experimental`；`promotion_status=hold` | 未做独立预测验证 |

## 后续实现与配对试验（2026-09-17）

依据上述证据，作物生成器现支持独立的 `leaf_harvest_policy="no_leaf_pruning_candidate"`。该选项只将实际叶片 harvest 率设为零，同时保留参考方程请求率诊断；果实 harvest 和 `harvest_boundary_policy` 仍分开控制。既有 `greenlight_smooth_reference` 保持默认，以免静默改写上游方程复现路径。该设置通过 `configuration_payload` 进入运行配置指纹。

可复跑实验：[run_v2_b3_crop_management_scenario_audit.py](../../experiments/run_v2_b3_crop_management_scenario_audit.py)。在同一合成一小时场景中，参考模式于 1198 s 因叶碳库越界失败；无叶修剪候选在 0.5 s 和 1.0 s 内部步长均完成一小时，末端叶碳库约 `4711.70 mg CH2O/m²`、LAI 约 `0.12533`，实际叶片 harvest 积分为零，而参考方程叶片 harvest 请求积分约 `16850.7 mg CH2O/m²`。这说明候选模式消除了该合成案例里的快速叶库清空；它不能证明 AGC 实际采用不修剪管理，且仍保留 GreenLight 平滑果实 harvest，因此最终采收事件尚未建模。

机器结果：[v2_b3_crop_management_scenario_audit_20260917.json](../results/v2_b3_crop_management_scenario_audit_20260917.json)。状态仍为 `experimental` / `hold`。
