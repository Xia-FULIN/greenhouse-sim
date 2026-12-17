# 补充设备响应 profile 表的当前数据重建与来源审计（r1）

状态：五个 profile 列可由现有 IDEAS/天气数据和一段本地 notebook 代码精确重建；该 notebook 不在数据 manifest 中，未证明它是发布表的官方生成源。模型仍 `experimental / hold`。本次没有改原始数据、拟合参数或运行温室模拟。

## 已核验事实

- `ideas.csv`、`weather.csv` 及两张摘要 CSV 均与 manifest 哈希匹配；候选 notebook `fig.ipynb` 不在 manifest。它的第 15 个代码单元（执行计数 139）不写出 CSV，但包含时间处理、IDEAS 与天气精确时刻合并、八个等宽 `Tout` 分箱及逐箱均值。
- 按该代码路径从 IDEAS 重建后，profile 的 `Tout`、`Vent_Pos`、能源幕、遮阳幕和灯位五列与 CSV 的逐箱最大绝对误差分别为：Tout=1.78e-15; Vent_Pos=7.11e-15; Energy_Screen=0; Blackout_Screen=7.11e-15; Lighting=7.11e-15；8箱样本数为 `1248/2708/5003/6671/3001/1289/296/88`。因此这五列至少有一个可复现的本地计算路径，且是 IDEAS 单队描述性均值。
- 五列精确重建只证明计算可复现，不证明该 notebook 是 CSV 原始生成者。其未纳入 manifest，代码只画图、不导出表，因此官方上游 lineage 仍未闭合。
- `Heating_Activity` 与分箱平均供热区间能量乘 `1e6/600` 的最大绝对误差为 1.67e-07；若按本地已核实的300秒区间换算平均 W/m²，则最大绝对差为 13.6。这提示可能存在600秒换算口径，但列单位及生成公式缺失，不能断言其意图或认定为错误。
- `device_response_outdoor_temperature_change.csv` 的7行数值未能由该 notebook 的相邻温度箱差异或冷/热日设备活跃小时计算重现；它的生成链和统计定义仍未解决。

## 建模边界

可复现的五列只描述 IDEAS 队在不同室外温度箱下的条件均值；没有动作/命令时间、分母在发布表中的记录、不确定度或跨队复现。它们不是孤立动作响应，也不能识别执行器延迟、时间常数或因果增益。可作为有来源限制的描述性参考，不进入执行器拟合、参数选择或预测验证。对 Heating_Activity 和 change 表继续不解释、不校正，直至现有材料能证实定义和生成链。

机器可读记录：`docs/results/agc_t7_device_response_profile_reconstruction_20261021_r1.json`。
