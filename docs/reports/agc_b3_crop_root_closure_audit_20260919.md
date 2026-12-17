# B3 作物—根区闭合审计（2026-09-19）

本报告只审计已有六团队候选回放中的结构守恒，不代表 AGC 作物校准、隐藏状态辨识或预测验证。

| 团队 | 回放 | 根区残差 kg/m² | 潜热配对残差 W/m² | 作物 CO₂ 残差 kg/m² | 总通量残差 |
|---|---|---:|---:|---:|---:|
| tomatonuts | completed | 0 | 0 | -2.71e-19 | 2.86e-09 |
| mugrow | completed | 1.18e-16 | 0 | 7.59e-19 | 2.98e-09 |
| agrifusion | completed | -8.92e-16 | 0 | -8.13e-20 | 2.92e-09 |
| reference | completed | -2.91e-16 | 0 | 6.78e-19 | 2.74e-09 |
| ideas | completed | -1.21e-16 | 0 | -6.51e-19 | 2.83e-09 |
| trigger | completed | 6.49e-16 | 0 | 6.78e-19 | 2.73e-09 |

结构闭合：`True`；失败项：`0`。

根区初始水量、LAI、碳池和隐藏节点仍是文献/分析者先验；灌溉、雾化和表面液水未纳入本回放，因此闭合不能解释真实湿度误差。模型继续保持 `experimental / hold`。

机器结果：[JSON](../results/agc_b3_crop_root_closure_audit_20260919.json)
