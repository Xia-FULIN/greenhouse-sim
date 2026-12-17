# T5 聚合结构参数剖面可辨识性补充审计 r1

## 问题与方法

本审计回答：现有 T5 有限网格是否把聚合结构热容、空气—结构耦合、结构—室外耦合及热输入分配分别约束到局部唯一值？
只读取已经冻结的 T5 JSON，不重新运行模型或重新拟合。对每个固定物理参数网格值，汇总其他已扫描参数组合中的最佳条件高斯 VAR(1) 工作 log-likelihood，以及最佳确定性多输出归一损失。
这只是有限网格上的描述性工作剖面。误差分布、平稳性、协方差解释和分块校准未经验证，因此不是 Raue 等方法所需的正式 profile likelihood，不使用似然比阈值，也不报告参数置信区间。

## 剖面摘要

| 参数 | 固定值 | 相对全局最佳工作 log-likelihood | 该切片最低归一损失 |
|---|---:|---:|---:|
| `structure_capacity_j_m2_k` | 2e+06 | 0.000000 | 0.531267099 |
| `structure_capacity_j_m2_k` | 5e+06 | -0.033537 | 0.531586970 |
| `structure_capacity_j_m2_k` | 8e+06 | -0.040587 | 0.531673760 |
| `structure_capacity_j_m2_k` | 1.1e+07 | -0.040822 | 0.531714181 |
| `structure_capacity_j_m2_k` | 1.6e+07 | -0.041019 | 0.531748339 |
| `air_structure_conductance_w_m2_k` | 5 | -0.038060 | 0.531728708 |
| `air_structure_conductance_w_m2_k` | 15 | -0.033392 | 0.531675359 |
| `air_structure_conductance_w_m2_k` | 30 | -0.026708 | 0.531597570 |
| `air_structure_conductance_w_m2_k` | 50 | -0.018358 | 0.531497853 |
| `air_structure_conductance_w_m2_k` | 100 | 0.000000 | 0.531267099 |
| `structure_outdoor_conductance_w_m2_k` | 1 | -0.041217 | 0.531759863 |
| `structure_outdoor_conductance_w_m2_k` | 5 | -0.038055 | 0.531711328 |
| `structure_outdoor_conductance_w_m2_k` | 15 | 0.000000 | 0.531267099 |
| `structure_input_fraction` | 0 | 0.000000 | 0.532173217 |
| `structure_input_fraction` | 0.25 | -0.026996 | 0.531942066 |
| `structure_input_fraction` | 0.5 | -0.054307 | 0.531713991 |
| `structure_input_fraction` | 0.75 | -0.081930 | 0.531488999 |
| `structure_input_fraction` | 1 | -0.109861 | 0.531267099 |

全网格确定性归一损失范围为 0.531267099–0.532857785，跨度 0.001590686。工作似然最优网格点相对 V1 基线为 -0.003827，并未优于基线。四个参数的 profile 最佳值均触及已测试网格边缘。

## 结论边界与复杂度决定

事实：在这组有限候选范围、已暴露训练窗口及当前工作误差模型下，无法从剖面中获得四个参数各自稳定的内部最优值；归一损失对网格参数变化较平坦。
解释：参数互相补偿、可观测输出对该状态不敏感、或当前窗口/误差模型信息不足，均可能产生这种形态；本审计无法在这些解释之间作区分。边界最优本身不是参数不可辨识的证明。
决定：不在同一批窗口上加密网格或增加结构节点，也不将最佳网格值写成 AGC 参数。聚合结构态仅保留为显式先验情景；默认继续 V1。若未来仅使用现有数据推进，应优先做预先锁定窗口上的跨团队、多步、多输出稳健性和初始化敏感性检查，并公开失败/共同覆盖率，而不是继续最小化训练误差。

外部 GreenLight 与 Greenhouses Modelica Library 只证明相似结构/方程有成熟参考，不提供本地隐状态观测或 AGC 参数约束。模型仍为 `experimental / hold`。

冻结输入：`docs/results/agc_p1_lumped_structure_profile_t5_20261020_r1.json`，SHA-256 `1cd13c80c60e66a85839aa12021dbc65d33f494f9b3d999b0a3a93464339b506`。
