# T6 多节点顶部空气更新时间尺度诊断 r1

## 结果

把每个 5 秒失败时刻顶部空气的干空气库存除以其流向室内空气和室外空气的总外流，作为局部换气更新时间。前三个高换气窗在 5 秒积分下 `dt/τ > 2`，1 秒下低于 0.43，三窗均由失败变为完成；另两个低换气窗的 `dt/τ < 0.065`，1 秒仍在约105% RH边界失败。

| 窗口 | τ 秒 | dt/τ（5秒） | RH（5秒失败） | ΔT（5秒失败） | 1秒结果 |
|---|---:|---:|---:|---:|---|
| ideas|2024-09-05T12:00:00+00:00 | 2.490 | 2.008 | 107.348% | -21.191°C | completed (24 intervals) |
| mugrow|2024-09-05T12:00:00+00:00 | 2.365 | 2.114 | 117.581% | -26.393°C | completed (24 intervals) |
| reference|2024-10-05T00:00:00+00:00 | 86.516 | 0.058 | 105.013% | -0.003°C | failed_or_partial (9 intervals) |
| reference|2024-11-05T00:00:00+00:00 | 77.737 | 0.064 | 105.007% | -0.005°C | failed_or_partial (10 intervals) |
| trigger|2024-09-05T12:00:00+00:00 | 2.400 | 2.083 | 116.042% | -18.154°C | completed (24 intervals) |

## 解释

- The three high-turnover windows have dt/tau above 2 at 5 s and below 0.43 at 1 s; all three that failed with rapid cooling/RH over-limit at 5 s complete at 1 s. This pattern is consistent with an explicit-Euler stiffness/overshoot contribution under the analyst airflow and top-air-volume scenarios.
- The two low-turnover windows have dt/tau below 0.065 even at 5 s and still fail near 105% top-air RH at 1 s with near-zero temperature change and near-zero net water flux. Their boundary issue is not explained by the same high-flow Euler mechanism; initialization, phase-change or humidity-boundary mismatch remains unresolved.
- The turnover calculation uses candidate fluxes and analyst-scenario geometry, not measured AGC airflow. It is not evidence that these airflows or hidden top-air states are physically correct.
- Do not widen RH bounds, clip states, retune condensation, or promote M4. Keep M4 scenario-only/disabled by default; a more complex integrator is justified only as numerical robustness work, not as improved greenhouse truth.

这更像两类不同的问题：高换气窗有显式步长过大的数值刚性迹象；低换气窗则仍有顶部空气湿度/相变边界不匹配。由于流量和隐藏状态均为情景/先验，不据此作 AGC 物理验证。
