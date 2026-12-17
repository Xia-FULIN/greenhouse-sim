# AGC B0 官方文档—发布字段证据交叉表

本交叉表登记文档证据与发布字段之间的直接冲突、版本差异及较弱的组级/概念级对应；不裁决冲突、不补造字段映射。状态仍为 `experimental / hold`。

| 事项 | 字段 | 证据关系 | 未决点 |
|---|---|---|---|
| `relative_permittivity_unit_conflict` | `compartment/substrate/relative_permittivity`, `compartment/substrate/relative_permittivity.1`, `compartment/substrate/relative_permittivity.2` | `direct_unit_conflict_group_level_probe_join_unconfirmed` | Which CSV suffix corresponds to each physical probe?；Is the channel_info unit or Table 4 unit erroneous, or do they represent different quantities? |
| `substrate_temperature_group_concordance` | `compartment/substrate/substrate_temperature`, `compartment/substrate/substrate_temperature.1`, `compartment/substrate/substrate_temperature.2` | `group_level_name_unit_cadence_concordance_exact_probe_join_unconfirmed` | Do the three substrate temperature columns map one-to-one to the three documented soil probes and locations? |
| `drainage_volume_denominator_conflict` | `compartment/water_drain/water_volume` | `document_version_conflict_unresolved_metadata_matches_primary_wording_only` | Which denominator is operationally correct for each release/team export?；Does the field represent interval drainage or another aggregation? |
| `comparison_only_cumulative_irrigation_minutes` | 无匹配发布字段 | `comparison_document_only_no_matching_published_csv_or_workbook_field` | Was this channel omitted from the public dataset, renamed, or specific to a document revision? |
| `pot_area_derived_class_and_formula_context` | `dwarf_tomato/pot_area` | `derived_class_supported_formula_conceptually_corresponds_exact_field_lineage_open` | Is the published field exactly the documented reciprocal-density value and which team-input density is used? |
| `economics_calculation_fields` | `economics/co2_costs.per_m2`, `economics/co2_costs.per_pot`, `economics/fixed_costs.per_m2`, `economics/fixed_costs.per_pot`, `economics/heating_costs.per_m2`, `economics/heating_costs.per_pot`, `economics/lighting_costs.per_m2`, `economics/lighting_costs.per_pot` | `derived_class_supported_specific_period_denominator_and_field_formula_open` | What time period and normalization apply to each per-m2/per-pot export?；Are cost values cumulative, interval, or final totals? |
| `co2_dosage_mass_formula_context` | `energy/co2_dosage`, `compartment/co2_dosage_minutes_cumulative` | `conceptual_formula_support_exact_export_interval_and_capacity_join_unconfirmed` | Does energy/co2_dosage represent the document's mass result, and at what interval/reset boundary?；What dosing capacity and area normalization apply? |

## 解释边界

- `relative_permittivity` 是明确的元数据—文档单位冲突：两版 Table 4 写 dS/m，发布元数据写 percent；不得自行选边或仅凭列后缀认定探头位置。
- 排液分母冲突按文档版本分别保留；发布元数据与主版本措辞一致，不构成版本冲突已解决的证据。
- `calculation` 支持宽泛 `derived` 类别，但不自动提供具体公式、区间、归一化或运行时用途。CO2 公式、pot area 和成本条目只按证据强度标为概念对应。
- 对照文档出现而当前发布 CSV/官方工作簿字段并无匹配的累计灌溉分钟，仅能说当前发布字段集合未找到对应项，不能断言比赛现场没有该信号。
- 页面编号同时给出 PDF viewer page 与印刷页，避免两者差一造成引用歧义。

机器结果：`docs/results/agc_b0_document_evidence_crosswalk_20260929_v1.json`。
