# B0/B3 可选候选运行配置闭合审计

本审计策略为 `require_candidate_closure`；只构造配置并读取运行闭合报告，不推进状态，不执行自由运行。显式情景先验可被接受为候选输入，但不能解释为 AGC 校准。

| 配置 | 审计状态 | invalid finding 数 | closure blocker | finding 状态计数 |
|---|---|---:|---|---|
| base_led | review_required | 0 | — | {'unknown': 16, 'scenario_assumption': 167, 'closed': 25, 'documented_prior': 68} |
| irrigation_scenario | review_required | 0 | — | {'unknown': 16, 'scenario_assumption': 167, 'closed': 25, 'documented_prior': 68} |
| fogging_scenario | review_required | 0 | — | {'unknown': 16, 'scenario_assumption': 167, 'closed': 25, 'documented_prior': 68} |
| surface_film_candidate | review_required | 0 | — | {'unknown': 16, 'scenario_assumption': 172, 'closed': 25, 'documented_prior': 68} |
| pipe_condensation_candidate | review_required | 0 | — | {'unknown': 14, 'scenario_assumption': 169, 'closed': 25, 'documented_prior': 68} |

审计只关闭配置元数据和状态所有权的可见性；未知几何、隐藏温度、管壁温度、凝结水量和情景参数仍保持其证据等级，不被补成现场测量。

机器结果：[agc_b0_b3_optional_candidate_runtime_closure_20261005_r1.json](../results/agc_b0_b3_optional_candidate_runtime_closure_20261005_r1.json)
