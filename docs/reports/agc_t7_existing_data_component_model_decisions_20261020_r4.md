# T7 现有数据约束下的子系统建模与复杂度停止决策（r4）

本版在 r3 基础上纳入 Mugrow 固定配置的实测执行器回放兼容性检查，修订供热模型的用途边界。r1–r3 均保留；不改原始值、V1 数值路径或晋级状态。

## 供热：测得的管温不等于测得的阀位

六队发布的供热能耗列与同刻管温/室温公式相符，但这证明的是派生代理，不是独立量热器、泵状态或阀位。B7 Mugrow 2024-09-11 三间隔配对预检中，自由运行臂完成；实测输出回放臂在第一个间隔因候选 hydronic pipe 要求 `heating_valve_position_pct` 而失败，0/3 回放区间完成。发布通道没有实测阀位。

因此推荐表达修订为：For historical climate replay, use the published heating-energy series only as one explicitly derived pipe/main-air-temperature heat-input proxy, never alongside pipe-temperature UA. A measured-pipe-temperature UA flux may be tested as a separate geometry-prior scenario. A valve-driven hydronic storage chain is a closed-loop scenario only: the published dataset has no realized valve position with which to replay or validate it.

停止条件：Do not claim delivered-heat or UA validation from the derived proxy. Do not infer heating-valve position from setpoint, VIP, pipe temperature, or the derived energy proxy; do not replace the missing value with zero. Keep pipe thermal storage/valve dynamics out of measured-output replay unless the local evidence boundary changes. Add no extra pipe or radiative states without stable held-window multi-output gain and an independently observed input boundary.

该失败不证明阀门/水力管路机制不存在；它证明当前发布数据不能把该 valve-driven candidate 当成 measured-actuator replay 路径，也不能据此计算控制链配对误差。不得用 VIP/设定值映射、把阀位设零或由派生热量反推来补齐回放。

## 保留的跨组件边界

- 供热派生代理与管温 UA 通量互斥，不能重复计热。
- CO₂候选请求与发布剂量不是可互换字段；剂量作为历史供给需明确区间端点及保留率情景。
- 雾化实际输出未发布；关闭只是一个场景，不能标记为历史零动作。
- 单一回顾性窗口的运行失败不产生 RMSE 排名，也不构成外部验证。

机器可读矩阵：`docs/results/agc_t7_existing_data_component_model_decisions_20261020_r4.json`。B7 审计：`docs/results/agc_b7_mugrow_fixed_config_replay_vs_free_run_20261020_r1.json`。GreenLight 与 Greenhouses Modelica Library 仍仅作方程/组件结构参考，不构成 AGC 参数校准证据。

模型保持 `experimental / hold`。
