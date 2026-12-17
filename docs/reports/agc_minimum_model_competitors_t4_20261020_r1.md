# AGC 最小充分模型竞争配置登记（T4）

生成时间：2026-10-20T02:09:46.202919+00:00。状态：`design_registration_not_model_comparison`；模型 `experimental / hold`。

该登记先核实代码边界和比较条件，不代表五种配置都已经具备统一回放入口，也不代表已经进行了参数筛选。

| 配置 | 当前入口/代码状态 | 状态自由度 | 新增参数预算与边界 | 比较缺口 |
|---|---|---|---|---|
| M0 | implemented_historical_runner; exposure_is_historical | ['V1 indoor climate state', 'V1 existing effective storage representation'] | existing V1 registry; no new P1 parameters | reference only; common frozen-window adapter and same-window output record still to be assembled |
| M1 | implemented_component_replay_candidate; not whole-greenhouse validation | ['current V2 climate state; no added thermal structure state in this component integration'] | effective window areas, vent height, leakage, discharge/wind coefficients, screen factor, effective air volume, outdoor CO2; these are scenario values, not AGC estimates | requires same windows/initial states/forcing and output metrics as M0 |
| M2 | equation_and_component_present; no current P1 frozen six-team common runner verified | ['T_structure candidate; initialized from air temperature only under explicit prior'] | structure capacity, air-structure conductance, structure-outdoor conductance, structure input fraction, and hidden initial state policy | needs a new adapter; old V1 report is historical and not equivalent to new P1 interface |
| M3 | not_verified_as_comparable_integrated_runner | ['V2 indoor air', 'T_structure'] | M1 effective ventilation combinations plus M2 effective thermal combinations; interaction must be profiled, not one-factor tuned independently | requires adapter and immutable experiment spec before fitting |
| M4 | implemented_complex_candidate; prior- and initialization-sensitive; experimental/hold | ['indoor air', 'top air', 'glass', 'canopy', 'floor/soil', 'thermal screen', 'blackout screen and other configured V2 inventories'] | many literature/analyst priors; node capacities, conductances, optical terms, airflow geometry and initial hidden states | must compare only after matching window, forcing, initial observed state, runtime step and accounting across M0-M3 |

## 公平比较约束

- 五种配置必须一致：input timestamps。
- 五种配置必须一致：measured weather boundary。
- 五种配置必须一致：realized actuator boundaries。
- 五种配置必须一致：initial observed T/RH/CO2。
- 五种配置必须一致：evaluation windows。
- 五种配置必须一致：outer and internal step policy。
- 五种配置必须一致：metrics and failure accounting。

下列操作会使结果不可比较：窗口内读取未来 T/RH/CO₂、未披露的不等调参预算、逐窗口自由改参、删除失败轨迹。

## 当前可执行判断

M0 可作为 V1 历史边界回放基准，M1 有 V2 共享通风组件回放，M4 有复杂候选回放。M2 的聚合状态方程和 V1 对照脚本存在，但还没有核实出统一的新 P1 六队窗口适配器；M3 的两个组件虽在代码中存在，也没有登记为公平对照的集成运行入口。故现在不能把历史分散结果拼成 M0–M4 性能排名。
下一步先实现共同输入/初始化/输出记录适配器，再冻结窗口和预算。拟合时只报告有效组合；若参数剖面不闭合或同等拟合的参数组给出不同输入—输出响应，复杂节点降为情景并限制用途。

机器可读登记：`agc_minimum_model_competitors_t4_20261020_r1.json`。
