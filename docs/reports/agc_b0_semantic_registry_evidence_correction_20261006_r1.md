# B0 字段语义证据修订 r1

本报告只修订语义类别证据，不改 `schema_map.json`、数据、物理方程或运行时默认值。
旧结果保持不变；新机器可读注册表为 `agc_b0_published_semantic_registry_20261006_r3.json`。
修订后 83 个字段均有类别；这不表示全部字段的时间、面积、权限或计量粒度均已解决。

| 字段 | 修订类别 | 证据结论 | 仍未解决 |
|---|---|---|---|
| `dwarf_tomato/harvest_date` | `setpoint` | 20240614_2 Table 5 names Harvest day as a setpoint and says algorithms shall write it via LetsGrow API; the document also specifies day-number semantics and next-working-day execution constraints. | published workbook crosswalk places this field in the measurements workbook, so exported-value role versus command-log role needs source-system clarification；row-level available time and staff execution time are not present in the published CSV |
| `dwarf_tomato/plant_density` | `setpoint` | 20240614_2 Table 5 names Plant density as a setpoint and says algorithms shall write it via LetsGrow API; units are shown as pots/m² in that document, while channel_info.json says plant/m². | published workbook crosswalk places this field in the measurements workbook；pots/m² versus plant/m² must remain an explicit unit/denominator mismatch; do not silently equate pots and plants；published values do not establish when a requested density change was physically executed |
| `energy/co2_dosage` | `metered_interval` | B2 audit matches all 129,440 non-reset adjacent pairs across six manifest-matched exports to cumulative CO₂ dosing-minute increments × the official 0.000125 kg/m²/min fixed-rate identity; this verifies the published derivation, not independent valve calibration. | counter reset source/time alignment and exact interval endpoint convention remain unresolved；independent AGC/Priva valve mass-flow calibration is unavailable |
| `energy/electricity_use.lighting` | `measurement` | channel_info.json identifies Electricity Use as a measurement in kWh, and the official workbook crosswalk finds it in the measurements workbook for all six teams. | interval versus cumulative meter grain is not established by the field metadata or workbook membership; value-pattern inspection is not decisive；the channel unit is kWh but its exact interval boundary and availability time are unknown |
| `energy/energy_use.heating` | `metered_interval` | The existing heating-energy semantics audit verifies across all six teams that the published value equals the pipe-rail formula at each five-minute row within 1e-10 MJ/m²; the identity supports per-greenhouse-area interval energy, not a causal actuator-response claim. | published channel metadata says MJ while the verified formula implies MJ/m²; preserve this dimensional discrepancy in derived use；the formula identity does not independently calibrate delivered heat or prove setpoint-to-energy causality |

## 解释边界

- `harvest_date` 与 `plant_density`：20240614_2 技术文档 Table 5 明确称为算法经 LetsGrow API 写入的作物 setpoint；发布 CSV 被测量工作簿收录这一点保留为导出语义疑问。`plant_density` 的文档单位是 pots/m²，而 channel metadata 为 plant/m²，不能擅自统一。
- `energy/co2_dosage`：区间身份来自六队累计分钟差值与官方固定剂量率的恒等关系；复位对齐、区间端点和独立阀流量校准仍开放。
- `energy/energy_use.heating`：逐行公式吻合支持五分钟区间、每温室面积能量；原字段 metadata 单位仍记为 MJ，面积维度只在公式证据中说明，不据此重写源单位。
- `energy/electricity_use.lighting`：只确认 measurement；即使六队序列呈现非单调变化，也不足以单独证明区间或累计语义。
- 所有字段的记录级可用时间、控制器读取时间仍未知；本次分类不能证明 setpoint→执行器的实际因果延迟。

模型状态维持 `experimental`，晋级状态维持 `hold`；运行时采用数为 0。
