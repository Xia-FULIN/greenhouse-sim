# AGC B3：作物 CO₂输入的空气分区耦合审计

日期：2026-09-29  
状态：本地空气分区/有效容量语义已对齐并复测；仍为 `experimental` / `promotion_status=hold`

## 发现

V2 多节点状态可以分别保存 `indoor_air` 与 `top_air` 的干空气和 CO₂质量，但两个作物候选此前都从 `state.inventories` 的总库存计算 CO₂浓度。多区时，总质量除以总干空气质量得到的是混合后的平均浓度，既不代表作物所在的主空气区，也不符合 `canopy_transpiration` 当前使用的 `indoor_air` 局部浓度。这会让顶部空气状态通过汇总库存非物理地影响冠层碳同化。

## 参考证据与推断边界

- **上游事实：** 固定版本 GreenLight 的 Vanthoor Ch.8 定义 `co2Air` 为幕下主舱 CO₂浓度，`co2Top` 为幕上顶部舱 CO₂浓度；两者拥有独立容量与交换项。其 Ch.9 作物方程使用由 `co2Air` 派生的 `co2InPpm`。来源快照位于 `C:/Users/kyle/greenhouse-reference-archive/greenlight/greenlight/models/katzin_2021/definition/vanthoor_2011/greenhouse_vanthoor_2011_chapter_8.json` 和 `crop_vanthoor_2011_chapter_9_simplified.json`，对应上游固定版本 `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f`。
- **本地架构事实：** V2 把 `indoor_air` 和 `top_air` 建模为不同空气库存；蒸腾组件将水汽输送到 `indoor_air`，主空气节点也是当前室内观测与作物作用的默认物理区域。
- **实现推断：** 因此 V2 作物的 CO₂输入应使用主空气区局部浓度，而不是跨区库存平均；但 ppm 换算还必须遵循本地 `co2_capacity_kg_m2_ppm` 有效转换约定，不能另用与本地转换不一致的理想气体换算。该约定不是已确认的物理 CO₂容量测量，也不证明作物响应方程。

## 修改

- 新增共用 `co2_concentration_ppm(state, air_node="indoor_air")`：节点质量除以按节点干空气比例分配的本地有效 CO₂容量；单节点状态等价于 `co2_mass / co2_capacity`。节点键不匹配、缺少目标节点或容量无效时显式报错。
- `CropCarbonFluxGenerator`、`VanthoorChapter9CropFluxGenerator` 和 `CanopyTranspirationFluxGenerator` 共用该换算，保证冠层碳同化与蒸腾阻力不会对同一状态读取不同的 CO₂浓度。
- 全仓回归最初暴露出本次引入的分子量换算与本地有效容量不一致：一个 1 小时收获边界情景退化失败（作物读取 141 ppm，而蒸腾读取 429 ppm）。已改为共享容量语义，并把失败情景纳入回归。
- 没有改变 V1 更新器、候选模型参数、状态方程、AGC 数据或晋级标记。

## 回归验证

新增双区差异案例：主空气 CO₂为 0.00096 kg / 2.4 kg 干空气，顶部空气 CO₂为 0.00027 kg / 1.2 kg 干空气，总有效容量为 `1.8e-6 kg/ppm`。三种冠层组件均读到主空气 800 ppm；按合并库存转换的 683 ppm 不会混入主空气响应。单节点候选维持其 `mass/capacity` 转换。

执行：

```text
python -m pytest -q --tb=short tests/test_v2_conservation_kernel.py::test_crop_models_use_indoor_air_co2_not_aggregate_multinode_concentration tests/test_v2_conservation_kernel.py::test_crop_carbon_generator_caps_long_step_respiration_and_pairs_co2 tests/test_v2_b3_integrated_crop_harvest_boundary.py
5 passed in 66.34s
```

另：本次完整 `tests/` 曾报告 `784 passed, 3 failed`；其中两项是通风审计仍假定 roof flow 进入 `indoor_air` 的过时断言，已按当前 `top_air` 路由更新；第三项为上述容量换算回归，已修复并复测。修复后完整测试套件尚未重跑。以上均不构成作物 CO₂响应校准、轨迹预测验证或模型晋级依据。
