# 现有数据复杂度停止规则与运行入口核对 r5

日期：2026-10-20（Asia/Shanghai）  
状态：r5 记录一次被拒绝的“V2 全局默认严格闭合”尝试及回退；r1–r4 保留为审计历史。当前候选仍 `experimental / hold`。

## 决策

不把通用 `V2Runtime` / `V2RuntimeConfig` 默认从 `report_only` 改为 `require_candidate_closure`。默认仍为 `report_only`，以兼容合成物理组件/数值测试及显式只读或历史配置路径。这个决定不是认为宽松默认更安全，而是将安全义务放在具体候选状态推进入口：AGC 候选 runner 必须显式指定严格门；合成/只读入口明确说明用途。

## 被拒绝的全局默认改动及证据

短暂把两个通用默认改成严格闭合后运行完整测试集，结果为 `83 failed, 1387 passed, 20 xfailed`（796.67 秒）。失败混合了多个原因：

- 多个 runtime/组件测试本身是单机制或合成夹具，却未登记整套候选物理通量合同；新默认把这些测试误当成完整候选配置而阻断。
- B0 只读配置审计通过私有 `_make_loop` 传入策略参数；移除该内部参数破坏只读审计调用。
- 多个冻结结果/检查点的源码哈希绑定因该试验期间修改被绑定源码而漂移。历史冻结证据不得静默重写或放宽哈希校验。
- 其余失败存在旧捕获/结果元数据与当前工作区状态差异；完整失败集合不支持把全部83项归因于默认策略单一原因。

随后恢复 `V2Runtime` 和 `V2RuntimeConfig` 的默认值，并恢复 `_make_loop` 的内部 `closure_policy` 参数；B7 公共 `run()` 接口本身不暴露策略覆盖，实际 pilot 仍由 `_make_loop` 默认使用 `require_candidate_closure`。完整测试集尚未在这个回退后的工作区状态重跑，因此不报告其当前全量通过状态。

## 当前运行入口防线

- 已审 AGC 共享通风和多节点回放显式启用 `require_candidate_closure`。
- B7 自由运行公共 `run()` 不接收 `closure_policy` 参数；内部构造 helper 默认严格门，同时仍允许只读 B0 审计传入 `report_only`。调用 `_make_loop` 后若自行推进 runtime 属于内部接口使用，不由公共入口合同保证。
- experiments 目录直接 `V2Runtime(...)` 构造由静态测试检查；只对三个明确的合成时间步/数值实验保留窄 allowlist，其他新增入口必须显式声明策略。
- 共享通风实际数据集成入口经 `CompositeFluxGenerator` 登记通量域和类别，首步前严格审计；Reference 一间隔测试已通过。
- 新增配置合同断言固定 `V2Runtime` 与 `V2RuntimeConfig` 的通用默认仍为 `report_only`，防止之后无意将其改成对合成/低阶组件测试不适配的全局严格门；具体 AGC 候选 runner 的严格策略由其入口测试单独约束。

## 当前验证

回退后运行的聚焦测试：

```text
uv run python -m pytest tests/test_v2_experiment_runtime_policy_declarations.py tests/test_v2_agc_shared_airflow_integration_closure.py tests/test_t7_candidate_entrypoint_closure.py tests/test_b0_candidate_closure_gate.py tests/test_v2_b1_timestep_convergence.py tests/test_v2_b1_multinode_timestep.py tests/test_v2_p1_integrated_timestep.py -q --tb=short
```

结果：`12 passed in 26.16s`。另在默认回退后的状态运行 B0 候选闭合、B7 pilot、B7 actuator-fault 与 V2 runtime/snapshot 测试，`48 passed in 63.12s`。两批有部分覆盖差异，不能合并视作全量套件。

本轮补充 API 默认断言后，再运行 `tests/test_v2_config_and_v1_adapter.py`、入口静态检查、共享通风入口、T7 候选闭合及 B0 候选闭合共5个文件，`16 passed in 14.69s`。

严格门测试仍只证明配置合同，不证明预测、参数可辨识、隐藏状态可观测或决策收益。当前 V1 默认、隐藏节点情景化与 `experimental / hold` 决策不变。

## 下一步规则

继续逐个审计 AGC-backed 公共 runner 的状态推进入口；不为通用 API 统一强制闭合策略。每个入口必须落入以下之一：

1. AGC 候选运行：显式 `require_candidate_closure`，声明完整必需通量域并有入口测试；
2. 合成算法测试或只读审计：显式 `report_only` 或加入有理由、窄范围的静态 allowlist；
3. 历史冻结捕获：不覆盖旧哈希/结果；需要更新证据时新增版本化产物并保留历史版本。

