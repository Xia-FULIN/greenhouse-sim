# 仅用现有 AGC 数据的模型用途与复杂度裁决 r2

## 裁决

没有理由把隐藏玻璃、顶部空气、冠层或其它不可观测温度升为默认状态。当前源码、5 秒步长下的固定窗口内部回放显示：M2 聚合热储能情景几乎不改变三项输出误差；M1 当前固定通风几何情景的 RH 误差明显变差；M4 多节点集成分支存在顶部空气边界失败，并对步长敏感。因此继续保留 V1 默认兼容路径，候选只供明确先验的敏感性研究，状态仍 `experimental / hold`。

## 这次回放证明了什么

当前源码 r3 用 5 秒内部步长，完整重跑 60 个固定 team×时间窗。相同输入、窗口、参数和步长下，历史 T6 r1 的 300 个模型—窗口记录及汇总指标与当前运行逐项完全一致。源码运行签名更新后，数值可复现；这只恢复了当前源码下的内部回放证据，不把历史数据变成独立测试，也不证明模型因果结构正确。

全部 24 个 manifest 文件哈希匹配。评估仍使用实测未来天气和实测执行器输出，并只在窗口开始读取室内状态。

## 当前源码 r3：120 分钟条件回放

| 模型 | 完成窗/60 | 温度 RMSE °C | RH RMSE 百分点 | CO₂ RMSE ppm | 相对 M0 的 T/RH/CO₂ 比值 |
|---|---:|---:|---:|---:|---|
| M0 | 60/60 | 1.5478 | 6.0179 | 171.4950 | 1.00/1.00/1.00 |
| M1 | 60/60 | 1.5478 | 26.4847 | 183.8769 | 1.00/4.40/1.07 |
| M2 | 60/60 | 1.5479 | 6.0200 | 171.4958 | 1.00/1.00/1.00 |
| M3 | 60/60 | 1.5479 | 26.4876 | 183.8780 | 1.00/4.40/1.07 |
| M4 | 55/60 | 3.4089 | 17.8500 | 208.7352 | 2.20/2.97/1.22 |

M4 失败窗保留在覆盖率中；失败窗未贡献 RMSE，因此其数值误差不能与 60/60 覆盖模型直接等价排序。

## 停止增加复杂度的具体决定

- **shared-airflow M1：** At this fixed analyst geometry, 120-minute RH RMSE is 4.40x M0 and CO2 RMSE 1.07x, with virtually unchanged temperature. Do not tune on these assessment windows; retain as opt-in scenario and inspect mass/energy/moisture boundary assumptions before any more complexity.
- **lumped thermal-storage M2：** At this fixed profile-selected scenario, 120-minute changes versus M0 are negligible (temperature +0.00009 C, RH +0.0021 percentage points, CO2 +0.00075 ppm). Do not split this state or promote it absent a new predeclared useful-output/decision gain; this is not proof that thermal memory is absent.
- **combined M3：** Adds no useful joint gain at fixed settings; retain only for bounded sensitivity, with no joint refit on these windows.
- **integrated M4：** Current fine-step run completes 55/60 windows and coarse-step run 35/60; all retained failures are top_air StateBoundaryError. Keep research-only/disabled by default; diagnose positivity, initialization and coupled fluxes before any parameter retuning. Its multi-mechanism scope prevents attribution to thermal nodes alone.

M4 在当前源码 5 秒步长下完成 55/60，30 秒步长下完成 35/60；失败均发生在 `top_air` 的 `StateBoundaryError`。更细步长提高了覆盖，但没有消除问题，故不能靠单纯减小步长宣布模型稳定。

## 未关闭的目标清单

- 字段权限、未知时间和计量边界：继续按 P0/T1–T3 审计；本次未关闭全部字段级缺口。
- 执行器命令—回读—真实动态：B4/B5 独立 holdout 仍开放。
- 物理通量守恒与候选模块：只纳入当前 T6 所覆盖的条件回放；未替代完整单动作/守恒门槛。
- 隐藏状态可辨识性：无玻璃/顶部空气/冠层独立观测，仍仅为情景或禁用。
- 独立预测、跨隔间留出、联合预测门槛和决策收益：均未通过；B8 仍 `ready=false`。

详细逐窗、逐期限指标、失败类型和源哈希见机器结果。GreenLight/Greenhouses 继续仅作方程/端口参考，不将外部参数称作 AGC 校准值。
