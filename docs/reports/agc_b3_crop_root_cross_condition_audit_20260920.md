# B3 作物—根区跨条件闭合候选审计

在同一固定 AGC 区间分别运行无灌溉、灌溉脉冲和雾化候选情景。结果只证明结构闭合，不证明现场预测或参数辨识。

- `all_conditions_have_transpiration_path`: `True`
- `all_conditions_have_crop_residual`: `True`
- `all_conditions_water_residual_below_1e-10`: `True`
- `all_conditions_co2_residual_below_1e-10`: `True`
- `all_conditions_crop_residual_below_1e-10`: `True`
- `all_conditions_heat_residual_below_1e-6`: `True`
- `all_conditions_flux_ownership_complete`: `True`

模型状态保持 `experimental / hold`。
