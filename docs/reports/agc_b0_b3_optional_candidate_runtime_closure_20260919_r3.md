# B0/B3 可选候选运行配置闭合审计（2026-09-19）

本审计只构造配置并读取运行闭合报告，不推进状态，不执行自由运行。所有选项仍是 candidate/experimental，不能解释为 AGC 校准。

| 配置 | 审计状态 | invalid finding 数 | review/unknown 等状态 |
|---|---|---:|---|
| base_led | review_required | 0 | {'unknown': 19, 'scenario_assumption': 163, 'closed': 23, 'documented_prior': 64} |
| irrigation_scenario | review_required | 0 | {'unknown': 19, 'scenario_assumption': 163, 'closed': 23, 'documented_prior': 64} |
| fogging_scenario | review_required | 0 | {'unknown': 19, 'scenario_assumption': 163, 'closed': 23, 'documented_prior': 64} |
| surface_film_candidate | review_required | 0 | {'unknown': 19, 'scenario_assumption': 168, 'closed': 23, 'documented_prior': 64} |
| pipe_condensation_candidate | review_required | 0 | {'unknown': 17, 'scenario_assumption': 165, 'closed': 23, 'documented_prior': 64} |

审计只关闭配置元数据和状态所有权的可见性；未知几何、隐藏温度、管壁温度、凝结水量和情景参数仍保持其证据等级，不被补成现场测量。

机器结果：[agc_b0_b3_optional_candidate_runtime_closure_20260919.json](../results/agc_b0_b3_optional_candidate_runtime_closure_20260919.json)
