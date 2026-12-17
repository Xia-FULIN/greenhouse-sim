# B8 当前权威门禁输入快照（2026-10-01 r11）

稳定运行门禁指针 `docs/results/agc_b8_authoritative_gate_inputs_current.json` 已更新为本次快照；r10 保留为历史记录，不覆盖。

- B5：`not_passed`
- B6：`research_candidate`
- B7：`in_progress_not_passed`，检查点 **10/24**，覆盖 Agrifusion、Ideas、Mugrow（3/6 团队）
- 全局：`model_status=experimental`、`promotion_status=hold`
- B8：继续 fail-closed

中期端点摘要见[进度报告 r9](agc_v2_b7_multi_origin_progress_20261001_r9.md)。其 10 个起点不是 10 个独立团队或最终测试集；天气为未来实测天气条件输入，历史设定可用时间未知，不能解释为运营预报验证。

另完成[B7 源码指纹覆盖审计](agc_b7_source_fingerprint_coverage_20261001_r1.md)：该检查点登记 7 个 Python 文件哈希，而保守 AST 导入闭包发现更多未登记候选；已确认若干活动实现文件缺少运行指纹覆盖。此发现影响复现/来源完整性评估，不证明本轮轨迹已因此改变。当前进程 PID 4380 仍使用既有 `--resume` 身份；不改其运行合同，待完成后再为新运行修正源依赖清单。

机器快照：[agc_b8_authoritative_gate_inputs_20261001_r11.json](../results/agc_b8_authoritative_gate_inputs_20261001_r11.json)。
