# AGC V2 B3：冠层与地面凝结液膜库存候选

日期：2026-09-18  
状态：`surface_film_storage_candidate` / `experimental` / `promotion_status=hold`  
默认路径：`instant_drainage`（未更改）

## 查缺结果

既有表面液膜候选已将玻璃、热幕和遮光幕凝结接入 `PhysicalState.surface_water_mass_by_node_kg_m2`，但冠层与地面凝结仍直接流向 `condensate` 边界。这样虽然逐步空气水汽量和潜热有账可查，却没有保存冠层/地面表面的跨子步液水库存。本次在显式启用液膜候选时补齐 `canopy_film` 和 `floor_film` 两个节点。

## 方程与状态边界

仅在 `surface_film_storage_candidate` 模式下：

```text
condensation: indoor_air → canopy_film / floor_film
drainage:     canopy_film / floor_film → condensate boundary

drainage_rate = min(film_mass / tau_drain, film_mass / dt)
```

- 凝结水、表面液膜库存和排液均由 `WaterMassFlux` 送入中央守恒求解器；液膜状态由求解器单次更新。
- 凝结潜热仍由同一 `phase_change_id` 配对，进入对应 canopy/floor 热节点。
- 排液受子步开始时已有库存限制；同一子步新凝结的水不会被同一步排走。
- 候选模式要求玻璃、两层幕、冠层和地面五个表面均提供明确初始液膜质量及排液时间常数；缺项拒绝，不以零补值。
- 本次未加入冠层/地面的再蒸发、叶面润湿度或液膜热容量；该简化可能影响干燥过程，不能解释为完整湿表面热质传递模型。

## 外部参考与参数证据

固定版本 Greenhouses Modelica Library 的 Cover 说明覆盖层凝结潜热，并明确其玻璃凝结通常排走、忽略覆盖层再蒸发；ThermalScreen 说明忽略幕布储水，并将凝结水视为上侧再蒸发或滴落。其 Canopy/SurfaceVP 与蒸汽质量传递组件为表面饱和蒸汽压和端口方向提供结构参考。它没有给出 AGC 冠层/地面液膜排液时间常数，也不证明本候选采用的液膜库存适用于 AGC。

五个 `*_film_drainage_time_constant_s` 均登记为本地一阶排液候选参数，值仅来自明确的运行情景；统一参数来源索引新增五条记录，单位为秒、校准状态为 `not_AGC_calibrated`、AGC 可辨识性为 `not_identified_from_AGC_data`。参数没有来源支持的统计范围时明确保持未知。五个液膜初始库存同样属于隐藏状态先验，不是观测。

机器可读索引：[统一参数索引 r5](../results/agc_b0_unified_parameter_index_20260918_r5.json)。

## 验证

- 合成场景验证：冠层与地面凝结分别进入各自膜库存；凝结潜热目标节点正确；既有液膜排液符合各自时间常数；空气+膜库存的中央水量残差为零。
- 现有玻璃/幕布膜候选测试更新为五节点固定拓扑，并继续检查幕打开时已有膜仍排液、资源排液量与库存损失一致。
- 参数来源测试验证五个排液常数均作为候选登记；运行绑定含稳定 ID、单位和 `not_AGC_calibrated` 状态。
- 关联测试：`tests/test_b0_unified_parameter_index.py`、`tests/test_b0_runtime_parameter_traceability.py`、`tests/test_v2_multinode_thermal_flux.py`、`tests/test_v2_conservation_kernel.py`，共 **85 passed**。
- 全仓库回归：`py -3.1 -m pytest -q`，**493 passed in 244.25s**；固定参考知识库：`py -3.1 tools/reference_kb.py verify`，`VERIFY OK`。

## 未通过/未声称

未运行 AGC 隐藏状态或凝结事件验证；没有冠层叶面/地面液水观测，无法辨识初始膜量、凝结传质系数或排液时间常数。没有开展跨步长和排液时间常数敏感性、长期液膜积累/干燥场景或六团队留出预测。该补充只关闭通量—状态结构缺口的一部分，不表示 B3 完成，不改变 V1、默认物理模型或全局晋级状态。
