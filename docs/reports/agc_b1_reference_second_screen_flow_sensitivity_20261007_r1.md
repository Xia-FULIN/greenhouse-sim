# Reference 第二冷湿幕闭合窗口：幕间流量系数敏感性

固定 Reference 2024-11-09 16:45 UTC 的天气、实测执行器回放输入和初始化策略，仅改变双幕空气流量系数。该时段是事后从已查看的公开数据中筛选的诊断窗口，不是留出集。

| 情景 | 完成区间 | 失败时刻 UTC | 失败节点 RH | 温度 MAE °C | RH MAE 百分点 |
|---|---:|---|---:|---:|---:|
| 现有合成夹具（0.01 / 0.005） | 12 | 未触发边界 | — | 1.203 | 4.310 |
| 上游材料表低端情景（0.000161 / 0.000161） | 7 | 2024-11-09T17:25:00+00:00 | 105.0036% | 0.365 | 1.709 |
| 上游材料表高端情景（0.000480 / 0.000480） | 7 | 2024-11-09T17:25:00+00:00 | 105.0079% | 0.432 | 1.858 |

## 可支持的结论

In a second retrospectively selected Reference cold/screened window, the synthetic-fixture coefficients completed 12 intervals, while both paired upstream material-table anchors reached the top-air 105% RH state boundary after 7 intervals at the same event time. The recurrence across windows shows that this candidate boundary issue is not unique to the 2024-10-15 replay, but it does not establish that either coefficient or the hidden trajectory is physically correct.

三种情景均记录了候选通量账本残差；它只检验内部记账闭合。基线跑满 12 步，而两组材料表情景在 7 步后终止，因此误差统计的样本数和时间范围不同，不应横向排名。

## 解释边界

- The window was selected retrospectively from a public dataset already inspected; it is not an untouched holdout.
- Indoor/outdoor measured climate and published actuator outputs are replay inputs; hidden top-air and surface states are candidate priors.
- Both upstream coefficients are material-table examples, not an identification of AGC screen fabric or calibrated AGC parameter.
- Baseline and sensitivity cases terminate at different horizons; their residual metrics are not directly comparable.
- Numerical flux closure does not validate the physical equations or hidden state trajectory.
- The result does not validate full greenhouse energy balance, condensation, or free-running prediction.

模型仍为 `experimental`，`promotion_status=hold`。

输入结果 SHA-256：`c65476417c98df9bcd8aac0581cce6993e1d0874652da5c20ac4d2da8ed1d541`。
上游参考：Greenhouses-Library `AirThroughScreen.mo`，固定版本 `89ae0e8097eb0751abce2013d304fa5f9c09b885`。
机器结果：`docs/results/agc_b1_reference_second_screen_flow_sensitivity_20261007_r1.json`。
