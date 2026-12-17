# B8 当前权威门禁输入快照（2026-10-01 r16）

稳定 fail-closed 指针已更新；r15 保留为不可变历史快照。

- B0：`partial`；快照 r12 登记 701 个源码/测试/实验/工具文件；数据 24/24 与 manifest 一致；参考库校验通过。
- B1：`acceptance_open`；V1 六队冻结回放 bitwise exact；V2 绝对零度边界仍有已复现缺口。
- B5：`not_passed`；B6：`research_candidate`。
- B7：`in_progress_not_passed`；12/24 个起点，覆盖 3/6 队；PID 4380 仍运行，最终结果不存在。
- B8 指针现有自动测试，逐项核验稳定指针与不可变快照字节相同、来源 SHA-256 全匹配。
- 全局仍为 `model_status=experimental`、`promotion_status=hold`；门禁 `ready=false`。

机器快照：[agc_b8_authoritative_gate_inputs_20261001_r16.json](../results/agc_b8_authoritative_gate_inputs_20261001_r16.json)。
