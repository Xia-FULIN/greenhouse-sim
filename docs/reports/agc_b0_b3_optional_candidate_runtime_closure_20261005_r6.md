# B0/B3 可选候选运行配置闭合审计

本审计策略为 `require_candidate_closure`；只构造配置并读取运行闭合报告，不推进状态，不执行自由运行。显式情景先验可被接受为候选输入，但不能解释为 AGC 校准。

| 配置 | 审计状态 | invalid | 未闭合总数 | unknown | 不适用 | scenario assumption | documented prior |
|---|---|---:|---:|---:|---:|---:|---:|
| base_led | review_required | 0 | 248 | 13 | 3 | 167 | 68 |
| irrigation_scenario | review_required | 0 | 248 | 13 | 3 | 167 | 68 |
| fogging_scenario | review_required | 0 | 248 | 13 | 3 | 167 | 68 |
| surface_film_candidate | review_required | 0 | 253 | 13 | 3 | 172 | 68 |
| pipe_condensation_candidate | review_required | 0 | 248 | 11 | 3 | 169 | 68 |

## 未知项（不得用默认值补成现场证据）

### base_led

- `geometry_parameter: canopy_area_m2` — **measurement_or_observed_crop_state_required**; 官方资料可支持 29.7432 m² 栽培桌参考面积，但动态叶面积需 LAI 或直接叶面积证据。 下一步证据：补充 AGC 叶面积/LAI 记录，或明确标注作物状态初始化先验；不能用桌面面积代替动态冠层面积。
- `geometry_parameter: cover_area_m2` — **drawing_prior_only_not_documented_fact**; 官方几何审计没有覆盖层尺寸；按屋顶图比例推算最多只能形成明确标注的先验范围。 下一步证据：需要带尺寸的玻璃/屋顶图纸或现场测绘；否则仅保留不确定区间和候选状态。
- `geometry_parameter: pipe_heat_transfer_area_m2` — **equipment_record_required_or_effective_UA_reparameterization**; 官方资料没有给出管道数量、直径或长度；换热面积与传热系数相互混杂。 下一步证据：需要供热管路图/设备清单和管侧温度，或改用可辨识的等效 UA；不能只凭热需求反推面积。
- `geometry_parameter: screen_effective_area_m2` — **plan_area_scenario_only_effective_area_unobserved**; 96 m² 温室平面占地有文档依据，但不等同于幕布有效面积、搭接或缝隙导通。 下一步证据：需要幕布布局及搭接/间隙尺寸；任何按占地面积代入的值都只能作为具名情景先验。
- `geometry_parameter: vent_effective_area_m2` — **technical_geometry_and_flow_test_required**; 官方资料缺少开口尺寸/自由面积和流量系数；仅有开度百分比不能确定通风量。 下一步证据：需要屋顶/侧窗尺寸、开度角映射、防虫网压降，最好再有示踪或 airflow 测量辨识。
- `model_parameter: flux_composition.components[2].candidate_hydronic_pipe:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — **disabled_local_candidate_without_supported_prior**; 本地线性管道凝结系数没有对应的上游系数依据，也无法由已发布 AGC 输出辨识。 下一步证据：需要管壁温度和凝结/湿润证据，或单独做有界参数情景研究；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_condensation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; AGC 观测和固定版本参考项目均未提供可直接移植的本地饱和差传质系数。 下一步证据：需要表面温度与凝结量观测，再做留出辨识；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_film_evaporation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; 已发布 AGC 通道无法识别冠层/地面液膜蒸发；仅靠空气或幕间湿度不能将其分离。 下一步证据：需要表面湿润/液膜库存及表面温度观测；否则只能进行有界敏感性情景分析。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_condensation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; AGC 观测和固定版本参考项目均未提供可直接移植的本地饱和差传质系数。 下一步证据：需要表面温度与凝结量观测，再做留出辨识；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_film_evaporation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; 已发布 AGC 通道无法识别冠层/地面液膜蒸发；仅靠空气或幕间湿度不能将其分离。 下一步证据：需要表面湿润/液膜库存及表面温度观测；否则只能进行有界敏感性情景分析。
- `model_parameter: model_parameters.hydronic_parameters:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — **disabled_local_candidate_without_supported_prior**; 本地线性管道凝结系数没有对应的上游系数依据，也无法由已发布 AGC 输出辨识。 下一步证据：需要管壁温度和凝结/湿润证据，或单独做有界参数情景研究；目前保持禁用。
- `state_field: crop_biomass_kg_m2` — **literature_prior_only_AGC_state_unobserved**; GreenLight 文献初始化只能作为先验，不是 AGC 生物量观测；公开 AGC 数据没有直接给出该状态。 下一步证据：需要独立作物生物量/LAI 测量；否则显式保留宽先验及其不确定性。
- `state_field: root_zone_water_mass_kg_m2` — **initial_inventory_unobserved_scenario_value_only**; 配置虽有数值，但初始化仍标记为未知；灌溉累计量不能反推出初始基质含水量。 下一步证据：需要初始基质含水率、根区体积/容重；否则只能采用显式有界情景及不确定性。

### irrigation_scenario

- `geometry_parameter: canopy_area_m2` — **measurement_or_observed_crop_state_required**; 官方资料可支持 29.7432 m² 栽培桌参考面积，但动态叶面积需 LAI 或直接叶面积证据。 下一步证据：补充 AGC 叶面积/LAI 记录，或明确标注作物状态初始化先验；不能用桌面面积代替动态冠层面积。
- `geometry_parameter: cover_area_m2` — **drawing_prior_only_not_documented_fact**; 官方几何审计没有覆盖层尺寸；按屋顶图比例推算最多只能形成明确标注的先验范围。 下一步证据：需要带尺寸的玻璃/屋顶图纸或现场测绘；否则仅保留不确定区间和候选状态。
- `geometry_parameter: pipe_heat_transfer_area_m2` — **equipment_record_required_or_effective_UA_reparameterization**; 官方资料没有给出管道数量、直径或长度；换热面积与传热系数相互混杂。 下一步证据：需要供热管路图/设备清单和管侧温度，或改用可辨识的等效 UA；不能只凭热需求反推面积。
- `geometry_parameter: screen_effective_area_m2` — **plan_area_scenario_only_effective_area_unobserved**; 96 m² 温室平面占地有文档依据，但不等同于幕布有效面积、搭接或缝隙导通。 下一步证据：需要幕布布局及搭接/间隙尺寸；任何按占地面积代入的值都只能作为具名情景先验。
- `geometry_parameter: vent_effective_area_m2` — **technical_geometry_and_flow_test_required**; 官方资料缺少开口尺寸/自由面积和流量系数；仅有开度百分比不能确定通风量。 下一步证据：需要屋顶/侧窗尺寸、开度角映射、防虫网压降，最好再有示踪或 airflow 测量辨识。
- `model_parameter: flux_composition.components[2].candidate_hydronic_pipe:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — **disabled_local_candidate_without_supported_prior**; 本地线性管道凝结系数没有对应的上游系数依据，也无法由已发布 AGC 输出辨识。 下一步证据：需要管壁温度和凝结/湿润证据，或单独做有界参数情景研究；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_condensation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; AGC 观测和固定版本参考项目均未提供可直接移植的本地饱和差传质系数。 下一步证据：需要表面温度与凝结量观测，再做留出辨识；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_film_evaporation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; 已发布 AGC 通道无法识别冠层/地面液膜蒸发；仅靠空气或幕间湿度不能将其分离。 下一步证据：需要表面湿润/液膜库存及表面温度观测；否则只能进行有界敏感性情景分析。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_condensation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; AGC 观测和固定版本参考项目均未提供可直接移植的本地饱和差传质系数。 下一步证据：需要表面温度与凝结量观测，再做留出辨识；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_film_evaporation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; 已发布 AGC 通道无法识别冠层/地面液膜蒸发；仅靠空气或幕间湿度不能将其分离。 下一步证据：需要表面湿润/液膜库存及表面温度观测；否则只能进行有界敏感性情景分析。
- `model_parameter: model_parameters.hydronic_parameters:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — **disabled_local_candidate_without_supported_prior**; 本地线性管道凝结系数没有对应的上游系数依据，也无法由已发布 AGC 输出辨识。 下一步证据：需要管壁温度和凝结/湿润证据，或单独做有界参数情景研究；目前保持禁用。
- `state_field: crop_biomass_kg_m2` — **literature_prior_only_AGC_state_unobserved**; GreenLight 文献初始化只能作为先验，不是 AGC 生物量观测；公开 AGC 数据没有直接给出该状态。 下一步证据：需要独立作物生物量/LAI 测量；否则显式保留宽先验及其不确定性。
- `state_field: root_zone_water_mass_kg_m2` — **initial_inventory_unobserved_scenario_value_only**; 配置虽有数值，但初始化仍标记为未知；灌溉累计量不能反推出初始基质含水量。 下一步证据：需要初始基质含水率、根区体积/容重；否则只能采用显式有界情景及不确定性。

### fogging_scenario

- `geometry_parameter: canopy_area_m2` — **measurement_or_observed_crop_state_required**; 官方资料可支持 29.7432 m² 栽培桌参考面积，但动态叶面积需 LAI 或直接叶面积证据。 下一步证据：补充 AGC 叶面积/LAI 记录，或明确标注作物状态初始化先验；不能用桌面面积代替动态冠层面积。
- `geometry_parameter: cover_area_m2` — **drawing_prior_only_not_documented_fact**; 官方几何审计没有覆盖层尺寸；按屋顶图比例推算最多只能形成明确标注的先验范围。 下一步证据：需要带尺寸的玻璃/屋顶图纸或现场测绘；否则仅保留不确定区间和候选状态。
- `geometry_parameter: pipe_heat_transfer_area_m2` — **equipment_record_required_or_effective_UA_reparameterization**; 官方资料没有给出管道数量、直径或长度；换热面积与传热系数相互混杂。 下一步证据：需要供热管路图/设备清单和管侧温度，或改用可辨识的等效 UA；不能只凭热需求反推面积。
- `geometry_parameter: screen_effective_area_m2` — **plan_area_scenario_only_effective_area_unobserved**; 96 m² 温室平面占地有文档依据，但不等同于幕布有效面积、搭接或缝隙导通。 下一步证据：需要幕布布局及搭接/间隙尺寸；任何按占地面积代入的值都只能作为具名情景先验。
- `geometry_parameter: vent_effective_area_m2` — **technical_geometry_and_flow_test_required**; 官方资料缺少开口尺寸/自由面积和流量系数；仅有开度百分比不能确定通风量。 下一步证据：需要屋顶/侧窗尺寸、开度角映射、防虫网压降，最好再有示踪或 airflow 测量辨识。
- `model_parameter: flux_composition.components[2].candidate_hydronic_pipe:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — **disabled_local_candidate_without_supported_prior**; 本地线性管道凝结系数没有对应的上游系数依据，也无法由已发布 AGC 输出辨识。 下一步证据：需要管壁温度和凝结/湿润证据，或单独做有界参数情景研究；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_condensation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; AGC 观测和固定版本参考项目均未提供可直接移植的本地饱和差传质系数。 下一步证据：需要表面温度与凝结量观测，再做留出辨识；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_film_evaporation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; 已发布 AGC 通道无法识别冠层/地面液膜蒸发；仅靠空气或幕间湿度不能将其分离。 下一步证据：需要表面湿润/液膜库存及表面温度观测；否则只能进行有界敏感性情景分析。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_condensation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; AGC 观测和固定版本参考项目均未提供可直接移植的本地饱和差传质系数。 下一步证据：需要表面温度与凝结量观测，再做留出辨识；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_film_evaporation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; 已发布 AGC 通道无法识别冠层/地面液膜蒸发；仅靠空气或幕间湿度不能将其分离。 下一步证据：需要表面湿润/液膜库存及表面温度观测；否则只能进行有界敏感性情景分析。
- `model_parameter: model_parameters.hydronic_parameters:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — **disabled_local_candidate_without_supported_prior**; 本地线性管道凝结系数没有对应的上游系数依据，也无法由已发布 AGC 输出辨识。 下一步证据：需要管壁温度和凝结/湿润证据，或单独做有界参数情景研究；目前保持禁用。
- `state_field: crop_biomass_kg_m2` — **literature_prior_only_AGC_state_unobserved**; GreenLight 文献初始化只能作为先验，不是 AGC 生物量观测；公开 AGC 数据没有直接给出该状态。 下一步证据：需要独立作物生物量/LAI 测量；否则显式保留宽先验及其不确定性。
- `state_field: root_zone_water_mass_kg_m2` — **initial_inventory_unobserved_scenario_value_only**; 配置虽有数值，但初始化仍标记为未知；灌溉累计量不能反推出初始基质含水量。 下一步证据：需要初始基质含水率、根区体积/容重；否则只能采用显式有界情景及不确定性。

### surface_film_candidate

- `geometry_parameter: canopy_area_m2` — **measurement_or_observed_crop_state_required**; 官方资料可支持 29.7432 m² 栽培桌参考面积，但动态叶面积需 LAI 或直接叶面积证据。 下一步证据：补充 AGC 叶面积/LAI 记录，或明确标注作物状态初始化先验；不能用桌面面积代替动态冠层面积。
- `geometry_parameter: cover_area_m2` — **drawing_prior_only_not_documented_fact**; 官方几何审计没有覆盖层尺寸；按屋顶图比例推算最多只能形成明确标注的先验范围。 下一步证据：需要带尺寸的玻璃/屋顶图纸或现场测绘；否则仅保留不确定区间和候选状态。
- `geometry_parameter: pipe_heat_transfer_area_m2` — **equipment_record_required_or_effective_UA_reparameterization**; 官方资料没有给出管道数量、直径或长度；换热面积与传热系数相互混杂。 下一步证据：需要供热管路图/设备清单和管侧温度，或改用可辨识的等效 UA；不能只凭热需求反推面积。
- `geometry_parameter: screen_effective_area_m2` — **plan_area_scenario_only_effective_area_unobserved**; 96 m² 温室平面占地有文档依据，但不等同于幕布有效面积、搭接或缝隙导通。 下一步证据：需要幕布布局及搭接/间隙尺寸；任何按占地面积代入的值都只能作为具名情景先验。
- `geometry_parameter: vent_effective_area_m2` — **technical_geometry_and_flow_test_required**; 官方资料缺少开口尺寸/自由面积和流量系数；仅有开度百分比不能确定通风量。 下一步证据：需要屋顶/侧窗尺寸、开度角映射、防虫网压降，最好再有示踪或 airflow 测量辨识。
- `model_parameter: flux_composition.components[2].candidate_hydronic_pipe:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — **disabled_local_candidate_without_supported_prior**; 本地线性管道凝结系数没有对应的上游系数依据，也无法由已发布 AGC 输出辨识。 下一步证据：需要管壁温度和凝结/湿润证据，或单独做有界参数情景研究；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_condensation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; AGC 观测和固定版本参考项目均未提供可直接移植的本地饱和差传质系数。 下一步证据：需要表面温度与凝结量观测，再做留出辨识；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_film_evaporation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; 已发布 AGC 通道无法识别冠层/地面液膜蒸发；仅靠空气或幕间湿度不能将其分离。 下一步证据：需要表面湿润/液膜库存及表面温度观测；否则只能进行有界敏感性情景分析。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_condensation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; AGC 观测和固定版本参考项目均未提供可直接移植的本地饱和差传质系数。 下一步证据：需要表面温度与凝结量观测，再做留出辨识；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_film_evaporation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; 已发布 AGC 通道无法识别冠层/地面液膜蒸发；仅靠空气或幕间湿度不能将其分离。 下一步证据：需要表面湿润/液膜库存及表面温度观测；否则只能进行有界敏感性情景分析。
- `model_parameter: model_parameters.hydronic_parameters:agc.v2.hydronic_pipe.pipe_condensation_transfer_kg_m2_pipe_s_per_wratio` — **disabled_local_candidate_without_supported_prior**; 本地线性管道凝结系数没有对应的上游系数依据，也无法由已发布 AGC 输出辨识。 下一步证据：需要管壁温度和凝结/湿润证据，或单独做有界参数情景研究；目前保持禁用。
- `state_field: crop_biomass_kg_m2` — **literature_prior_only_AGC_state_unobserved**; GreenLight 文献初始化只能作为先验，不是 AGC 生物量观测；公开 AGC 数据没有直接给出该状态。 下一步证据：需要独立作物生物量/LAI 测量；否则显式保留宽先验及其不确定性。
- `state_field: root_zone_water_mass_kg_m2` — **initial_inventory_unobserved_scenario_value_only**; 配置虽有数值，但初始化仍标记为未知；灌溉累计量不能反推出初始基质含水量。 下一步证据：需要初始基质含水率、根区体积/容重；否则只能采用显式有界情景及不确定性。

### pipe_condensation_candidate

- `geometry_parameter: canopy_area_m2` — **measurement_or_observed_crop_state_required**; 官方资料可支持 29.7432 m² 栽培桌参考面积，但动态叶面积需 LAI 或直接叶面积证据。 下一步证据：补充 AGC 叶面积/LAI 记录，或明确标注作物状态初始化先验；不能用桌面面积代替动态冠层面积。
- `geometry_parameter: cover_area_m2` — **drawing_prior_only_not_documented_fact**; 官方几何审计没有覆盖层尺寸；按屋顶图比例推算最多只能形成明确标注的先验范围。 下一步证据：需要带尺寸的玻璃/屋顶图纸或现场测绘；否则仅保留不确定区间和候选状态。
- `geometry_parameter: pipe_heat_transfer_area_m2` — **equipment_record_required_or_effective_UA_reparameterization**; 官方资料没有给出管道数量、直径或长度；换热面积与传热系数相互混杂。 下一步证据：需要供热管路图/设备清单和管侧温度，或改用可辨识的等效 UA；不能只凭热需求反推面积。
- `geometry_parameter: screen_effective_area_m2` — **plan_area_scenario_only_effective_area_unobserved**; 96 m² 温室平面占地有文档依据，但不等同于幕布有效面积、搭接或缝隙导通。 下一步证据：需要幕布布局及搭接/间隙尺寸；任何按占地面积代入的值都只能作为具名情景先验。
- `geometry_parameter: vent_effective_area_m2` — **technical_geometry_and_flow_test_required**; 官方资料缺少开口尺寸/自由面积和流量系数；仅有开度百分比不能确定通风量。 下一步证据：需要屋顶/侧窗尺寸、开度角映射、防虫网压降，最好再有示踪或 airflow 测量辨识。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_condensation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; AGC 观测和固定版本参考项目均未提供可直接移植的本地饱和差传质系数。 下一步证据：需要表面温度与凝结量观测，再做留出辨识；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.canopy_film_evaporation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; 已发布 AGC 通道无法识别冠层/地面液膜蒸发；仅靠空气或幕间湿度不能将其分离。 下一步证据：需要表面湿润/液膜库存及表面温度观测；否则只能进行有界敏感性情景分析。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_condensation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; AGC 观测和固定版本参考项目均未提供可直接移植的本地饱和差传质系数。 下一步证据：需要表面温度与凝结量观测，再做留出辨识；目前保持禁用。
- `model_parameter: flux_composition.components[6].multinode_thermal:agc.v2.multinode.floor_film_evaporation_transfer_kg_m2_s_per_wratio` — **disabled_local_candidate_without_AGC_coefficient**; 已发布 AGC 通道无法识别冠层/地面液膜蒸发；仅靠空气或幕间湿度不能将其分离。 下一步证据：需要表面湿润/液膜库存及表面温度观测；否则只能进行有界敏感性情景分析。
- `state_field: crop_biomass_kg_m2` — **literature_prior_only_AGC_state_unobserved**; GreenLight 文献初始化只能作为先验，不是 AGC 生物量观测；公开 AGC 数据没有直接给出该状态。 下一步证据：需要独立作物生物量/LAI 测量；否则显式保留宽先验及其不确定性。
- `state_field: root_zone_water_mass_kg_m2` — **initial_inventory_unobserved_scenario_value_only**; 配置虽有数值，但初始化仍标记为未知；灌溉累计量不能反推出初始基质含水量。 下一步证据：需要初始基质含水率、根区体积/容重；否则只能采用显式有界情景及不确定性。

## 不适用项（不属于当前配置的物理通量/活动参数）

- `base_led`：`actuator_dynamics: agc_b7_free_run_pilot_rate_limited_actuators_v1`, `model_parameter: flux_composition.components[1].candidate_fogging_scenario:agc.v2.fogging.indoor_air_thermal_capacity_j_m2_k`, `sensor_model: agc_b7_free_run_pilot_sensor_scenario_v1`
- `irrigation_scenario`：`actuator_dynamics: agc_b7_free_run_pilot_rate_limited_actuators_v1`, `model_parameter: flux_composition.components[1].candidate_fogging_scenario:agc.v2.fogging.indoor_air_thermal_capacity_j_m2_k`, `sensor_model: agc_b7_free_run_pilot_sensor_scenario_v1`
- `fogging_scenario`：`actuator_dynamics: agc_b7_free_run_pilot_rate_limited_actuators_v1`, `model_parameter: flux_composition.components[1].candidate_fogging_scenario:agc.v2.fogging.indoor_air_thermal_capacity_j_m2_k`, `sensor_model: agc_b7_free_run_pilot_sensor_scenario_v1`
- `surface_film_candidate`：`actuator_dynamics: agc_b7_free_run_pilot_rate_limited_actuators_v1`, `model_parameter: flux_composition.components[1].candidate_fogging_scenario:agc.v2.fogging.indoor_air_thermal_capacity_j_m2_k`, `sensor_model: agc_b7_free_run_pilot_sensor_scenario_v1`
- `pipe_condensation_candidate`：`actuator_dynamics: agc_b7_free_run_pilot_rate_limited_actuators_v1`, `model_parameter: flux_composition.components[1].candidate_fogging_scenario:agc.v2.fogging.indoor_air_thermal_capacity_j_m2_k`, `sensor_model: agc_b7_free_run_pilot_sensor_scenario_v1`

审计只关闭配置元数据和状态所有权的可见性；未知几何、隐藏温度、管壁温度、凝结水量和情景参数仍保持其证据等级，不被补成现场测量。

机器结果：[agc_b0_b3_optional_candidate_runtime_closure_20261005_r6.json](../results/agc_b0_b3_optional_candidate_runtime_closure_20261005_r6.json)
