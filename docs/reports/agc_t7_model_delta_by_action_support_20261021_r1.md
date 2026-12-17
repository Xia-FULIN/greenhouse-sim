# T7 冻结窗口模型差值与实测动作支持分层

本报告读取当前源码、来源绑定的 T6 单窗结果；按同一 120 分钟窗口中实测窗位、幕位、管温、灯位变化分层，不重跑模型、不调参。事件阈值只是输入变化筛查阈值，不是传感器精度或因果激励证明。

窗口数：60；T6 源结果 SHA-256：`16cf1d25a06bc27b351397db329e280174d4ca227126dd343024cb57bc6ff600`；六队 CSV 均匹配 manifest：`True`。

RMSE 差值为候选减基线，负值表示候选较低；平均值为窗口级差值的未加权算术平均，不是按转移数汇总的 pooled RMSE。以下为 M1共享通风、M2聚合结构、M4多节点组合与 M0 的分层比较。

## 当前决策（仅针对已测试参数化）

- M1 的 RH RMSE 在屋顶窗变化组和无变化组都明显变差；当前固定有效面积情景不进入推荐预测配置。该结果不能推翻共享通风的物理结构，因为有效面积/流量组合未辨识。
- M2 的固定聚合热状态参数化在两组的多输出差值都接近零；暂时不把它作为必需状态纳入推荐运行配置，可留作可关闭情景。不能由此断言现场没有慢热储能。
- M4 多节点组合在各分层组均有明显温度/RH损失，且原结果有失败窗；整体配置不推荐，但此分析不能将退化归因到某一个隐藏节点。

| 输入支持分组 | 有支持窗/无支持窗 | 模型对比 | 输出 | 有效配对窗(有/无) | 有支持平均差 | 无支持平均差 | 有支持更好/更差窗 |
|---|---:|---|---|---:|---:|---:|---:|
| lee_window_transition | 47/13 | M1_vs_M0 | 温度 | 47/13 | -0.00035599 | 0.0014195 | 21/26 |
| lee_window_transition | 47/13 | M1_vs_M0 | RH | 47/13 | 20.221 | 10.876 | 3/44 |
| lee_window_transition | 47/13 | M1_vs_M0 | CO₂ | 47/13 | 9.0778 | 23.655 | 17/30 |
| lee_window_transition | 47/13 | M2_vs_M0 | 温度 | 47/13 | 0.00016734 | 0.00039665 | 21/26 |
| lee_window_transition | 47/13 | M2_vs_M0 | RH | 47/13 | 0.0012448 | 0.0028008 | 19/28 |
| lee_window_transition | 47/13 | M2_vs_M0 | CO₂ | 47/13 | 0.00095694 | 0.00032307 | 15/32 |
| lee_window_transition | 47/13 | M4_vs_M0 | 温度 | 43/12 | 2.111 | 2.2169 | 3/40 |
| lee_window_transition | 47/13 | M4_vs_M0 | RH | 43/12 | 11.909 | 6.8131 | 3/40 |
| lee_window_transition | 47/13 | M4_vs_M0 | CO₂ | 43/12 | 32.196 | -2.59 | 12/31 |
| wind_window_transition | 42/18 | M1_vs_M0 | 温度 | 42/18 | 0.00015268 | -0.00026059 | 17/25 |
| wind_window_transition | 42/18 | M1_vs_M0 | RH | 42/18 | 20.17 | 13.591 | 2/40 |
| wind_window_transition | 42/18 | M1_vs_M0 | CO₂ | 42/18 | 8.4912 | 20.974 | 14/28 |
| wind_window_transition | 42/18 | M2_vs_M0 | 温度 | 42/18 | 0.00031222 | -5.1035e-06 | 18/24 |
| wind_window_transition | 42/18 | M2_vs_M0 | RH | 42/18 | 0.0013143 | 0.0022063 | 17/25 |
| wind_window_transition | 42/18 | M2_vs_M0 | CO₂ | 42/18 | 0.00092049 | 0.00058419 | 16/26 |
| wind_window_transition | 42/18 | M4_vs_M0 | 温度 | 39/16 | 1.9533 | 2.5748 | 3/36 |
| wind_window_transition | 42/18 | M4_vs_M0 | RH | 39/16 | 11.92 | 8.0607 | 2/37 |
| wind_window_transition | 42/18 | M4_vs_M0 | CO₂ | 39/16 | 31.86 | 6.926 | 13/26 |
| either_roof_window_transition | 50/10 | M1_vs_M0 | 温度 | 50/10 | -0.00020437 | 0.0011941 | 21/29 |
| either_roof_window_transition | 50/10 | M1_vs_M0 | RH | 50/10 | 19.94 | 9.4791 | 3/47 |
| either_roof_window_transition | 50/10 | M1_vs_M0 | CO₂ | 50/10 | 8.3911 | 31.461 | 18/32 |
| either_roof_window_transition | 50/10 | M2_vs_M0 | 温度 | 50/10 | 0.00013799 | 0.00061218 | 23/27 |
| either_roof_window_transition | 50/10 | M2_vs_M0 | RH | 50/10 | 0.0012964 | 0.0030095 | 21/29 |
| either_roof_window_transition | 50/10 | M2_vs_M0 | CO₂ | 50/10 | 0.00091405 | 0.00034737 | 16/34 |
| either_roof_window_transition | 50/10 | M4_vs_M0 | 温度 | 46/9 | 2.0827 | 2.3968 | 3/43 |
| either_roof_window_transition | 50/10 | M4_vs_M0 | RH | 46/9 | 11.72 | 6.08 | 3/43 |
| either_roof_window_transition | 50/10 | M4_vs_M0 | CO₂ | 46/9 | 28.754 | 3.4063 | 14/32 |
| either_screen_transition | 19/41 | M1_vs_M0 | 温度 | 19/41 | 0.0011889 | -0.00050896 | 6/13 |
| either_screen_transition | 19/41 | M1_vs_M0 | RH | 19/41 | 20.521 | 17.119 | 2/17 |
| either_screen_transition | 19/41 | M1_vs_M0 | CO₂ | 19/41 | 14.016 | 11.411 | 8/11 |
| either_screen_transition | 19/41 | M2_vs_M0 | 温度 | 19/41 | -0.00010422 | 0.00036589 | 11/8 |
| either_screen_transition | 19/41 | M2_vs_M0 | RH | 19/41 | 0.0015351 | 0.0016036 | 7/12 |
| either_screen_transition | 19/41 | M2_vs_M0 | CO₂ | 19/41 | 0.00085346 | 0.00080391 | 7/11 |
| either_screen_transition | 19/41 | M4_vs_M0 | 温度 | 19/36 | 2.0264 | 2.191 | 2/17 |
| either_screen_transition | 19/41 | M4_vs_M0 | RH | 19/36 | 11.367 | 10.496 | 1/18 |
| either_screen_transition | 19/41 | M4_vs_M0 | CO₂ | 19/36 | 21.753 | 26.113 | 8/11 |
| pipe_temperature_transition | 16/44 | M1_vs_M0 | 温度 | 16/44 | 0.00098324 | -0.0003184 | 3/13 |
| pipe_temperature_transition | 16/44 | M1_vs_M0 | RH | 16/44 | 18.699 | 18.014 | 1/15 |
| pipe_temperature_transition | 16/44 | M1_vs_M0 | CO₂ | 16/44 | 18.604 | 9.9207 | 4/12 |
| pipe_temperature_transition | 16/44 | M2_vs_M0 | 温度 | 16/44 | -0.00041217 | 0.00044582 | 10/6 |
| pipe_temperature_transition | 16/44 | M2_vs_M0 | RH | 16/44 | 0.00010863 | 0.0021176 | 9/7 |
| pipe_temperature_transition | 16/44 | M2_vs_M0 | CO₂ | 16/44 | 0.00085634 | 0.00080624 | 3/11 |
| pipe_temperature_transition | 16/44 | M4_vs_M0 | 温度 | 15/40 | 1.7417 | 2.2813 | 2/13 |
| pipe_temperature_transition | 16/44 | M4_vs_M0 | RH | 15/40 | 9.4628 | 11.298 | 2/13 |
| pipe_temperature_transition | 16/44 | M4_vs_M0 | CO₂ | 15/40 | 21.406 | 25.807 | 7/8 |
| led_transition | 12/48 | M1_vs_M0 | 温度 | 12/48 | -0.00053823 | 0.00017044 | 3/9 |
| led_transition | 12/48 | M1_vs_M0 | RH | 12/48 | 17.427 | 18.389 | 0/12 |
| led_transition | 12/48 | M1_vs_M0 | CO₂ | 12/48 | 7.4409 | 13.435 | 3/9 |
| led_transition | 12/48 | M2_vs_M0 | 温度 | 12/48 | -0.00017152 | 0.00031416 | 7/5 |
| led_transition | 12/48 | M2_vs_M0 | RH | 12/48 | 0.0011309 | 0.0016947 | 5/7 |
| led_transition | 12/48 | M2_vs_M0 | CO₂ | 12/48 | 0.00055558 | 0.00088561 | 3/9 |
| led_transition | 12/48 | M4_vs_M0 | 温度 | 12/43 | 1.3205 | 2.3612 | 1/11 |
| led_transition | 12/48 | M4_vs_M0 | RH | 12/43 | 8.8166 | 11.35 | 3/9 |
| led_transition | 12/48 | M4_vs_M0 | CO₂ | 12/43 | 14.822 | 27.337 | 5/7 |

## 解释边界

- 这是已暴露 T6 窗口的描述性分层，不是新的留出试验，也不提供独立样本置信区间。
- 动作变化与天气、其他设备和控制反馈可能共变；不能把组间差异解释为动作因果效应。
- 若某模型在没有该动作变化的窗口仍有差异，可能来自其固定结构、边界或初始化，而非该动作的可辨识影响。
- M4 失败窗在各组覆盖分母中保留，只有成功窗有 RMSE；不得把失败解释成好或坏的数值误差。
- 所有模型继续保持 `experimental / hold`。

来源 T6：`docs/results/agc_minimum_model_frozen_windows_t6_20261021_r1.json`，SHA-256 `16cf1d25a06bc27b351397db329e280174d4ca227126dd343024cb57bc6ff600`。
该分析的运行时溯源记录 103 个当前进程本地源码文件；数据/manifest/源结果哈希前后稳定：`True`。
