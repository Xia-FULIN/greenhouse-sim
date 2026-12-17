# T7 PAR—户外辐射—LED—幕位：同刻覆盖与支持审计

分析粒度：one raw team CSV row timestamp; exact timestamp join to outdoor weather.csv; no interpolation or lag shifting。六队 CSV 哈希匹配 manifest：`True`；完整五变量同刻行：129,888。

## 同刻分组的 PAR 描述统计

下表是观测分组，不是因果效应。PAR 为 PPFD（μmol m⁻² s⁻¹），户外总辐射为 W m⁻²，两者不可直接相除当作幕布透射率。

| 分组 | 完整样本数 | PAR中位数 | PAR P90 | 最小—最大 |
|---|---:|---:|---:|---:|
| 户外辐射: low_le_5_W_m2 | 72,917 | 78 | 195 | 0–218 |
| 户外辐射: positive_5_to_50_W_m2 | 13,035 | 74 | 200 | 0–238 |
| 户外辐射: daylight_gt_50_W_m2 | 43,936 | 198 | 370 | 5–1487 |
| 热幕位置: open_le_10_pct | 59,884 | 143 | 312 | 0–1487 |
| 热幕位置: partial_10_to_90_pct | 33,195 | 121 | 249 | 0–1394 |
| 热幕位置: closed_ge_90_pct | 36,809 | 148 | 196 | 0–1053 |

### 高户外辐射且实测 LED 关闭：开幕 vs 闭幕

| 热幕组 | 样本数 | PAR中位数 | PAR P90 |
|---|---:|---:|---:|
| energy_screen_open | 21,615 | 167 | 350 |
| energy_screen_closed | 2,583 | 97 | 278 |

低辐射（≤5 W m⁻²）且 LED 关闭的行数：34,248；PAR中位数：0。

## 各团队覆盖和同刻连接

| 团队 | 原始行 | PAR/LED/两幕位与天气完整行 | 完整率 | exact-weather 未匹配 |
|---|---:|---:|---:|---:|
| tomatonuts | 22,909 | 22,896 | 99.94% | 13 |
| mugrow | 20,029 | 20,016 | 99.94% | 13 |
| agrifusion | 22,621 | 22,608 | 99.94% | 13 |
| reference | 21,181 | 21,168 | 99.94% | 13 |
| ideas | 20,317 | 20,304 | 99.94% | 13 |
| trigger | 22,909 | 22,896 | 99.94% | 13 |

## 关键限制

- PAR is a compartment sensor PPFD measurement according to local channel_info.json; sensor position, cosine response, shading and representativeness of canopy PAR are not established here.
- Outdoor global radiation is broadband W/m2 while PAR is photon flux in micromole m-2 s-1; their raw ratio is not screen transmittance without spectral and radiometric conversion.
- Same-timestamp join establishes dataset timestamp equality only; no row-level sample/available/controller-read times are available, so actual sensor latency is unresolved.
- Radiation/screen/LED group medians are observational and seasonally confounded; they are not isolated screen-action effects or parameter-identification results.
- The report supports availability/overlap decisions only. All optical parameters remain uncalibrated; candidates remain experimental/hold.

团队级分组计数、缺失时间戳、联合分箱与 SHA-256 见配套 JSON。未用外部参数拟合，也未修改 V1 默认。
