# B7 执行器故障候选 V2 运行时闭合 r1

## 实现

新增 FaultScenarioActuatorStepper 装饰器，把合成故障应用在正常执行器动态之后、物理通量生成之前。它不更改约束后命令，不直接写入温室状态；V2Runtime 只看到标记为 synthetic_fault_scenario_not_AGC_observed 的故障后实际输出。配置指纹包含底层执行器步进器和全部故障场景。

定向 CO2 案例覆盖 none、stuck、rate_limited、one_step_delay、lag 五种情景。每一种均检查故障后的实际请求进入 CO2ActionEffectFluxGenerator、CO2 库存增量等于 CO2 通量积分、资源剂量与库存增量一致，并且 10 s 检查点恢复后与连续运行的状态及资源账本一致。

## 验收与限制

运行测试：

```powershell
uv run --extra test python -m pytest tests/test_b7_actuator_fault_runtime.py tests/test_b7_actuator_fault_scenarios.py -q
```

结果为 7 passed。它只证明指定 CO2 候选配置下的运行时软件链和库存账本闭合。故障类型、发生时间、幅度、CO2 执行器参数均为分析情景；AGC 没有对应的故障标签或独立实测质量流，不能据此估计现场故障率、响应参数或预测效益。传感器故障、控制器降级安全策略、概率不确定性传播及多天气故障评估仍未覆盖。B7 的 AGC 命令/读回独立验证门保持开放；模型仍为 experimental，晋级仍为 hold。
