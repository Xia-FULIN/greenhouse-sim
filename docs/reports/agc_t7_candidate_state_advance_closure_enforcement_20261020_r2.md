# T7 所有实际推进候选状态的入口：严格闭合门补齐（r2）

日期：2026-10-20  
范围：V2 多节点共享通风回放、闭环 pilot、可选候选剖面、CO₂闭环烟雾测试、FluxBundle/中央求解器烟雾测试。只调整候选运行边界，不改 V1、AGC原始数据、物理方程、旧结果或晋级状态。  
状态：当前被审计的候选入口均启用 `require_candidate_closure`；模型仍 `experimental / hold`。

## 为什么需要扩展 r1

r1 修复了 `run_v2_agc_multinode_airflow_replay._runner` 的入口缺口。继续检索发现同一类不一致也存在于其他实际候选计算：`run_v2_b7_free_run_agc_pilot._make_loop` 默认 `report_only`；可选剖面运行器、CO₂闭环烟雾测试和直接 FluxBundle/中央求解器烟雾测试也显式使用 `report_only`。它们会实际推进内存状态或把候选通量送入中央求解器，因此只生成一份闭合报告并不足以守住候选执行边界。

## 实施

- 将闭环 pilot 的默认策略改为 `require_candidate_closure`。
- 将五类可选候选、CO₂闭环 smoke 及 FluxBundle—求解器 smoke 改为严格候选门。
- FluxBundle smoke 并不通过 `V2Runtime.step_interval` 推进状态，而是直接调用 flux generator 再送中央求解器；因此在直接计算前显式调用 `audit_v2_run_closure`，确保严格门不会因绕开统一 runtime step 而失效。
- 保持纯配置/静态检查工具的 `report_only`，因为它们不推进状态、不计算候选通量。所有运行结果继续记录 `experimental / hold`。

## 当前证据

- 五个可选 profile（base LED、灌溉情景、雾化情景、液膜候选、管道凝结候选）的 Reference 首时刻只读闭合检查全部为 `require_candidate_closure`；每个配置均完整覆盖自身声明的18个 required flux domains，严格阻塞项均为0。闭合报告仍为 `review_required`，不能解释为所有几何/隐藏状态已获数据约束。
- 5项入口回归通过：可选雾化情景短区间状态推进、CO₂短区间闭环 smoke、FluxBundle直接计算前的严格审计，以及闭环 pilot 与多节点回放代表性短区间检查。
- 扩展验证：`tests/test_v2_run_closure_audit.py`、`tests/test_action_effect_models.py`、`tests/test_v2_agc_multinode_airflow_replay.py`、`tests/test_agc_multinode_reference_initialization.py` 共59项通过；包含闭合规则、动作通量、V2短区间及LED候选开关配置。
- 新增 `tests/test_t7_candidate_entrypoint_closure.py` 三项测试，将严格入口规则固定下来。Python 编译与 `git diff --check` 通过。
- 后续扩大回归时发现排水情景的嵌套参数绑定被覆盖率审计器漏读：绑定位于组件 `configuration.parameters.parameter_bindings`，而覆盖核验原先只检查最外层。已将覆盖审计改为递归收集嵌套绑定，未放宽证据门槛。排水候选、严格入口与闭合审计聚焦测试 28 项通过；合并运行 pilot、checkpoint、候选入口、动作模型、多节点回放和参考初始化六组测试共 50 项通过（241.31 秒）。

## 证据版本边界

之前生成的 T6、T7及五类可选剖面 JSON/报告来自旧 `report_only` 入口；这些文件未改写，也不能追溯性地称为通过本次 strict gate。它们仍是对应旧代码下的历史条件传播或 smoke 记录。当前改动只保证后续新执行从状态推进之前执行 strict closure；没有重新积分全天或重算旧结果。递归覆盖审计修复仅改变嵌套绑定发现，不改变模型通量或状态转移方程。

`require_candidate_closure` 通过只说明该配置的组件/通量域声明、绑定和已登记的 scenario/prior 符合候选执行契约。它不证明方程与现场相符、候选参数可辨识、AGC观测约束了隐藏状态、跨天气/动作预测有收益，亦不使 `review_required` 自动变为 `closed`。这些仍须按总计划中的已有数据比较门槛单独判定。
