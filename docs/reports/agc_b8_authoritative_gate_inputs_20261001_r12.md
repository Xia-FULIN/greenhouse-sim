# B8 当前权威门禁输入快照（2026-10-01 r12）

稳定门禁指针已更新为本次不可变快照；r11 与更早版本保留，不覆盖。

- B0：`partial`
- B1：`acceptance_open`；新增绝对零度可行性缺口，尚未修改运行时代码
- B5：`not_passed`
- B6：`research_candidate`
- B7：`in_progress_not_passed`；检查点 11/24，覆盖 Agrifusion、Ideas、Mugrow（3/6 队）
- 全局：`model_status=experimental`、`promotion_status=hold`；B8 保持 fail-closed

B7 中期指标见[进度报告 r10](agc_v2_b7_multi_origin_progress_20261001_r10.md)，它精确绑定 11:31:49（+08:00）的检查点哈希。该样本是端点筛查，不是预测验证；未来实测天气和历史设定的可用时刻未知，不能解释为运营预报。

B1 新发现见[绝对零度边界审计](agc_b1_absolute_zero_boundary_gap_20261001_r1.md)：当前 solver 的最小复现从 −273.14°C 返回 −273.16°C。运行中的 B7 仍基于旧源码；待其结束并固定结果后再修复并测试，以免源码与运行结果指纹错配。

长时任务 PID 4380 在快照时仍存在且响应正常；最终结果文件尚未产生。源码指纹覆盖审计发现当前运行登记的源文件哈希不覆盖完整静态导入候选，因此该缺口也须在本次运行完成后修复新运行的来源闭包；不能把当前运行结果描述成由“完整运行依赖指纹”完全覆盖。

机器快照：[agc_b8_authoritative_gate_inputs_20261001_r12.json](../results/agc_b8_authoritative_gate_inputs_20261001_r12.json)。
