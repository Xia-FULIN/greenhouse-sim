# B1 守恒内核当前验收证据审计（2026-10-04）

## 结论

B1 的中央通量求解、固定子步事件处理、快照/恢复、通量顺序不变性及 V1 冻结对照已经有直接测试或基线记录支持。**B1 尚未关闭**：六团队 24 小时 `0.25/0.5 s` 数值敏感性运行已经结束，但 Reference 队两个步长都在第 10 个五分钟间隔遇到幕上空气 RH 边界拒绝；其余五队通过登记的步长差与通量账本检查。该失败必须作为模型/边界失败保留，不能删队或放宽阈值。该回顾性实测输入检查也不构成 AGC 参数识别或预测性能验证。

状态边界沿用项目证据策略：`model_status=experimental`、`promotion_status=hold`；本报告不晋级模型。

## 当前直接证据

以下为本轮在当前工作树运行的独立命令。命令覆盖有重叠，**不得相加成一个独立测试总数**。

| 命令/证据 | 结果 | 对 B1 的支持范围 |
|---|---:|---|
| `python -m pytest tests/test_v2_conservation_kernel.py tests/test_v2_runtime_and_snapshot.py -q` | 73 passed | 通量账本、单/多节点库存更新、守恒/重复边界、事件与快照相关软件合同；新增 RH 边界失败诊断和纯冷却越界辨析。 |
| `python -m pytest tests/test_v2_b1_multinode_timestep.py tests/test_v2_b1_candidate_composition_checkpoint.py -q` | 3 passed | 多节点步长用例、组合候选的检查点恢复与场景运行。 |
| `python -m pytest tests/test_v2_runtime_and_snapshot.py -k "splits_at_events_exactly_once or holds_constrained_window_command_until_non_aligned_event_boundary or keeps_end_boundary_event_pending_for_next_interval" -q` | 3 passed，21 deselected | 明确核验内部子步按事件边界切分、非对齐命令保持、区间末端事件延至下一区间。此项与 72 项运行重叠。 |
| `python -m pytest tests/test_b1_v1_default_replay_current_audit.py tests/test_b0_b1_initial_state_manifest.py -q` | 3 passed | 冻结 V1 六队、42 个基线字段无差异；最新 V1 回放审计按当前 124 个源码文件记录并核验哈希。该记录是 V1 兼容证据，不是 V2 等价证明。 |
| `python -m pytest tests/test_b0_b1_initial_state_manifest.py -q` | 1 passed | 初始状态清单构建合同；不能单独代表 B0 全部清单/文档交付完成。 |

测试源码进一步表明，内核用例含两节点手算热/水/CO₂交换与节点/通量次序不变性；组合快照用例含恢复前后字段级结果对照及 flux ledger 对照。上述仍是已覆盖场景，不等价于对所有拓扑、边界和实际 AGC 轨迹的验证。

## 已完成的全日敏感性实验

- 运行入口：`experiments/run_b1_oct15_six_team_fine_step_convergence.py`
- 固定窗口：2024-10-15 00:00 UTC 起连续 288 个五分钟间隔，六个 AGC 团队。
- 对比内部步长：0.25 s 与 0.5 s；输入是回顾性实测天气和实际执行器回读。
- 正确证据类别：预先登记日历窗口上的数值敏感性检查；不是自由运行预测、独立留出或命令响应辨识。
- 最终产物已生成并复核：`docs/results/agc_b1_oct15_six_team_fine_step_convergence_20261004_r1.json` 和 `docs/reports/agc_b1_oct15_six_team_fine_step_convergence_20261004_r1.md`。六队 12 个团队/步长检查点及登记的源码、数据哈希全部匹配；总体结果为 `completed_with_check_failures_six_team_multinode_component_trajectory_convergence_open`，Reference 队失败细节见下文。

## B1 门槛逐项状态

| 门槛 | 当前判断 | 尚缺证据/边界 |
|---|---|---|
| 单节点/多节点手算更新 | 已有直接软件测试 | 只覆盖测试中声明的合成拓扑和参数。 |
| 内部热、干空气、水汽、CO₂交换两端闭合 | 已有直接账本/守恒测试 | 不代表每个候选组件的通量方程均已验证。 |
| 通量仅计一次、不同组件来源可区分 | 已有重复记录/互斥通量域相关测试 | 仍需按目标完整配置审查所有激活通量域。 |
| 通量输入次序不改变更新结果 | 已有中央 solver 和组合 binding 次序测试 | 范围限于这些确定性测试配置。 |
| 固定子步、事件边界及命令/扰动保持 | 已有直接测试 | 尚非完整历史控制链验证。 |
| 快照恢复后确定性续跑 | 已有 runtime 与复合候选恢复测试 | 不能替代所有拓扑、外部队列及长时间段恢复。 |
| V1 基线冻结且当前回放未变 | 六团队/42 字段审计记录为逐位一致，源码与输入哈希测试通过；当前工作区复核详见 [r2 报告](agc_b1_v1_default_replay_current_audit_20261004_r2.md) | 该基线结果不表示 V2 默认输出与 V1 相同。 |
| 固定步长全日收敛/稳定性 | **登记条件未全部通过** | 2024-10-15 六队全日运行已完成；5/6 团队完成两步长并满足本次登记容差。Reference 队在两个步长下均于 00:50 UTC 因 top_air RH=105.0004%/105.0014% 超过 105% 边界而停止；不属于可报告为全六队收敛通过的结果。追加的 0.25 s 失败子步已复现并记录水、干空气及热通量账本。 |
| B1 整批接受 | **开放** | 需要全日结果、当前候选拓扑与活动通量配置闭合审计，以及其余边界/故障/长时稳定性证据。 |

## 2024-10-15 六队全日敏感性结果更新

运行产物：`agc_b1_oct15_six_team_fine_step_convergence_20261004_r1.json` 与同名 Markdown 报告。六队窗口映射和 12 份 team/step 检查点完整；登记容差为热节点最大差 0.05 °C、室内/幕上含湿比差 1e-4、CO₂差 5 ppm、通量残差 1e-6。Tomatonuts、MuGrow、AgriFusion、Ideas、Trigger 的两步长运行均完成并通过这些检查。运行结果记录了 28 个源码/数据哈希；本次新增的求解器**仅限失败诊断**改动发生在该运行之后，因此当前工作树中只有 `conservation_solver.py` 的哈希与该旧运行记录不同，不能再称 28 个当前哈希全部匹配。12 个结果检查点仍全部与运行记录一致；相同 0.25 s 失败段在新增诊断后已单独重放。

Reference 队在 0.25 s 和 0.5 s 下均于 `2024-10-15T00:50:00Z` 被状态边界拒绝。失败状态显示幕上空气温度约 13.533 °C、含湿比约 0.010159 kg/kg、相对湿度约 105.0004%/105.0014%，超过运行上限 105%。已核对失败前轨迹：top-air 温度从隐藏状态初值 17.4 °C 降至约 13.58 °C，而其含湿比从初始化先验 0.010583 降至约 0.010163 kg/kg；同一时点室内测量约 17.4 °C、85.1% RH，模型主空气约 14.98 °C（温度残差 -2.42 °C），两个实测幕位均约 99.8–99.9%。

追加单队重放捕获到越界前的实际 0.25 s 子步账本：top-air 含湿比从 0.0101585513 降到 0.0101585320 kg/kg，净水通量为 `-4.6293e-8 kg m-2 s-1`；分项为室内空气→幕上空气 `+2.0977e-7`、幕上空气→凝结边界 `-2.9051e-8`、幕上空气→室外 `-2.2701e-7 kg m-2 s-1`。干空气净输运为零。同期幕上空气净热通量 `-0.4381 W m-2`，温度再下降 `0.0001825 °C`，导致 RH 到达 105.0004%。因此**这个首个越界子步不是水汽净增造成的**；直接触发是已经接近 RH 上限的空气状态在继续微弱冷却、且水分移除不足以抵消饱和含湿比下降。较早轨迹上模型室内温度比观测低约 2.42 °C、室内 RH 残差约 +10.81 个百分点，说明仍有更大的热/湿联合偏差待查。

这份账本确认当前配置确实有幕间水汽混合、玻璃凝结和对外通风三条水通路，故不能简单归结为“没有凝结模块”。仍需检查其参数/物理范围、初始隐藏节点及上游热量分配，但现有回放不能唯一辨识这些原因。两步长同刻失败说明这不是仅由 0.5 s 步长导致，不等于证明任一具体方程有错。禁止通过 RH 截断、隐藏状态回写或删除 Reference 队来取得全队通过。

详细数值、检查点哈希及证据边界见全日运行报告。全局模型仍为 `experimental`，`promotion_status=hold`；此运行不是留出预测测试。

## 与历史审计的关系

`agc_b1_kernel_route_and_acceptance_audit_20261001_r1.md` 是 10 月 1 日的历史快照，不在此覆盖。该报告记录的绝对零度边界问题在当前树已有对应拒绝/诊断测试（`test_solver_rejects_a_flux_update_that_crosses_absolute_zero_with_edge_diagnostics`），但本报告未把单个测试扩张成全部温度/库存边界验收。历史报告中的运行 PID 和完成比例也不代表本次运行状态。
