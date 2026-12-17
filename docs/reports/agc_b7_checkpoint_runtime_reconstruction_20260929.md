# B7 末端快照运行对象重建与 continuation 审计

日期：2026-09-29  
状态：`experimental`；`promotion_status=hold`

## 目的

此前 B7 pilot 将末端状态写成正式 `V2SimulationSnapshot`，并验证 JSON 往返、拓扑/配置/步长/runtime 指纹；但没有用该状态重新构造同一组件图并推进后续区间。本次补上这一软件恢复子项。

## 修正

`_make_loop` 既可接收尚未创建 pipe 节点的初态，也可接收已携带 pipe 节点的 checkpoint 状态。对于后者，工厂保留快照中的 `pipe` 节点温度，不再调用一次性初始化函数；同时检查 `PhysicalState.pipe_temperature_c` 与节点温度一致。新初态的旧初始化分支不变，来源和初始化策略仍按原先逻辑登记。

## 验证

`test_agc_free_run_pilot_runs_without_future_measured_actuator_replacement` 现在从序列化末端快照重建两套独立的 B7 运行对象，各自恢复并在同一 held command/disturbance 下继续一个 5 分钟区间。测试逐项比较 continuation 的完整 `PhysicalState`、执行器输出、FluxBundle 子步序列、观测队列、controller state、资源累计和传感器响应记忆；两条恢复轨迹完全一致。该测试与 B7 pilot 测试文件共 10 项通过。

## 证据边界

- 这证明同一候选配置、同一快照和同一 held-input 延续下，可重建运行对象并得到确定性一致的 continuation。
- 本次 continuation 继续使用快照内最后保持的命令与天气/扰动，不是读取下一条 AGC 设定和天气后重新计算控制动作；因此不能称为新的控制器决策周期，也不验证未知 Priva 逻辑。
- 这不是跨进程部署测试、现场控制响应验证或自由预测性能验证；隐藏状态与参数仍含候选先验。
- 初始状态与末端快照不混用；AGC 数据、V1 输出和验收阈值未改动。

## 复跑

```text
uv run --with pytest --with tzdata python -m pytest tests/test_v2_b7_free_run_agc_pilot.py -q
10 passed in 55.51s
```

机器代码/数据哈希快照见 [`r130`](../results/agc_b0_current_snapshot_20260929_r130.json)。
