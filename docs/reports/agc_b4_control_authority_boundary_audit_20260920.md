# B4 控制权威链与现场回读边界审计

## 结论

当前 V2 已实现可审计的候选控制链：`ControlIntent` 中的设定值进入气候计算机代理，经约束仲裁形成 `PhysicalCommand`，再由执行器动态生成 `RealizedActuatorState`，物理模型只读取实际物理输出并生成 `FluxBundle`。VIP 保持只读反馈，不被提升为设定值。

这证明的是软件接口和信息隔离，不证明已经复原 Priva 或 AGC 现场设备动态。AGC 实测命令、实际输出和独立命令响应留出仍然缺失，因此 B4 不能晋级为现场验证。

## 当前已通过的候选合同

- 设定值、VIP、执行器实际输出和物理通量在类型与来源上分离；
- 命令时间戳与实际输出时间戳分离，实际输出必须对应子步结束；
- 速率限制、饱和、联锁和原因记录保留在实际执行器状态；
- 自由运行拒绝外部观测和后续 AGC 实测执行器覆盖，避免把未来读数混入预测；
- 控制器行为回放与自由运行、同化运行使用不同输入边界；
- 快照恢复保留控制器状态、观察队列、气象证据和估计器消费记录。

## 可复现证据

```text
python -m pytest tests/test_v2_closed_loop_runtime.py tests/test_v2_climate_computer_surrogate.py tests/test_v2_agc_shadow_controller_replay.py -q
```

结果：`34 passed`。

## 未完成的现场证据

1. AGC/Priva 的逐记录命令—实际输出回读链尚未获得或尚未确认语义。
2. 实际窗、幕、加热、补光、CO₂和灌溉设备的延迟、速率限制、饱和及联锁仍不能由候选参数替代。
3. 尚无独立的命令响应留出时段，不能把候选回放误称为因果执行器辨识。
4. 不能据此声称重建 Priva 内部控制算法。

## 状态判定

`candidate_chain_contract = passed`

`AGC_realized_chain = open`

`model_status = experimental`

`promotion_status = hold`

