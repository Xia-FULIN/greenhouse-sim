# T6 多节点失败窗口 1 秒步长复核 r1

仅重跑 5 秒当前源码 T6 中全部 5 个 M4 失败窗口；数据、模型参数、初始化、动作回放、天气和窗口不变，只将内部步长从 5 秒设为 1 秒。无重试参数、裁剪或重拟合。

这属于已检查内部窗口的数值诊断，不能作为 holdout/独立验证。逐窗结果和失败诊断见机器文件。

| 窗口 | 5 秒状态/积分窗数 | 1 秒状态/积分窗数 | 1 秒失败边界/RH/温度变化 |
|---|---|---|---|
| ideas|2024-09-05T12:00:00+00:00 | failed_or_partial / 9 | completed / 24 | — / — / — |
| mugrow|2024-09-05T12:00:00+00:00 | failed_or_partial / 8 | completed / 24 | — / — / — |
| reference|2024-10-05T00:00:00+00:00 | failed_or_partial / 9 | failed_or_partial / 9 | relative_humidity / 105.00065553021463 / -0.0006902017333612065 |
| reference|2024-11-05T00:00:00+00:00 | failed_or_partial / 10 | failed_or_partial / 10 | relative_humidity / 105.00087686987614 / -0.0009395142691541736 |
| trigger|2024-09-05T12:00:00+00:00 | failed_or_partial / 8 | completed / 24 | — / — / — |

## 结论边界

- This is a numerical step-size diagnostic on five previously inspected, failed internal windows, not a holdout or model validation.
- If the rapid-cooling cases stop failing at 1 s, that supports an explicit-Euler stiffness contribution under the analyst airflow geometry; it does not validate that geometry or hidden top-air state.
- If the near-isothermal 105% RH cases persist, that is consistent with an initialization/moisture-boundary mismatch but does not identify its physical cause.
- Do not promote a mechanism, change condensation coefficients, clip RH, or tune per window based on this diagnostic.

候选继续 `experimental / hold`；B8 的隐藏状态观测与独立预测门槛不因该诊断关闭。
