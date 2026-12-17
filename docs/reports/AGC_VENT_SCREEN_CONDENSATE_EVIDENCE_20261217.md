# AGC 换气、幕间微气候与屋面凝水：独立观测审计

**结论：在核过的三批公开 AGC 文件里，没找到独立的外气交换量、可定位的幕上下成对温湿度，或独立屋面冷凝排水量。** 有的是窗/幕执行位置、作物区温湿度、部分额外气候和作物传感器。缺这些分项真值并不表示物理过程不存在，也不能由湿度误差反推出是哪一支错了。此结论限于公开导出、元数据和已核技术资料，不声称站方没有其它内部数据。

| 批次 / 原始文件 | 确认有 | 不能当作 |
|---|---|---|
| **AGC3 2022 夏**：[4TU v1](https://doi.org/10.4121/21960932.v1)，六队 `GreenhouseClimate.xlsx / GreenhouseControls.xlsx / GreenhouseCrop.xlsx`、公用 `Weather.xlsx`、夏季 `ReadMe.docx`；[论文§2、Tables A1/A2](https://www.mdpi.com/1424-8220/23/6/2929) | 实际控制反馈 `VentLee/VentWind`、`EnScr/BlckScr` 是位置 **%**；`Tair/Rhair` 是棚中央冠层上方、幕下的吸气箱；`Tair_sigrow/Rhair_sigrow` 是额外作物区微气候观测，未见幕上定位（同装置 PAR 说明为略高于作物）。室外 `Windsp/Winddir/RhOut/AbsHumOut/Pyrgeo` 是天气边界。六队气候有 75,174 个时间戳行（未清洗）；Sigrow T/RH 每队约9,408–11,437条。 | 位置不是 m³/(m²·h)、ACH 或实测窗角；论文中的0.3m²/m²是最大**开口面积比**，不是流量。Ridder 字段 `Netrad_ridder/Transp_ridder/Tleaf_ridder` 的字典直接标为 **soft sensor estimates**。NFT 水槽是根系循环供水，不是屋顶凝水；公开表无灌溉全流量、凝水或实际雾流量。论文 A1列累计 CO₂ 分钟，但夏公开原工作簿只有 `CO2reg`（表头 1=on、2=off；README 简写不同），没有可用分钟计数、供碳质量或室外 CO₂。 |
| **AGC4 2023 预试验**：[4TU v1](https://doi.org/10.4121/e1ee9de9-6ce9-4502-a37c-34b5b1372bed.v1)，官方 `Timeseries.zip` 的3个工作簿，气候原件只有 `weather_climate`、`Info` | 园内 `t_air/rh/co2`，`vent_lee/vent_wind`、`scr_enrg/scr_blck` 的位置 **%**，室外有实测 `co2out`（8,998个不同值）和 `pyrgeo`，四个 PAR 是四个光处理，不是四个气候或竖向层。原包和本机共有 18,705 个完整可比时刻。 | 本机追加的 `Sheet1/Sheet2` 不属官方气候文件。实际 Excel 公式 `Sheet1!E2=F2+1`（`t_air 1=t_air+1`）、`N2=O2+4`（`t_rail 4=t_rail+4`）、`T2=N2-E2`、`U2=O2-F2`，并非传感器或上层测点。无室内气体投加状态/分钟、实际换气、双层 T/RH 或凝水。 |
| **AGC4 2024 正赛**：[4TU v1](https://doi.org/10.4121/fa102772-32db-4b30-bace-12f2016722ce.v1)，六队 CSV、实况/预报天气、`channel_info.json`；[论文§2.2–2.3、Tables A2–A4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12299141/) | `compartment/window_position_lee_side`、`...wind_side`、`compartment/screen_*/screen_position` 仅位置；`compartment/air_temperature`、`compartment/relative_humidity` 是冠层标准测点。参赛技术文档 `challenge documents/Greenhouse experiment technical document v20240628.pdf` 第14页明确每舱一只冠层高度吸气箱，幕上没有标准测量箱。Agrifusion CSV 另有 `air_temperature.microclimate/relative_humidity.microclimate`（各10,190有效同步值、73日；**未给幕上位置**）；Trigger 有 IR 叶温，但两列在20,889个重叠有效值中原始字符串全同，按一个可用信号，不能作两支独立重复。 | `compartment/water_drain/water_volume` 及 drain EC/pH 是滴灌台面排液，不是玻璃凝水。CSV 字典写 L/m²，论文 A3 写 L/10盆，换算应先澄清公开量口径。`weather/heat_emission` 是室外长波表，不是玻璃表面温度。可用 `compartment/co2_actuation_state` 与 `...co2_dosage_minutes_cumulative` 查停供，实况天气 CSV **无室外CO₂**。无实测单位换气、上层气候或凝水支路。 |

## 可用的独立旁证，并非AGC同舱

- [WUR GTB‑1436，2016 商业番茄双幕+VentilationJet](https://edepot.wur.nl/415178#page=24)，§3.3 Fig.19：**确实用独立凝水槽**累计 12/22–31 的屋面排水（水量量级约 0.8 L/m²/日，同期称量槽水吸收约1.2 L/m²/日）。§3.1 Figs.4、8、9 / §3.2 Figs.15、16 有幕上下气温、露点或绝对湿度，以及窗、幕与部分排水。其约0.4 L/m²/日由差额估外排，不是独立实测风量；雨天可能混入，玻璃表面温度估算，不能整段直接拿来定AGC系数。[其它商业种植](https://edepot.wur.nl/143358#page=17)用四只测量箱验证幕关闭时幕上更冷、**RH可更高而绝对湿度更低**。
- [WUR Tsafaras et al. 2022 §2.3.2–3](https://edepot.wur.nl/574800#page=4) 在利雅得密闭实验棚，空舱时做 CO₂ 示踪衰减，并独立记录冷却系统回收水；有作物期开窗换气仍用模型，不等于直接测量屋窗流量或被动玻璃凝水。[Fernández & Bailey 1992](https://doi.org/10.1016/0168-1923(92)90063-A) 用 N₂O 示踪直接测多跨玻璃温室漏风及开窗换气，热平衡法在低换气下反推不可靠。[WUR 418938](https://edepot.wur.nl/418938) 用风量仪实测主动 VentilationJet 支路与幕缝，不是整棚自然 ACH。非 AGC 只可作方法或量纲锚点。
- 一个容易混淆的公开对照：[Sourisseau et al. 法国番茄数据](https://doi.org/10.1371/journal.pone.0340619) 含公开真实气候，但 §4.4/Fig.13 的凝水与通风排湿份额是**模拟输出**，不是流量/水量真值。Kassim 网页的稳态通风和凝水也属于模型输出。

## 现有强度与最小判别试验

现有代理可做**联合趋势验收**：2024 正赛干夜、两窗全关、幕稳定、补灯停、CO₂ 阀状态与累计分钟都确认停供，有98个互不重叠1h舱窗（35日），75个起点≥520ppm；双幕均近全开仅3窗/同一队。分析另假定外气背景区间，这能约束带幕综合稀释，不能测出裸棚漏风。2023 预试验 29个同类暗闭小时缺阀状态，且无一具有“起点超过实测室外≥80ppm、整小时≥20ppm”的梯度；筛出可比开窗动作3次、关幕6次，不能辨独立流。AGC3夏严格四非参考组滚动56点仅16暗点，暗时窗≤2%仅4，且已做气象时标校正，不能把交互样本累加成独立夜晚。

若以后有获准的现场试验，先做**固定幕位的窗开度阶跃**和**固定窗位的幕开度阶跃**，同钟记录：

1. 在冠层、各层幕之间与最上幕之上设经同点校验的吸气 T/RH，和室外、相邻舱 CO₂/气象；记录实际窗角、幕间缝、门/风机状态。
2. 独立外气/室间交换用站方合规空舱示踪或经校准面风速/风量积分约束；有作物和供碳时，读实际流量/明确停供、冠层源项，不把 CO₂ 或 AH 一条曲线直接当风量。不同流路分别核，室内循环扇不等于外气换气。
3. 直接测内表面玻璃温度、幕布温度、湿膜状态；凝水槽称重或定量翻斗与台面排液/屋外雨水分流，记录滞后和再蒸发。另用称量槽独立约束蒸腾；可核对 `水汽储量变化 = 蒸腾 + 雾化 - 外排 - 净凝结`，幕间交换在上下舱收支中异号抵消。只要上层仍未测、净冷凝未测，用冠层 T/RH 最多拟合几个通量的合计。
4. 从窗（闭/固定小开）×幕（开/闭）四格的重复交叉设计开始，建议每格至少5个独立夜段，覆盖低风/有风，另保留至少一份不同天气或另一舱验证。样本数是辨识试验起步，不是功效保证；先凭首批信号幅度/不确定度调整。原始1分钟或更高频并统一时间，再与 AGC 5分钟对齐；不要把整夜数十个5分钟点当数十个独立样本。

未改生产，无外联。样本复查见 `AGC4_CO2_STOPPED_DOSE_20261217.json`、`AGC4_PRETRIAL_TRANSITIONS_20261217.json` 和 `AGC_VENLO_ACTIVE_GEOMETRY_CANDIDATE_20261217.json`。

