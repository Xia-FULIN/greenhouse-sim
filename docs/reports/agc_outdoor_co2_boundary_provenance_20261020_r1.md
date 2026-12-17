# AGC 室外 CO₂边界来源显式化（r1）

日期：2026-10-20  
状态：来源/诊断契约修正；数值边界不变，模型仍 `experimental / hold`。

## 事实与问题

当前 AGC `weather.csv` 不含室外 CO₂列，字段元数据中也没有对应室外 CO₂测量通道。`load_weather_csv` 原先省略该字段，由 `Disturbance.outdoor_co2_ppm=420.0` 默认值静默生效；M0 CO₂通风交换使用该值计算边界浓度差。此前冻结窗口敏感性审计表明，把该边界作 ±50 ppm 分析者扰动时，120分钟 CO₂ pooled RMSE 从 171.495 ppm 分别变化至199.045 ppm（370 ppm）及149.973 ppm（470 ppm）。±50 ppm仅为压力扰动，不是环境实测范围。

## 实施

- `Disturbance` 新增 `outdoor_co2_provenance`，默认标记为 `unspecified_scenario_or_software_default`。
- AGC 天气适配器显式传入 420 ppm，并标记 `fixed_420ppm_scenario; outdoor_CO2_channel_absent_from_AGC_weather`。
- 命令驱动与观测输出回放的诊断同时输出 `outdoor_co2_boundary_ppm` 和 `outdoor_co2_boundary_provenance`。
- 数值方程和420 ppm默认值不变；来源标签不参与状态计算。

## 验收

适配器测试确认 AGC 天气记录输出固定场景值与来源标签；命令驱动/观测回放测试确认诊断含边界来源；额外回归测试确认在数值浓度完全相同的情况下，仅改变 provenance 标签不会改变 `next_state` 或 `FluxBundle`。聚焦测试43项通过，`git diff --check`通过。

该改动只解决“边界从哪里来、是否实测”的软件可审计性，不估计真实室外 CO₂，不证明 CO₂预测能力，也不把420 ppm升级为AGC观测。对真实室外边界未知的用途，必须继续用显式情景表达并报告其预测敏感性。
