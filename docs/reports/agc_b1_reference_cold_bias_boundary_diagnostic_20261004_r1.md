# B1 Reference 冷偏差与长波边界补充诊断（2026-10-04）

## 结论

Reference 队 2024-10-15 夜间的高 RH 残差主要随主空气温度冷偏差变化；将幕上空气体积在登记敏感性范围内改变，没有明显改变第 10 个区间的 RH 边界失败。当前多节点回放还记录了官方 `heat_emission` 通道，但其长波边界仍使用固定的 `T_outdoor - 8 °C` 天空温度假设。该假设与 Pyrgeometer 观测之间存在可量化差异，值得列为下一项边界敏感性工作，但不能据此断定玻璃边界方程错误。

全程维持 `model_status=experimental`、`promotion_status=hold`。本报告是诊断，不是参数校准、状态辨识或预测验收。

## 证据和推断分层

### 直接核验的项目事实

- 主官方文件 `Greenhouse experiment technical document v20240614_2.pdf` 第 16 页设备表列出 `Heat emission`，传感器为 pyrgeometer，单位 W/m²、采样周期 5 min。2024-06-28 对照版有同名通道和相同单位/周期。两份表格均未定义符号方向、敏感面朝向、传感器温度修正，亦未给出传感器到玻璃净辐射的换算。
- 本地 `schema.py` 将该通道暂释为有符号室外净长波热通量，并约定负值代表向天空净发射；这是仓库语义解释，不是上述官方表格提供的完整计量定义。
- `run_v2_agc_multinode_airflow_replay.py` 将测得的 `heat_emission_w_m2` 放入天气/诊断记录，但用于当前多节点长波辐射的 `sky_temperature_c` 仍由室外温度加固定 `-8 °C` 场景偏移构造。`multinode_thermal.py` 的长波项读取该天空温度，而不是直接读取 Pyrgeometer 通道。
- GreenLight 的 `tTop` 能量平衡包含幕布、主空气、覆盖层和对外边界热流；Greenhouses Library 将顶部空气作为动态低热容量控制体，并在其建筑模型中按幕布配置拆分空气区。当前实现用固定节点拓扑、按幕位改变交换；结构差异本身不是错误证据。

### 对可观测残差的分解

在 Reference 首个失败窗口之前，主空气模拟温度为 14.9809 °C，观测为 17.4 °C，温度残差为 -2.4191 °C。模型含湿比为 0.0101920 kg/kg；按仓库使用的 Tetens 饱和压公式、101325 Pa，将观测 17.4 °C / 85.1% RH 换算出的含湿比为 0.0105578 kg/kg。

将模型温度/含湿比与观测温度/含湿比交叉替换，按两种替换顺序平均的 Shapley 分解得到 RH 残差 +10.8127 个百分点，其中温度项 +13.9552 pp，含湿比项 -3.1425 pp。即在该时点，冷偏差对 RH 残差的贡献被模型较低含湿量部分抵消。此为基于状态量和指定湿空气公式的诊断分解，不是因果归因。

### 隐藏顶部空气敏感性

Reference 2024-10-15 00:00 UTC 起始的 12 区间回放，仅改变幕上空气体积 0.2、0.4、0.5、0.8 m³/m²。四种情景都在 00:50 UTC、处理 10 个区间后遇到约 105% RH 的顶部空气边界拒绝；主空气温度残差约 -2.417 至 -2.420 °C，主空气 RH 残差约 +10.744 至 +10.897 pp。变化很小，说明在这组其他参数固定的试验中，顶部空气体积不是该失败的强敏感因子。

这里的 0.4 m³/m² 来自 GreenLight 荷兰参考几何高度差锚点，不是 AGC 实测几何，也不是统计置信区间。敏感性结果不能排除幕间交换、玻璃长波边界、凝结参数或隐藏状态初值等其他解释。

## Pyrgeometer 与天空温度的数量级诊断

按本地符号约定，Reference 2024-10-15 00:00–00:50 UTC 室外温度约 5.1–5.3 °C，`heat_emission` 约 -61 至 -64 W/m²。仅为数量级比较，假设该测量等于室外参考面相对理想黑体天空的净长波通量：

```text
q = σ (T_sky,eff^4 - T_out^4)
```

反推的有效天空温度约比室外低 13.4–14.1 °C。反之，将当前固定 `T_sky=T_out-8 °C` 代入同一理想黑体关系，得到约 -37.4 W/m²，较观测少约 23.5–26.6 W/m² 的向外净辐射。

这不是传感器到玻璃的物理换算：Pyrgeometer 视场、传感器自身温度和响应定义、屋顶玻璃温度/发射率、天空视因子及室内长波交换均未由当前记录充分确定。因此这一差值只能说明“固定 -8 °C 天空假设与理想化观测解释值得做敏感性检查”，不能直接把实测值当作玻璃通量，也不能据此替换边界模型。

## 推荐的下一步（不改变默认路径）

1. 增加一个独立的 `sky_boundary_candidate` 只读情景：比较固定 -8 °C、Pyrgeometer 理想化反推有效天空温度、以及显式不确定视因子/发射率范围；记录候选边界通量，不修改 V1。
2. 在相同 Reference 窗口先比较玻璃温度、top-air 温度、室内温度和 RH 的轨迹及失败时间；不按单个观测指标择优晋级。
3. 如要直接使用 Pyrgeometer，先从官方计量元数据或仪器手册核实符号、视场和温度补偿定义，并显式建模玻璃/天空视因子；否则只保留为边界先验。
4. 将该诊断与不同天气夜晚、其他团队、开/闭幕状态作重复验证，避免把一个短窗口的天气特征过拟合成普遍参数。

## 可复核文件

- 顶部空气体积敏感性：[`agc_b1_reference_top_air_volume_sensitivity_20261004_r1.md`](agc_b1_reference_top_air_volume_sensitivity_20261004_r1.md) 及同名 JSON。
- 原始全日边界失败审计：[`agc_b1_current_acceptance_audit_20261004_r1.md`](agc_b1_current_acceptance_audit_20261004_r1.md)。
- 官方技术文档：`challenge documents/Greenhouse experiment technical document v20240614_2.pdf` 与 `challenge documents/Greenhouse experiment technical document v20240628.pdf`（主文档的工作区副本哈希见机器审计记录）。
- 本报告对应的机器记录：[`agc_b1_reference_cold_bias_boundary_diagnostic_20261004_r1.json`](../results/agc_b1_reference_cold_bias_boundary_diagnostic_20261004_r1.json)。
