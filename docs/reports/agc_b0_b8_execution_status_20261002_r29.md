# AGC 玻璃温室 B0–B8 执行状态增补 r29

日期：2026-10-02。承接执行状态 r28。

- B1–B3 守恒内核、运行时/快照、共享通风、多节点热通量、根区排液、水力供热及 CO₂通量组件回归：**158 passed**。它们是组件/内核工程证据，不代表所有物理组件已在端到端配置闭合，也不代表预测验证。
- B0 当前工作树快照更新为[r10](agc_b0_dataset_integrity_20261002_r10.md)：714 个源码哈希，发布数据 24/24 匹配；纳入 158 项回归记录。历史数据与 V1 默认路径未被此记录更改。
- B8 权威捕获更新为[r119](agc_b8_authoritative_gate_inputs_20261002_r119.md)，绑定 B0 r10、活动 B7 r42/r26 和明确的 `20261001_r1` 检查点。检查点哈希仍为 `3fa4b6ca…b654ce7f`，完成 17/24，`ready=false`。
- 完成证据审计[r23](agc_b0_b8_completion_evidence_audit_20261002_r23.md)：9/9 批次均登记，缺失证据和非法 JSON 均为 0；9/9 仍有开放项，正式预测验收 `not_passed`，晋级 `hold`。
- B7 主运行与 Reference 全年 shadow replay 在本记录时仍有对应 Python 进程；尚未观察到主检查点推进或最终结果文件。shadow replay 由较早加载的源码版本启动，不能作为后续 schedule 优化版/正式 `ControlIntent` bridge 的完整集成证据；完成后仍需按当前源码另行核验。

结论：目标仍在进行中；全局模型状态维持 `experimental / hold`。工程测试通过、台账完整均不等于 B0–B8 完成或预测有效。
