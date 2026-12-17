# B0/B3 可选候选运行配置闭合审计

本审计策略为 `require_candidate_closure`；只构造配置并读取运行闭合报告，不推进状态，不执行自由运行。显式情景先验可被接受为候选输入，但不能解释为 AGC 校准。

| 配置 | 审计状态 | invalid finding 数 | closure blocker | finding 状态计数 |
|---|---|---:|---|---|
| base_led | rejected | 0 | V2 candidate closure policy rejects unregistered or incomplete run configuration: flux_domain_ownership_not_fully_declared | {} |
| irrigation_scenario | rejected | 0 | V2 candidate closure policy rejects unregistered or incomplete run configuration: flux_domain_ownership_not_fully_declared | {} |
| fogging_scenario | rejected | 0 | V2 candidate closure policy rejects unregistered or incomplete run configuration: flux_domain_ownership_not_fully_declared | {} |
| surface_film_candidate | rejected | 0 | V2 candidate closure policy rejects unregistered or incomplete run configuration: flux_domain_ownership_not_fully_declared | {} |
| pipe_condensation_candidate | rejected | 0 | V2 candidate closure policy rejects unregistered or incomplete run configuration: flux_domain_ownership_not_fully_declared | {} |

审计只关闭配置元数据和状态所有权的可见性；未知几何、隐藏温度、管壁温度、凝结水量和情景参数仍保持其证据等级，不被补成现场测量。

机器结果：[agc_b0_b3_candidate_runtime_closure_gate_20260928_r1.json](../results/agc_b0_b3_candidate_runtime_closure_gate_20260928_r1.json)
