# P1 候选模型验证记录

## 结论

P1 已实现为可独立启用的候选分支，默认仍为 V1：`ventilation_model=legacy`、`structure_model=disabled`。候选状态固定为 `experimental`，`promotion_status=hold`。

## 已检查内容

- 共享通风候选用同一 `shared_air_mass_flow_kg_m2_s` 生成空气输运、显热、水汽和 CO₂交换；缺少有效几何时返回显式回退信号。
- 聚合结构候选只增加一个 `structure_temperature_c`，并输出结构—空气和结构—室外热通量。
- 多节点候选包含玻璃、顶部空气、冠层、地面和热幕状态；它不启用聚合结构状态，也不叠加 V1 的旧热储能状态。
- 候选隐藏状态从已有状态继续积分，不会因 `from_air_temperature` 初始化策略在每个步长被重置。
- `StructureModelParameters` 独立记录参数来源、先验范围和证据等级；默认来源标记为文献先验，不是 AGC 校准。
- 共享通风候选禁止同时配置三条旧的独立通风增益，避免重复拟合温度、湿度和 CO₂通风效应。

## 验证边界

当前 6 个 P1 专用测试和全量 184 个测试通过。结果仅证明接口、单位方向、同源通量、状态持久化、互斥和 V1 回归性质；由于 AGC 没有玻璃、顶部空气、冠层、地面和幕布温度，也没有完整逐记录可用时间，不能据此声称候选模型已完成 AGC 参数辨识或预测验证。

机器可读结果见 [`p1_candidate_validation_20260916.json`](../results/p1_candidate_validation_20260916.json)。
