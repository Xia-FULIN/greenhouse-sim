# B8 当前权威门禁输入快照（2026-10-01 r17）

稳定 fail-closed 指针已更新；r16 保留为不可变历史快照。

- B0：`partial`；r14 登记 701 个源码/测试/实验/工具文件，数据 24/24 与 manifest 一致。
- B1：`acceptance_open`；V1 六队基线回放逐位一致；V2 绝对零度边界缺口仍待修复。
- B5：`not_passed`；B6：`research_candidate`。
- B7：`in_progress_not_passed`；13/24 个起点，覆盖 4/6 队；PID 4380 仍运行，最终结果尚不存在。
- B8 稳定指针完整性测试已按“不可变捕获 + 可变运行检查点”修正，最新运行结果待回填。
- 全局仍为 `model_status=experimental`、`promotion_status=hold`；门禁 `ready=false`。

机器快照：[agc_b8_authoritative_gate_inputs_20261001_r17.json](../results/agc_b8_authoritative_gate_inputs_20261001_r17.json)。
