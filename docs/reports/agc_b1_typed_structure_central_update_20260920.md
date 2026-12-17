# B1 typed central updater 结构节点接入审计（2026-09-20）

本次将显式结构容量映射接入 `advance_state_from_flux_bundle`：

- 聚合模式更新 `structure` 节点；
- 多节点候选更新 `glass`、`top_air`、`canopy`、`floor` 和 `thermal_screen`；
- 历史 coupling 标签 `thermal_structure` 在 typed updater 中映射到 V2 状态节点 `structure`；
- 缺少显式结构容量时不启用隐藏节点温度更新；默认 V1 路径不改变。

多节点模式不再使用一个聚合 `thermal_structure → indoor_air` 边来代替全部节点，而是分别记录玻璃、顶部空气、冠层、地面和幕布到空气/室外的热边界；这避免了多节点状态只获得输入热量、却丢失节点间换热的错误。

同时，候选结构的输入热量拆分为：

```text
direct_heat_boundary → indoor_air
thermal_input → structure node(s)
structure node → indoor_air / outdoor_air
```

管路水体候选仍由独立的 `HydronicPipeFluxGenerator`/V2 多节点运行时管理；当前 AGC simulator typed replay 不把缺少本地管道几何和容量辨识的管道先验静默接入默认路径。观测到的 `pipe_temperature_c` 仍作为执行器/边界语义保留，不能据此宣称完成管壁热状态验证。

因此加热和太阳输入不会在空气节点和结构节点重复计入。`step_typed_flux` 不再用 V1 结果覆盖已经由 typed central updater 更新的结构温度；执行器状态仍由原执行器边界保留。

验证：

- `tests/test_v2a_contracts.py tests/test_p1_candidates.py tests/test_simulator.py`：73 passed；
- 多节点快照往返与后续 continuation 测试通过，隐藏温度和执行器状态均可恢复；
- 全量回归：679 passed，0 failed（573.77 s）；
- 默认 `step` 路径和 V1 兼容性测试通过。

这仍是实验性 central replay，不构成 AGC 校准或正式预测验收；模型状态保持 `experimental`，晋级状态保持 `hold`。
