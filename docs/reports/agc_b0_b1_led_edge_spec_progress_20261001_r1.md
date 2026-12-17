# AGC B0/B1 当前配置追溯与 LED 预期通量边补充 r1

日期：2026-10-01  
状态：B0 `partial`；B1 `acceptance_open`；模型 `experimental`；晋级 `hold`。

## 本轮核验事实

1. 当前显式 LED 候选运行配置的参数审计记录 233 个活动数值项，0 个活动数值项完全无追溯；但总体状态仍为 `audit_only_partial_explicit_parameter_bindings_not_registry_closed`。其中 49 个数值项缺注册表名称/族匹配，5 个几何字段未知。`no untraceable active value` 不等价于“每个配置参数均具有完整稳定 ID、单位、面积基准、范围、来源版本、校准/可辨识性和 fallback 元数据”。机器审计为 [LED 配置参数追溯 r1](../results/agc_b0_candidate_config_traceability_20261001_r1_led.json)。

2. 既有预期边 v1 没登记新 LED PAR 短波能量候选边。为保持旧规格可追溯，本轮未改写 v1，而新增 [expected-edge spec v2](../design/agc_b1_expected_edge_spec_v2.json)，明确登记 solar_and_led→canopy、→floor 与→sky 三条候选能量分配边。`sky` 是聚合未吸收辐射边界，不是测量到的反射。

3. 用更新后的 B7 LED-enabled 组件运行六团队×三个共享五分钟窗口、1 秒子步，共 18 个运行。新边图：[r3 LED energy edge graph](../results/agc_b1_multidomain_edge_graph_20261001_r3_led_energy_v2.json)。三条新边在 18 个运行中的 1 个运行出现，且该运行的 300 个子步均非零；这说明所选窗口里 LED 实际输出覆盖稀疏，不能据此声称跨动作或跨条件充分验证。

4. Expected-edge v2 对账共 68 条预期边：67 条在所选运行中观察到非零、1 条仅零值、0 条 activation-unproven、0 条实际发出但未登记的边。联合配置审计为 [B1 integrated configuration-edge audit r3](../results/agc_b1_integrated_configuration_edge_audit_20261001_r3_led_energy_v2.json)：18/18 配置指纹匹配，18/18 对所选候选拓扑结构完整，但 closure 仍是 `review_required`，保留 288 个配置级 unknown finding（16 个重复出现的 unknown 标识×18 配置），不可解释成 288 个独立物理缺陷。

## 判断与限制

- 新规格把上一轮新增物理路径纳入 B1 可检查合同；这是预期边覆盖，不是 AGC 真值或外部模型证明。
- 18/18 指纹匹配证明边图与重建配置一致；不证明参数闭合、隐藏状态正确、完整设备拓扑已经建成或预测有效。
- 本轮 5 s/min 雾化输入是分析者情景；不是实际雾化输出观测。
- 当前 V1 仍是独立可运行对照路径，r10 六团队冻结输出比较通过；这不等于 V1/V2 预测等价。
- 推荐的下一步不是增加状态节点，而是逐一处理 B0 的 49 个数值配置/注册表名称未匹配项与 5 个未知几何项，再扩展 B1 到预注册单动作/组合动作和快照分段等价矩阵。

定向 B0/B1 与 spec 版本测试：18 passed；全仓测试未运行。参考知识库状态需在本轮收尾时再运行校验。预测门槛仍未通过。
