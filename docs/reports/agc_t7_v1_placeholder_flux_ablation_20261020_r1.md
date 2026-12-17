# T7 V1 占位参数机制消融（固定 60 个 T6 窗口）

V1 原配置未改动。消融配置是单因素/组合敏感性场景，不代表现场过程为零，也不是晋级模型。相同实测未来 forcing、5 秒内部步长、窗口起点观测初始化。

## 默认配置中仍在起作用的先验/占位项

灌溉流率=1e-05 kg m⁻² s⁻¹；根区初值=0.15（先验）；根区容量/有效深度=0.3 / 0.2 m；蒸腾系数=1.2e-10；光合 CO₂ scale=0.0006 ppm s⁻¹；LED 热分配=0.35；幕布保温折减=0.35。以上 registry 状态均为 placeholder/prior，不是 AGC 校准。

供热历史回放优先使用已登记为 MJ m⁻²/区间的实测能耗；管温代理仅在 meter 不可用时使用，两者不叠加。相反，V1 仍会将发布的灌溉时长乘以占位流率生成水质量，这只是旧版情景转换。

## 六团队 15/30/60/120 分钟结果

### 15min

| 情景 | T RMSE | RH RMSE | CO₂ RMSE | 完成窗 |
|---|---:|---:|---:|---:|
| M0_V1_baseline | 0.46597 | 3.6782 | 97.459 | 60/60 |
| M0_no_irrigation_duration_to_mass | 0.46597 | 3.6782 | 97.459 | 60/60 |
| M0_no_crop_transpiration_or_CO2_uptake | 0.46597 | 3.6911 | 96.402 | 60/60 |
| M0_no_LED_heat_partition | 0.46624 | 3.6776 | 97.458 | 60/60 |
| M0_no_screen_thermal_attenuation | 0.46598 | 3.6781 | 97.459 | 60/60 |
| M0_all_four_placeholder_effects_off | 0.46625 | 3.6903 | 96.401 | 60/60 |

### 30min

| 情景 | T RMSE | RH RMSE | CO₂ RMSE | 完成窗 |
|---|---:|---:|---:|---:|
| M0_V1_baseline | 0.73891 | 3.6893 | 122.15 | 60/60 |
| M0_no_irrigation_duration_to_mass | 0.73891 | 3.6893 | 122.15 | 60/60 |
| M0_no_crop_transpiration_or_CO2_uptake | 0.73891 | 3.7193 | 118.29 | 60/60 |
| M0_no_LED_heat_partition | 0.73981 | 3.6864 | 122.15 | 60/60 |
| M0_no_screen_thermal_attenuation | 0.73894 | 3.689 | 122.15 | 60/60 |
| M0_all_four_placeholder_effects_off | 0.73983 | 3.716 | 118.28 | 60/60 |

### 60min

| 情景 | T RMSE | RH RMSE | CO₂ RMSE | 完成窗 |
|---|---:|---:|---:|---:|
| M0_V1_baseline | 1.185 | 4.726 | 149.44 | 60/60 |
| M0_no_irrigation_duration_to_mass | 1.185 | 4.726 | 149.44 | 60/60 |
| M0_no_crop_transpiration_or_CO2_uptake | 1.185 | 4.7876 | 147.67 | 60/60 |
| M0_no_LED_heat_partition | 1.1875 | 4.7189 | 149.44 | 60/60 |
| M0_no_screen_thermal_attenuation | 1.1851 | 4.7254 | 149.44 | 60/60 |
| M0_all_four_placeholder_effects_off | 1.1876 | 4.7794 | 147.66 | 60/60 |

### 120min

| 情景 | T RMSE | RH RMSE | CO₂ RMSE | 完成窗 |
|---|---:|---:|---:|---:|
| M0_V1_baseline | 1.5478 | 6.0179 | 171.5 | 60/60 |
| M0_no_irrigation_duration_to_mass | 1.5478 | 6.018 | 171.5 | 60/60 |
| M0_no_crop_transpiration_or_CO2_uptake | 1.5478 | 6.1502 | 189.3 | 60/60 |
| M0_no_LED_heat_partition | 1.5505 | 5.9986 | 171.49 | 60/60 |
| M0_no_screen_thermal_attenuation | 1.548 | 6.0163 | 171.49 | 60/60 |
| M0_all_four_placeholder_effects_off | 1.5506 | 6.1276 | 189.29 | 60/60 |

## 解释限制

- V1 historical results remain the frozen baseline even though some active submodels use placeholder parameters; they must be described as conditional scenario propagation, not as a purely data-identified model.
- The published irrigation duration is not metered water mass. Setting max_flow to zero is an ablation of the legacy duration-to-mass assumption, not a claim of zero field irrigation.
- Heating energy and pipe temperature are alternative heat-input boundaries in this comparison: the existing V1 replay prefers the documented per-area interval energy; the pipe-temperature transfer is used only as fallback/candidate, never simultaneously.
- No candidate is promoted based on a better RMSE; inspect cross-output tradeoffs, coverage, and consistency with the semantic/physical boundary before any recommendation.

逐窗口差值及哈希：`agc_t7_v1_placeholder_flux_ablation_20261020_r1.json`。
