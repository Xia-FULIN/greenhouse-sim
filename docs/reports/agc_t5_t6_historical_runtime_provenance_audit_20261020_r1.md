# T5/T6 复杂度证据的运行时源码溯源审计 r1

日期：2026-10-20（Asia/Shanghai）  
问题：现有的隐藏热状态/共享通风筛选结果，能否精确对应到产生该结果时的实验脚本与模型源码？  
结论：数据输入身份可部分复核；历史运行时源码身份不完整。当前工作区代码哈希不能反向证明历史运行所用代码。

## 审查范围与发现

| 结果 | 已保存的输入身份 | 历史运行脚本/模型源码哈希 | 解释 |
|---|---|---|---|
| `agc_p1_lumped_structure_profile_t5_20261020_r1.json` | 有六队 CSV 与天气 CSV 的 SHA-256，且结果声明输入与 manifest 匹配 | 无 | 不能仅凭现存脚本声称该 375 组结果由当前脚本字节生成 |
| `agc_shared_airflow_effective_area_profile_t6_20261020_r1.json` | 有输入哈希和 manifest 一致标记 | 无 | 无法历史绑定运行时有效开口倍率 profile 的源码快照 |
| `agc_minimum_model_frozen_windows_t6_20261020_r7.json` | 有输入哈希和 manifest 一致标记 | 无 | 无法由当前源码补证 r7 的历史运行时实现 |
| `agc_t5_lumped_structure_response_equivalence_20261020_r3.json` | 有输入数据及 T5 profile 结果哈希 | 无 | 结果文件没有运行时源码字段；当前脚本现改为生成 r4，不覆盖 r3 |

当前这些结果仍可作为已存档的历史分析证据使用，且各自保留数据和方法信息；但源码字节级可复现性只能标为“未记录”，不能标为“已证实”。各结果现有标签及科学边界不变：条件传播、内部评价、候选/情景，不是外部验证；工作似然不等于正式 Raue profile likelihood。

## 已实施的未来运行留痕

新增 `greenhouse_digital_twin/audit/experiment_provenance.py::capture_experiment_provenance()`，并接入以下构建入口：

- `experiments/profile_p1_lumped_structure_t5.py`
- `experiments/profile_shared_airflow_effective_area_t6.py`
- `experiments/run_minimum_model_frozen_windows_t6.py`
- `experiments/audit_t5_lumped_structure_response_equivalence.py`（新版本号为 r4；历史 r3 保留）

后续这些入口构建结果时会写入：实验入口脚本和当前进程已加载的仓库内 Python 源码文件 SHA-256、`pyproject.toml`/`uv.lock` 哈希、Python/平台信息、配置快照和输入哈希。捕获语义明确是“当前进程中已加载的本地源码”，不是整个工作树快照，也不包括外部依赖实现源码；不能扩大解释。

本次没有运行这些昂贵模型，也没有更新/覆盖既有结果。要取得新的源码绑定结果，需另行选择新版本标识并运行实验；历史结果仍保持不可变。

## 验证

- `uv run pytest -q tests/test_experiment_provenance.py tests/test_t5_working_residual_likelihood_assumptions.py`：**5 passed**。
- V1默认回放审计、V2候选入口闭合、B8运行门一致性及溯源测试：`uv run python -m pytest -q tests/test_b1_v1_default_replay_current_audit.py tests/test_t7_candidate_entrypoint_closure.py tests/test_b0_candidate_closure_gate.py tests/test_b8_runtime_gate_consistency.py tests/test_experiment_provenance.py`：**10 passed**。
- T5近等价响应脚本原先将结果写到已有 r3 且没有覆盖保护；本次加入先检查后运行的拒绝覆盖逻辑，并将下一版本号推进到 r4，避免误覆盖历史结果。
- 新测试覆盖本地已加载源码、入口、配置、输入哈希、依赖锁文件哈希及越界入口拒绝。
- 这只验证留痕工具，不证明模型方程、参数、科学结论或历史运行正确。

## 当前结论和停止规则

由于历史结果缺运行时源码身份，本轮 T5/T6 数值可支持保守的“未证明复杂模型值得晋级”决策，但不应提升为逐字节可复现的历史模拟证据。今后的复杂度筛选须在运行当时捕获来源；如果 profile 或共同窗口结论因源码/参数版本变化而改变，应新增版本结果并完整保留差异，不覆盖旧记录。V1 默认未改；所有候选仍为 `experimental / hold`。

机器可读记录：`docs/results/agc_t5_t6_historical_runtime_provenance_audit_20261020_r1.json`。
