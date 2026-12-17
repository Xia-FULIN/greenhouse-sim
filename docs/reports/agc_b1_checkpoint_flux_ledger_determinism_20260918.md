# B1.6 快照恢复与通量账本确定性核验

日期：2026-09-18  
状态：`candidate_composition_checkpoint_determinism_verified`; B1 总体验收仍 `open`。  
模型状态：`experimental`; 晋级状态：`hold`。

## 核验问题

B1 要求运行中断后从完整快照恢复，下一段状态更新应与不中断连续运行确定性一致。上一轮已将 `component_id` 写入 FluxBundle 和逐步 FluxLedger；因此本次额外核对恢复后这些审计记录也应逐步一致，而不只是最终温度相同。

## 当前快照边界

`V2SimulationSnapshot` 保存物理状态、实际执行器状态、保持命令/扰动、控制器状态、观测队列、待处理事件、随机数状态、资源累计账本和传感器响应记忆；恢复要求拓扑、配置、内部步长及运行时组件指纹一致。逐步 FluxLedger 不作为持久状态存入快照，因为它是每子步由 FluxBundle 和拓扑纯计算得到的结果；恢复后重新生成并与连续运行对比。

## 验证结果

增强 `test_full_candidate_flux_and_actuator_composition_resumes_field_for_field`，覆盖完整 AGC 候选组合和跨区间 checkpoint：

- 不中断 600 秒运行与 300 秒 checkpoint、JSON 序列化/恢复、再运行 300 秒的轨迹比较；
- 每个子步 `FluxLedger.to_dict()` 全字段相等，而非只比较状态和通量 bundle；
- ledger 的组件归属审计在候选组合运行中均为 `complete`；
- 反转输入组件注册顺序后，运行时 fingerprint、逐步 FluxBundle 和逐步 FluxLedger 均不变。

定向验证：`tests/test_v2_b1_candidate_composition_checkpoint.py` 与 `tests/test_v2_runtime_and_snapshot.py`，**18 passed**。当前生产代码在这轮没有修改；前一轮生产实现的完整回归仍为 **514 passed**。此次额外验证只扩展了 checkpoint 测试断言。

## 限制与后续门槛

该证据验证的是已覆盖候选组合及相应运行器的确定性，不自动证明所有第三方 FluxGenerator 都无内部隐状态。当前被组合的本地物理生成器配置固定且 `compute` 使用上下文计算；执行器、控制器、传感器随机态分别由实际输出/控制器状态/随机数状态和传感器响应记忆持有。后续若加入有内部可变状态的生成器，必须扩展快照 state protocol 或在注册时拒绝不可检查的隐状态。

此项不证明数值预测精度、长期稳定性、AGC 参数辨识或 B1 全部门槛完成；V1 对照、拓扑/事件场景覆盖及更多机制守恒案例仍需单独验收。

机器可读摘要见 [B1.6 checkpoint/ledger 结果](../results/agc_b1_checkpoint_flux_ledger_determinism_20260918.json)。
