# AGC B0/B1 续审修订与当前验收证据 r2

日期：2026-10-02  
状态：B0 `partial`；B1 `acceptance_open`；模型 `experimental / hold`。  
本稿是 [续审 r1](agc_b0_b1_continuation_audit_20261002_r1.md) 的补充/修订：保留其官方拓扑与证据边界；纠正工具盘点遗漏，并加入当前源码下重跑的 B0/B1 证据。特别是，r1 第 6 节建议新建的 manifest 与验收矩阵脚本属于重复设计，按本稿改为复用当前已有审计器。

## 1. 修订原因与当前结论

当前工作树已经有初态所有权 manifest、六队多时段 edge graph、expected-edge 分类、配置—拓扑—ledger 联审、运行 closure、通量闭合、步长矩阵和快照恢复审计。B1 不是缺一个新的通用 manifest builder，而是要更新/联结既有产物、修复实际联审指纹错位、并完成仍未过的 profile 级验收。新增同类生成器会造成两套格式和证据路径。

本轮更新后可确认：

- 六队初始状态清单构建成功，明确未推进状态，模型仍 `experimental / hold`；结果见[机器清单 r1](../results/agc_b0_b1_initial_state_manifest_20261002_r1.json)。它的面积/体积、幕上空气和隐藏热/作物状态仍含显式情景/先验，不是 AGC 实测状态。
- 以当前源文件、V2 expected-edge v2、5 s/min 假设雾化情景重建六队×三个时段图，共 18 个五分钟窗口、每窗 300 个一秒子步、90 种结构化 edge；结果见[当前边图 r1](../reports/agc_b1_multidomain_edge_graph_20261002_r1_current_candidate.md)。假设雾化输出不能称为观测。
- expected-edge 分类为 67 类 `observed_nonzero`、1 类 `observed_zero_only`、0 类 `not_observed_activation_unproven`、0 条未登记边；结果见[expected-edge r1](../reports/agc_b1_expected_edge_spec_audit_20261002_r1_current_candidate.md)。这只说明本 profile 的指定清单与本轮实际记录关系，不证明完整温室不存在遗漏机制。
- 当前配置联审已实现 18/18 精确配置指纹、时段、拓扑及状态清单匹配；18/18 topology 为 `structurally_complete`，18/18 state profile complete。结构 closure 仍 18/18 `review_required`；总计 finding 为 `closed=450`、`documented_prior=1206`、`scenario_assumption=3006`、`unknown=288`。结果见[配置联合审计 r1](../reports/agc_b1_integrated_configuration_edge_audit_20261002_r1_current_candidate.md)。每个 profile 中的 unknown 仍是开放证据，不能因数量汇总而视为关闭。
- B1 当前定向运行时组 **76 passed in 40.24s**；配置联审指纹修复测试 **4 passed in 0.55s**；参考知识库核验 `VERIFY OK`。测试只覆盖明确列出的软件合同。
- 旧 B1 kernel-route r1 将 absolute-zero boundary 标成当时的未修复问题；当前 `climate/conservation_solver.py` 已在初态与积分结果两处拒绝低于绝对零度状态，并由中央求解器测试覆盖。旧审计保留为历史事实，不作为当前状态。

## 2. 已有审计器映射（不再另建并行工具）

| 需要的 B0/B1 证据 | 现有入口/结果 | 作用边界 |
|---|---|---|
| 初值 owner、状态字段、数据与源码 hash | `experiments/audit_b0_b1_initial_state_manifest.py`；本轮 r1 JSON | 静态初始化检查，不推进状态；不是状态辨识 |
| 实际 source→target flux graph | `experiments/audit_b1_multidomain_edge_graph.py`；本轮当前 r1 | 从选定回放的 V2 ledger 抽边；看见的边不保证物理全覆盖 |
| 目标 expected edges 与实测发射记录分类 | `experiments/audit_b1_expected_edges.py`；本轮 r1 | 以预定 spec 分开 nonzero、zero-only、activation-unproven、unregistered |
| exact-run closure/topology/edge 联结 | `experiments/audit_b1_integrated_configuration_edges.py`；本轮 r1 | 对相同 configuration fingerprint、团队和区间精确 join；未推进状态 |
| 全子步热/水/CO₂/空气/相变/内部边平衡 | `experiments/audit_b1_multidomain_flux_closure.py`；既有 r13 | 历史 18-window 结果 source manifest 与当前文件 0 项不符；可作为 current-source balance 参考，仍只证明账本对账，不证明物理公式正确 |
| active profile 参数与 closure policy | `experiments/audit_b0_b3_candidate_runtime_closure.py`、`audit_v2_run_closure` | 当前 r1 联审仍显示 `review_required/unknown`; 不把 prior/scenario 提升为测量 |
| 固定步长与快照恢复 | 既有 `run_v2_b1_*`、`audit_v2_six_team_full_day_runtime_snapshot_resume.py`、runtime/checkpoint 测试 | 需按 source manifest 决定产物能否视为 current；具体恢复证据不能泛化到未覆盖模式 |

## 3. 本轮修复：configuration fingerprint 对齐

两次只读联审尝试说明了现有精确联结的价值：

1. 使用 baseline graph 与 hypothetical fogging closure 混接时，fingerprint 不同，程序拒绝生成结果；
2. 使用较新的 LED-energy graph 时，13 个运行源文件 hash 已过期，程序拒绝旧图；
3. 用当前源码重建 edge graph 后，首次精确联审仍因 integrated auditor 漏附两个 replay 初始化 metadata 而拒绝：`pipe_temperature_zero_policy` 与 `pipe_temperature_state_initialization_status`。

已对 `experiments/audit_b1_integrated_configuration_edges.py` 做最小审计器修复：在未推进物理状态的 loop 构造后，把 `run()` 同样写入的两项 pipe 初始化 provenance 补入 configuration payload，再计算 hash。`tests/test_b1_integrated_configuration_edge_audit.py` 新增回归用例。修复后 18/18 fingerprint 精确匹配并生成本稿引用的 r1 联审结果。这个改动只修复审计配置身份，不修改运行内核、公式、参数或 B7 的源码依赖。

## 4. 仍未关闭的 B1 项

| 验收要求 | 当前证据 | 状态与下一步 |
|---|---|---|
| 双窗/共享流、typed 通量节点与内部守恒 | 当前 edge graph 和 expected-edge；既有多域 closure r13 在 18 窗口 5400 子步有最大热残差 `3.55e-10 W m⁻²`，空气/水/CO₂与相变配对 residual 也已在机器结果中逐类登记 | **局部候选 profile 有软件/账本证据，尚非 AGC物理闭合。** 继续按 active profiles 检查同一空气质量流派生关系及边遗漏；r13 当前-source hash 已匹配，但其参数来源状态仍有 unknown。 |
| 初态、拓扑与参数 provenance | 当前 18 个联审配置均 structurally complete，仍 `review_required`，有 288 个 unknown findings | **未关闭。** unknown 包含有效面积、情景状态/参数和传感器/执行器情景边界；只有新证据或明确不可辨识分组可以改变其分类。 |
| 绝对零/负库存/别名 fail-closed | 当前 solver 绝对零两处保护和定向回归存在；上一轮旧审计已指出多个状态域与别名仍需检查 | **部分关闭。** 扩展到所有 thermal aliases、crop pools、根区/表面库存、非有限/未知节点，并确认失败前状态不被部分推进。 |
| checkpoint fork/resume | 六队整日 snapshot-resume r3 曾报告六队相同；对照当前文件 hash 时发现其 `experiments/run_v2_agc_multinode_airflow_replay.py` 一个 source entry 已过期 | **历史证据，不可标 current。** 用当前指纹刷新指定模式快照续跑；在刷新前只将现有单元测试称为当前软件证据。 |
| 多步长/长时稳定 | 已有 6 小时三种合成压力配置的 0.5 s/1 s 探测、若干六队整日步长/节点差异审计 | **不普适。** 报告必须保留失败配置、状态量、区间和 source hash；不得把某一低阶边界的最小步长外推为全系统安全步长。 |
| V1 冻结对照 | V1 六队默认回放审计 r1 在容差内；模型默认仍 V1 | **当前支持。** 只证明冻结字段回放，不证明 V2 与 V1 轨迹等价。 |
| B1 全部门槛/预测 | B1 runtime 当前组 76 项通过；B7 多起点实验单独运行中 | **未通过整体门。** 工程门、参数识别、自由运行预测、状态估计、闭环收益保持分开。 |

## 5. 对上一版执行建议的正式更正

不要新增 `build_b1_configuration_acceptance_manifest.py` 或 `audit_b1_configuration_acceptance_matrix.py`。r1 中这两项仅是初步提议；现有审计器已具有对应输入/输出和 source fingerprint 联结。后续若确需汇总层，应先验证现有 JSON 是否不能表达某个明确状态，再给现有合并工具加字段/测试，而不是平行重做。

建议接下来顺序：

1. 保持 B7 当前运行不受影响；
2. 重跑当前指纹下六队 snapshot fork/resume（或者先覆盖一个固定代表 profile，明确这不是六队完整门槛）；
3. 对当前-source 的初态、edge、closure 与 snapshot 结果建立一个兼容汇总/状态表，仅标 `pass / failed / unknown / scenario inactive / stale-source`；
4. 随源码变更刷新 B0 snapshot 与 B8 capture；B0 本身仍 `partial`，B1 仍 `acceptance_open`；
5. 再按 B2/B3/B4/B5/B6/B7/B8 的原定广度继续，不把 B1 结果当作完整目标完成。

## 6. 当前来源和运行状态

- 基线快照 r70、V1 回放审计 r1、B7 中期摘要 r27、B7 静态源码覆盖 r11、B8 捕获 r91 可从[账本 r6](agc_b0_b8_execution_status_20261002_r6.md)追溯。
- 当前 18-window edge graph 用 GreenLight/Greenhouses 固定版本的 equation/port 结构作来源标签，未复制上游实现或默认参数。
- B7 进程截至本轮最新确认仍活跃；其检查点当前已覆盖 9/24（详情需以继续轮询的 live checkpoint 为准）。中间状态不是预测通过。
- 预测门未通过；B0 语义冲突、字段/时间缺口和 B1 unknown 保持开放。
