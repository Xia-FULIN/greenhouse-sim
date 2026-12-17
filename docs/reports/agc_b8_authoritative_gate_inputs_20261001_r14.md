# B8 当前权威门禁输入快照（2026-10-01 r14）

稳定门禁指针已更新为 r14；r13 和更早版本保留为不可变历史快照。

- B0：`partial`；当前数据 manifest 24/24 匹配；本轮没有重跑全仓测试。
- B1：`acceptance_open`；V2 中央通量驱动路径已核实存在；64 项定向内核/步长测试通过；绝对零度边界缺口仍未修复。
- B5：`not_passed`；B6：`research_candidate`。
- B7：`in_progress_not_passed`；12/24 个起点，覆盖 Agrifusion、Ideas、Mugrow（3/6 队）；PID 4380 仍运行，最终结果不存在。
- 全局仍为 `model_status=experimental`、`promotion_status=hold`；B8 `ready=false`。

最新中期端点摘要见[进度报告 r11](agc_v2_b7_multi_origin_progress_20261001_r11.md)。它只描述检查点中的已完成起点，不是完整 B7 验证，也不是晋级证据。

机器快照：[agc_b8_authoritative_gate_inputs_20261001_r14.json](../results/agc_b8_authoritative_gate_inputs_20261001_r14.json)。
