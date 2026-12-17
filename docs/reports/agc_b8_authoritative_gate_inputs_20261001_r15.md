# B8 当前权威门禁输入快照（2026-10-01 r15）

稳定 B8 fail-closed 指针已更新；r14 保留为不可变历史快照。

- B0：`partial`；r11 登记 701 个源码/测试/实验/工具文件；发布数据 24/24 与 manifest 一致；参考库校验 `VERIFY OK`。
- B1：`acceptance_open`；当前 V1 六队/42 字段重放 bitwise exact；绝对零度状态边界缺口仍待修复。
- B5：`not_passed`；B6：`research_candidate`。
- B7：`in_progress_not_passed`；12/24 个起点，覆盖 Agrifusion、Ideas、Mugrow（3/6 队）；PID 4380 仍运行，最终结果不存在。
- 全局仍为 `model_status=experimental`、`promotion_status=hold`；B8 `ready=false`。

B7 中期端点摘要见[进度报告 r11](agc_v2_b7_multi_origin_progress_20261001_r11.md)，仅用于描述检查点中的已完成起点，不是完整预测验证或晋级证据。

机器快照：[agc_b8_authoritative_gate_inputs_20261001_r15.json](../results/agc_b8_authoritative_gate_inputs_20261001_r15.json)。
