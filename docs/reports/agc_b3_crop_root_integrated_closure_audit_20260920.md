# B3 作物—根区综合闭合候选审计

该审计只验证 V2 候选结构在一个固定 AGC 区间内是否通过同一中央求解器闭合，不构成 AGC 校准或预测验证。

- 场景：mugrow，连续区间索引 2397，灌溉候选脉冲 30 s。
- 子步数：300；通量记录数：19800。
- 灌溉剂量：0.0012 kg m⁻²。
- 蒸腾路径剂量：0.000476304415904 kg m⁻²。
- 最大水量残差：4.155e-17。
- 最大 CO₂ 残差：5.019e-19。
- 最大作物/碳残差：1.813e-12。
- 最大热量残差：1.166e-09。

## 结构检查

- `irrigation_to_root_zone_path_present`: `True`
- `root_zone_to_indoor_air_transpiration_path_present`: `True`
- `crop_process_or_growth_residual_present`: `True`
- `water_residual_below_1e-10`: `True`
- `co2_residual_below_1e-10`: `True`
- `crop_and_co2_residual_below_1e-10`: `True`
- `heat_residual_below_1e-6`: `True`
- `flux_ownership_complete`: `True`
- `status_remains_experimental_hold`: `True`

## 证据边界

本结果证明的是候选通量和库存账本在该情景下的结构闭合；根区水分、蒸腾、作物参数和产量仍缺乏足够 AGC 观测，模型继续保持 `experimental / hold`。
