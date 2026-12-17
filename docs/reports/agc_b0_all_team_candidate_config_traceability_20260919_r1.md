# AGC 六团队候选配置参数追溯复核（2026-09-19）

## 结果

- 当前源码下审计 6 个基准候选配置，活动数值追溯全部闭合：`all_base_configs_active_numeric_traceability_closed=true`。
- 六队排除状态派生值后共享同一参数签名；每队有 152 个稳定追溯 ID，其中 136 个为组件参数 ID、16 个为显式情景输入 ID。
- `reference` 的 LED opt-in 配置活动数值未追溯项为 `0`。
- 审计不推进物理状态、不修改参数、不修改 V1 默认路径。

机器结果：[agc_b0_all_team_candidate_config_traceability_20260919_r1.json](../results/agc_b0_all_team_candidate_config_traceability_20260919_r1.json)

## 证据边界

该结果证明的是当前列举的六团队 shared-airflow/multinode 候选配置和 reference LED opt-in 配置具有参数追溯元数据；不证明参数适用于 AGC、不证明方程正确、不证明参数可辨识，也不覆盖所有实验模式。未知几何和缺失设备参数仍保持 unknown 或候选情景，不被补成测量值。

模型状态保持 `experimental`，`promotion_status=hold`。
