# AGC 温室 V2-B 几何与控制体设计

## 目的与边界

V2-B 只落地几何证据、控制体语义、确定性资源边界和合成微验证，不修改 V1 默认气候方程，不把图纸推导或工程先验升级为 AGC 实测参数。

证据等级使用 `documented`、`derived_from_document`、`drawing_inferred`、`engineering_prior`、`identified_candidate` 和 `validated_local`。只有前两类的确定性值允许进入默认路径；本阶段图纸推导值仍为实验候选。

## 官方 PDF 已解决的几何量

| 量 | 数值 | 证据 | 说明 |
|---|---:|---|---|
| 隔间宽度 | 9.6 m | documented | PDF p. 4-5 |
| 隔间深度 | 10 m | documented | PDF p. 4-5 |
| 毛地面面积 | 96 m2 | derived_from_document | 9.6 x 10 |
| 单桌尺寸 | 1.62 x 6.12 x 0.8 m | documented | PDF p. 4 |
| 三桌参考面积 | 29.7432 m2 | derived_from_document | 3 x 1.62 x 6.12 |
| 地面至檐口/桁架标高 | 4.130 m | documented drawing dimension | PDF p. 5 剖面标注 4130 mm |
| 檐口以下几何体积 | 396.48 m3 | derived_from_document | 96 x 4.130；不是完整温室空气体积 |
| 屋顶上升高度 | 1.50 m，中值区间 1.35-1.65 m | drawing_inferred | 按 PDF p. 5 剖面比例候选；没有明确标注屋脊高度，不是测量值 |
| 完整几何体积 | 468.48 m3，中值区间 461.28-475.68 m3 | drawing_inferred | 396.48 + 48 x roof_rise |

V20240614_2 与 v20240628 的 p. 4 尺寸文字及 p. 5 温室剖面尺寸一致；v20240628 额外明确标示评价框/50 pots，不能把这块局部面积当作全冠层面积。尚未由官方资料解决的量：明确屋脊高度、完整屋顶表面积、管道数量/直径/长度、有效通风面积和流量系数、虫网阻力、屏幕缝隙率、围护结构热工参数和动态叶面积。

来源顺序以 `v20240614_2` 为主，`v20240628` 仅作版本核对。明确文档尺寸及确定性面积推导允许被配置使用，但这不代表其余未知几何可被默认填补；图纸比例推导的完整空气体积仍是非默认候选。此元数据澄清不修改 V1 气候方程或默认运行配置。

## 控制体契约

默认候选是一个 `indoor_air` 节点；这代表“隔间内充分混合”的假设，不是事实。`above_screen_air` 作为候选节点保留，只有屏幕开闭条件下残差或示踪实验支持后才建立双空气节点。

几何体积和有效混合体积分开：几何体积用于库存边界；有效混合体积只用于实验候选，不能替换几何库存，也不能用来掩盖通风或观测代表性误差。

冠层面积以三张桌面的生长参考面积为基准：

```text
leaf_area_m2 = LAI_per_growing_area * 29.7432
LAI_per_floor_area = leaf_area_m2 / 96
```

管道采用聚合 `UA_pipe_to_node`，不从未知的管径和长度反推管道面积。官方 `P_pipe = 2 x (T_pipe - T_air)` 先作为计费/资源代理和候选关系审查，不能直接当作完整对流加辐射热传递方程。

## 资源边界

- CO2：`kg/m2 = dosing_minutes x 0.125 g/m2/min / 1000`。这是供给边界质量，不乘留存效率。
- 灌溉：`kg/m2 = shots x 20 ml/pot x pots/m2 / 1,000,000`。必须显式提供盆密度；排水不能由灌溉时长自动推断。
- LED：总额定功率除以明确面积；8 盏、792 W、96 m2 的示例为 66 W/m2，不代表实际调光功率。
- 管道：官方温差代理保留为资源账本候选，不冒充完整热通量。
- 累计量：跨午夜下降必须有显式 reset 边界，不能把负差分当作负资源消耗。

机器可读证据见 `docs/results/v2b_geometry_resource_audit.json`；实现位于 `greenhouse_digital_twin/data/geometry_registry.py` 和 `agc_resource_channels.py`。
