# B8 当前权威门禁输入快照（2026-10-01 r13）

稳定 B8 门禁指针已更新；r12 和更早的不可变快照保留。

- B0：`partial`；新工作区快照登记 701 个运行/测试/实验/工具 Python 文件，数据清单 24/24 匹配。全仓测试未重跑。
- B1：`acceptance_open`；绝对零度边界复现已登记，尚未修改运行时代码。
- B5：`not_passed`
- B6：`research_candidate`
- B7：`in_progress_not_passed`；11/24 个起点，覆盖 Agrifusion、Ideas、Mugrow（3/6 队）
- 全局仍为 `model_status=experimental`、`promotion_status=hold`；B8 `ready=false`

新导入时源码审计见[报告](agc_b7_import_time_source_coverage_20261001_r1.md)：在不执行 B7 主函数的情况下，导入时加载 106 个仓库 Python 文件，99 个未列入当前检查点哈希；已列入的文件哈希一致。这加强了源码来源覆盖不完整的证据，但不能证明 99 个文件都在 episode 中实际执行或改变轨迹。当前 B7 运行身份未更改；来源闭包须在该运行结束后用于下一次运行。

B7 中期摘要见[进度报告 r10](agc_v2_b7_multi_origin_progress_20261001_r10.md)，严格绑定 11 个已完成起点的检查点哈希。它不是预测验证、六队覆盖或晋级证据。

机器快照：[agc_b8_authoritative_gate_inputs_20261001_r13.json](../results/agc_b8_authoritative_gate_inputs_20261001_r13.json)。
