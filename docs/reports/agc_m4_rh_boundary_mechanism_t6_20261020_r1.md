# M4 顶部空气 RH 边界失败机理核对（T6）

仅复核 1 秒定向审计中仍失败的窗口，并与同窗 5 秒失败诊断配对。没有重跑、改参数、改边界或放宽失败规则。模型仍为 `experimental / hold`。

| 窗口 | 步长 | 失败时刻 | RH | 超过 105% | T变化 | 净水汽通量 |
|---|---:|---|---:|---:|---:|---:|
| reference 2024-10-05T00:00:00+00:00 | 5s | 2024-10-05T00:45:00+00:00 | 105.013111% | 0.013111 pp | -0.00348511 °C | -6.39165e-08 kg m⁻² s⁻¹ |
| reference 2024-10-05T00:00:00+00:00 | 1s | 2024-10-05T00:45:00+00:00 | 105.000656% | 0.000656 pp | -0.000690202 °C | -6.59601e-08 kg m⁻² s⁻¹ |
| reference 2024-11-05T00:00:00+00:00 | 5s | 2024-11-05T00:50:00+00:00 | 105.007281% | 0.007281 pp | -0.00476106 °C | -2.17277e-08 kg m⁻² s⁻¹ |
| reference 2024-11-05T00:00:00+00:00 | 1s | 2024-11-05T00:50:00+00:00 | 105.000877% | 0.000877 pp | -0.000939514 °C | -2.40525e-08 kg m⁻² s⁻¹ |

## 解释边界

- Both 1-second failures are close to the configured 105% top-air RH boundary; report the overshoot in percentage points, not as a large instability.
- Both diagnostics show a small negative net water flux while top-air temperature also decreases. Moisture removal and reduced saturation humidity act in competing directions for RH.
- The same windows also failed at 5 seconds. The 1-second failures therefore are not explained solely by a coarse internal step; this audit does not establish whether the boundary crossing is physical, parameter-driven, or a model-structure error.
- No RH limit, state, flux, model parameter, or original result was changed. Do not classify these windows as completed or silently clip supersaturation.

机器结果：`agc_m4_rh_boundary_mechanism_t6_20261020_r1.json`。
