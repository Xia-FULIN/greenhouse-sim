# AGC 玻璃温室 B0–B8 执行状态增补 r25

日期：2026-10-02。承接执行状态 r24。

- 活动 B7 主运行现为 **16/24**。r41 进度摘要和 r25 源码覆盖审计绑定同一检查点 SHA `c155d92f…677d7593`；B8 权威捕获[r115](agc_b8_authoritative_gate_inputs_20261002_r115.md)对应此版本，`ready=false`。
- 活动 run 仍覆盖 Agrifusion、Ideas、Mugrow、Reference；最近完成 Reference 第四起点。TomatoNuts 与 Trigger 尚未进入已完成 episode。结果是回顾性条件筛查，不是最终验证或晋级证据。
- B7 审计的 107/107 静态覆盖仍与 13 条过时“遗漏”文本冲突；对 r25 的再核验发现这些路径全部已列入检查点源哈希集合，见 `agc_b7_source_fingerprint_claim_reconciliation_20261002_r3.json`。为遵守活动 run 的源码冻结，生成器待该进程结束后再修。
- `SetpointSchedule` 已进入 shadow replay：保留来源、单位、采样/可用时间与证据字段，按明确 TTL 采样保持，支持同时间冲突拒绝和快照恢复；拒绝原因进入诊断。当前已完成 **54 项定向测试**。
- Reference 全年五种延迟情景完整 shadow replay 仍在执行，尚未有结果文件；不能声称本次适配器整段输出验证已通过。
- B0 当前工作树快照 r6：714 个源码文件已哈希，数据 24/24 匹配。完成审计[r19](agc_b0_b8_completion_evidence_audit_20261002_r19.md)显示 9/9 批次仍有开放项，正式预测验收未通过，模型晋级 `hold`。

总体模型状态维持 `experimental / hold`。
