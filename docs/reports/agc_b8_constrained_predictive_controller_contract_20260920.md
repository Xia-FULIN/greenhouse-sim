# B8 约束预测控制候选合约审计

## 结论

当前 B8 候选控制器具备可审计的设定值选择接口，但仍不能进入 AGC 运行。当前权威状态要求 B5–B7 联合准备度、AGC 预测接口和控制目标/边界先通过，因此运行时继续 fail closed。

## 已验证内容

- 控制器只生成 `ControlIntent`，不直接写执行器状态或温室物理状态。
- 输出意图包含整体 `available_time` 和字段级 `setpoint_available_times`。
- 设定值越界候选会被拒绝。
- 多情景鲁棒候选要求所有情景通过安全边界；目标评分使用最坏情景。
- 每个鲁棒情景必须声明 `weather`、`parameter`、`actuator` 或 `combined` 类型，并提供来源和证据等级。
- 当前 `experimental / hold` 状态不能构造可运行的预测控制器。

## 合成夹具范围

审计使用合成的已验证门控夹具和两个候选情景，用于测试接口逻辑、可用时间和最坏情景筛选。情景不是 AGC 天气、参数后验或执行器实测读回。

## 未证明事项

- AGC 预测精度和独立留出性能；
- AGC-grounded 目标、边界和代价权重；
- 多天气、参数和执行器不确定性下的生产运行性能；
- Priva 气候计算机内部控制逻辑等价。

因此本审计不会改变 B8 的开放项、全局 `model_status=experimental` 或 `promotion_status=hold`。
