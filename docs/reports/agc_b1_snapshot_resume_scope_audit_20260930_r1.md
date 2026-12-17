# AGC B1 快照与恢复证据范围审计 r1

日期：2026-09-30  
状态：B1 证据补充；不代表 B1 通过  
模型状态：`experimental`；`promotion_status=hold`

## 结论

仓库已具有可序列化的 V2 完整运行快照，并有一个组合动作、组合通量候选下的字段级分段恢复测试。另一个正在执行的六队整日审计范围较窄：其 resumable checkpoint 明确只保存 `PhysicalState`，不能用来证明控制器状态、执行器状态、观测队列、传感器记忆、事件队列、随机状态或资源累计均完成六队长时恢复验证。

这不是接口缺失的直接证据，而是长时现场回放的恢复覆盖范围与完整 V2 snapshot 合同不相同。两类证据应分别保留，不能相互替代。

## 当前代码与测试证据

### V2 完整快照合同

`V2SimulationSnapshot` 序列化并恢复：

- `PhysicalState`、拓扑/配置身份、内部步长及 runtime fingerprint；
- 实际执行器状态、保持命令和扰动、控制器状态；
- 观测队列、待处理事件、随机状态；
- 资源累计账本、传感器响应记忆。

`tests/test_v2_b1_candidate_composition_checkpoint.py::test_full_candidate_flux_and_actuator_composition_resumes_field_for_field` 使用包含共享通风、多节点热、蒸腾、作物过程、辐射/LED、管路、CO₂、灌溉及分析者雾化情景的组合候选，在 10 分钟合成命令事件场景中比较连续与分段运行。它比较最终状态、执行器、资源累计、观测队列、传感器记忆、待处理事件、保持命令/扰动、逐子步 flux bundle 和 flux ledger，并检查组件组合顺序置换后结果一致。

完整运行状态的非空字段另由 `tests/test_v2_runtime_and_snapshot.py::test_b1_split_and_json_checkpoint_resume_match_all_runtime_carry_state` 明确激活：20 秒合成片段包含速率受限双窗执行器、控制器状态、非空随机状态、待处理未来命令事件、观测采样队列、传感器一阶响应记忆和资源累计账本；连续、JSON 序列化恢复及直接分段三条路径逐项比较。该测试补强了字段序列化/恢复证据，但并未把上述状态扩展到六队整日运行。

本轮复跑：

```text
python -m pytest tests/test_v2_b1_candidate_composition_checkpoint.py tests/test_v2_runtime_and_snapshot.py -q
21 passed in 30.63s
```

证据边界：这是合成短时组合候选与快照 API 的工程恢复证据，不是六队长时运行、控制器自由运行、现场预测准确性或参数校准证据。

### 六队 24 小时检查点审计

正在运行的 `experiments/audit_v2_six_team_full_day_snapshot_resume.py` 覆盖六队、固定 24 小时窗口、5 秒内部步长、实际执行器条件回放，比较直接运行与六小时分段恢复后的最终 `PhysicalState`、若干积分过程量和最大守恒诊断。

但是 `experiments/run_v2_resumable_calendar_replay.py` 的 checkpoint schema 当前保存的是 `physical_state` 和 chunk 索引/身份，不保存 `V2SimulationSnapshot` 的其它运行时字段。因此，即使整日审计最终通过，它也只支持“六队固定候选配置下，从序列化 PhysicalState 继续条件实际执行器回放的一致性”，不支持完整运行时 snapshot/resume 的六队长时一致性。

该六队进程在本报告创建时仍在执行，版本化目标结果文件尚未生成。最终状态和每队结果待进程结束后补核；这里不把运行中当作通过。

## 尚未关闭的 B1 快照验收

1. 把长时恢复路径扩展到真正的 V2 snapshot，或明确将当前长时路径命名为 `PhysicalState-only checkpoint`，避免把两者混称。
2. 在长时直接/恢复对照中逐字段比较快照合同中的全部运行时状态；对不存在/未启用的状态明确标记 `not_applicable`，不能仅因空值相等就当作已测试。
3. 纳入控制器/执行器动态、延迟观测、传感器响应记忆、待处理事件和资源账本的可复现情景；对使用历史实测执行器输出的模式继续标记为条件回放，不冒称自由运行预测。
4. 当前六队审计结束后，先核实其最终产物、团队覆盖和源码指纹，再决定是否复用该运行作为 PhysicalState-only 长时证据。

## 源码指纹

| 文件 | SHA-256 |
|---|---|
| `tests/test_v2_b1_candidate_composition_checkpoint.py` | `57C214C916F7F8DDCCF3E467D53724B0272C93F95C5B4916A15950DCD2BF3B8F` |
| `tests/test_v2_runtime_and_snapshot.py` | `809ABA6BF13658A6239EE82F3558FCA48142E2B1CA3C914108FD3EBAD7F9E410` |
| `greenhouse_digital_twin/core/v2_snapshot.py` | `3879BFC61D80F0791C175C09E5D3D4AE7D084107C34CC45ACFD2D01E161ACB66` |
| `greenhouse_digital_twin/core/v2_runtime.py` | `D95312E0CE588524DE39E161E67D26B4416E0DA944781533211D4490A3D4DD18` |
| `experiments/audit_v2_six_team_full_day_snapshot_resume.py` | `C6AEE6A39C5688A503695570C808613EF3611F482194D5D0157E24092937FF69` |
| `experiments/run_v2_resumable_calendar_replay.py` | `6D6CFFD89DC1216EF5DA420B8F3E98F940838B655404FC3D7FBCD10B9C1183FE` |

本审计没有修改物理方程、V1 默认路径、原始数据、历史结果或模型晋级状态。
