# M4 5 秒失败窗口的 1 秒配对步长诊断（T6）

仅针对主比较中 M4 失败的五个窗口；1 秒结果不与主比较的 5 秒结果混合。模型仍为 `experimental / hold`。

| 隔间/起始 UTC | M4 5s 状态 | M4 1s 状态/区间数 | M4 1s 温度/RH/CO₂ RMSE |
|---|---|---:|---|
| ideas 2024-09-05T12:00:00+00:00 | failed_or_partial | completed / 24 | NA, NA, NA |
| mugrow 2024-09-05T12:00:00+00:00 | failed_or_partial | completed / 24 | NA, NA, NA |
| reference 2024-10-05T00:00:00+00:00 | failed_or_partial | failed_or_partial / 9 | NA, NA, NA |
| reference 2024-11-05T00:00:00+00:00 | failed_or_partial | failed_or_partial / 10 | NA, NA, NA |
| trigger 2024-09-05T12:00:00+00:00 | failed_or_partial | completed / 24 | NA, NA, NA |

## 同一窗口的 1 秒全模型配对结果

### ideas — 2024-09-05T12:00:00+00:00
- M0: completed, RMSE T/RH/CO₂ = 1.083, 2.479, 10.07
- M1: completed, RMSE T/RH/CO₂ = 1.089, 4.18, 8.708
- M2: completed, RMSE T/RH/CO₂ = 1.083, 2.478, 10.07
- M3: completed, RMSE T/RH/CO₂ = 1.089, 4.179, 8.708
- M4: completed, RMSE T/RH/CO₂ = NA, NA, NA

### mugrow — 2024-09-05T12:00:00+00:00
- M0: completed, RMSE T/RH/CO₂ = 2.622, 8.663, 25.15
- M1: completed, RMSE T/RH/CO₂ = 2.632, 6.732, 24.03
- M2: completed, RMSE T/RH/CO₂ = 2.623, 8.665, 25.15
- M3: completed, RMSE T/RH/CO₂ = 2.632, 6.733, 24.03
- M4: completed, RMSE T/RH/CO₂ = NA, NA, NA

### reference — 2024-10-05T00:00:00+00:00
- M0: completed, RMSE T/RH/CO₂ = 0.4332, 0.7849, 59.43
- M1: completed, RMSE T/RH/CO₂ = 0.433, 3.024, 46.2
- M2: completed, RMSE T/RH/CO₂ = 0.4323, 0.7798, 59.43
- M3: completed, RMSE T/RH/CO₂ = 0.4321, 3.018, 46.2
- M4: failed_or_partial, RMSE T/RH/CO₂ = NA, NA, NA
- M4 1s failure: StateBoundaryError — proposed air state exceeds the configured relative-humidity boundary at 'top_air'

### reference — 2024-11-05T00:00:00+00:00
- M0: completed, RMSE T/RH/CO₂ = 0.1539, 0.6587, 125.1
- M1: completed, RMSE T/RH/CO₂ = 0.1539, 2.481, 150.9
- M2: completed, RMSE T/RH/CO₂ = 0.153, 0.6581, 125.1
- M3: completed, RMSE T/RH/CO₂ = 0.1531, 2.474, 150.9
- M4: failed_or_partial, RMSE T/RH/CO₂ = NA, NA, NA
- M4 1s failure: StateBoundaryError — proposed air state exceeds the configured relative-humidity boundary at 'top_air'

### trigger — 2024-09-05T12:00:00+00:00
- M0: completed, RMSE T/RH/CO₂ = 2.815, 11.68, 19.67
- M1: completed, RMSE T/RH/CO₂ = 2.82, 8.258, 20.63
- M2: completed, RMSE T/RH/CO₂ = 2.816, 11.68, 19.67
- M3: completed, RMSE T/RH/CO₂ = 2.821, 8.261, 20.63
- M4: completed, RMSE T/RH/CO₂ = NA, NA, NA

该结果只说明这些 M4 状态边界失败是否对内部步长敏感；不能替代其余 55 窗的 1 秒评价，也不构成独立验证。

机器结果：`agc_m4_boundary_failures_timestep_t6_20261020_r1.json`。
