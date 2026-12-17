# B8 当前权威门禁输入快照（2026-10-01 r18）

稳定 fail-closed 指针已更新；r17 保留为不可变历史快照。

- B0：`partial`；工作区快照 r14 登记 701 个源码/测试/实验/工具文件；数据 24/24 与 manifest 一致。
- B1：`acceptance_open`；V1 六队基线回放 bitwise exact；V2 绝对零度边界缺口仍未修复。
- B5：`not_passed`；B6：`research_candidate`。
- B7：`in_progress_not_passed`；13/24 个起点、4/6 队；PID 4380 仍运行，最终结果不存在。
- B8：门禁仍为 `ready=false`；稳定指针完整性相关测试 7 项通过，但不代表控制或预测已验证。
- 全局仍为 `model_status=experimental`、`promotion_status=hold`。

机器快照：[agc_b8_authoritative_gate_inputs_20261001_r18.json](../results/agc_b8_authoritative_gate_inputs_20261001_r18.json)。
