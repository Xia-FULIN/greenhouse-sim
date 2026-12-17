# B2 CO₂、雾化与水量执行边界审计

## 结论

当前 V2 已将 CO₂施放、雾化脉冲、灌溉供水和排液转换为带单位、面积基准、来源和资源账本的候选通量。它们可以进入中央守恒求解器，但不能被解释为 AGC 已校准的设备模型。

## 已通过的软件边界

- CO₂实际输出只通过 `RealizedActuatorState` 进入 `CO2ActionEffectFluxGenerator`，同时产生室内 CO₂通量和剂量资源记录。
- 雾化候选将显式脉冲输出分解为水汽和未蒸发液体排出，并受当前空气饱和容量限制；蒸发部分配对潜热通量。
- 灌溉输出进入根区水库存并保留供水剂量；根区排液通过独立水通量离开根区，不与蒸腾重复扣除。
- 计量区间量没有被伪装成瞬时物理输出；未知的雾化实际输出不会静默置零。

## 可复现证据

```text
python -m pytest tests/test_v2_co2_actuator_and_flux.py tests/test_v2_fogging_pulse_and_flux.py tests/test_drainage_interval_adapter.py tests/test_v2_irrigation_actuator_and_flux.py -q
```

结果：`24 passed`。

## 现场证据边界

1. CO₂设备的实际 kg CO₂/面积/时间转换率、效率和饱和行为尚未由 AGC/Priva 回读校准。
2. AGC 发布的是雾化约束/容量信息，不等于逐记录雾化实际输出；当前雾化路径是显式情景候选。
3. 灌溉流量、单次水量、盆数/面积分母和排液累计量的区间语义仍需官方字段确认。
4. 通过守恒和单元测试不代表跨天气或跨隔间预测验证通过。

## 状态判定

`candidate_flux_contract = passed`

`AGC_parameter_validation = open`

`model_status = experimental`

`promotion_status = hold`

