# T5 残差工作模型假设与分块敏感性审计

描述性内部审计，不是正式平稳性/正态性检验，不验证高斯 VAR(1)，也不提供似然比区间。只使用现有 AGC 数据，模型仍为 `experimental / hold`。

## 窗口内分布与漂移摘要

表中为 12 个训练窗口的窗口级诊断范围（均值、波动、趋势单位见 JSON），短序列不据此作显著性判断。

| 模型 | 输出 | 前后半段均值移位(sd)范围 | 后/前半段sd比范围 | 窗内线性总趋势(sd)范围 | 偏度范围 | 超额峰度范围 |
|---|---|---:|---:|---:|---:|---:|
| V1 | temperature_c | -1.83…1.6 | 0.246…1.91 | -3.27…2.9 | -1.4…0.81 | -1.51…2.29 |
| V1 | relative_humidity_pct | -1.04…1.78 | 0.307…1.47 | -1.84…3.19 | -0.854…1.62 | -1.33…2.04 |
| V1 | co2_ppm | -0.121…1.83 | 0.249…2.02 | -0.236…3.15 | -2.16…0.587 | -1.45…4.89 |
| P1_lumped_structure | temperature_c | -1.83…1.61 | 0.246…1.9 | -3.27…2.91 | -1.41…0.811 | -1.51…2.28 |
| P1_lumped_structure | relative_humidity_pct | -1.05…1.78 | 0.298…1.47 | -1.86…3.19 | -0.873…1.62 | -1.33…2.06 |
| P1_lumped_structure | co2_ppm | -0.121…1.83 | 0.249…2.02 | -0.236…3.15 | -2.16…0.587 | -1.45…4.89 |

## 分块长度对工作似然的影响

| 连续块长 | V1 每转移工作对数似然 | P1 每转移工作对数似然 | P1−V1总工作对数似然 | P1−V1每转移差 |
|---:|---:|---:|---:|---:|
| 15.0 min | 1.49803 | 1.49804 | +0.001237 | +6.44e-06 |
| 30.0 min | 1.56654 | 1.56655 | +0.000724909 | +3.02e-06 |
| 60.0 min | 1.46212 | 1.46211 | -0.00192348 | -7.29e-06 |
| 120.0 min | 1.49108 | 1.49106 | -0.00382682 | -1.39e-05 |

分块改变条件转移数及边界重启位置，所以总似然绝对值不能跨块长直接比较。P1−V1 差值跨块长从正转负，且每转移差约为 10⁻⁵ 量级；工作似然对该细微差异的排序不稳健，不能据此区分两种物理结构。

## 限制与解释

- The conditional Gaussian VAR(1) working likelihood is assumption-sensitive if model ordering or per-transition scores change with block restart length; this audit does not turn it into a formal likelihood.
- Non-zero within-window trends, half-window shifts, changing variance, skew or heavy tails indicate residual structure the Gaussian VAR(1) does not explicitly model; sample size prevents a clean binary rejection/acceptance decision.
- Do not use likelihood-ratio cutoffs, confidence intervals, or posterior claims from these diagnostics. Keep physical complexity decisions tied to held-out multi-output behavior and the stated stopping rule.

逐窗口和矩阵细节：`agc_residual_work_model_audit_t5_20261020_r2.json`。
