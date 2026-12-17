# B4 Reference 影子控制回放 r1：结果与证据边界

机器结果：[JSON](../results/agc_v2_shadow_controller_replay_20261002_r1.json)。

- Reference 单队完成 0/5/10/20/30 分钟共五个情景；每个情景处理 21,181 条源记录并生成 21,168 次决策。每个情景有 13 条缺少时间对齐天气的记录。
- 情景把同一延迟同时施加到设定值与传感器观察，最大输入年龄 1,800 s，控制节拍 300 s；这不是 setpoint→VIP 或 VIP→实际执行器的单独因果延迟实验。
- JSON 的 `run_provenance` 为空。进程在来源哈希合同加入前启动，因此源码/数据哈希不能事后补记或由当前文件状态推断。
- 回放是 `ClimateComputerSurrogate` 的决策诊断，不推进 V2 温室物理状态、不模拟执行器动态，也不构成命令响应辨识或 Priva 控制算法复原。字段原因、setpoint 来源和同时间戳命令—输出差异均属描述统计。
- 状态保持 `experimental` / `hold`；完成回放不等于 B4 行为验证通过。
