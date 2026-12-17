# AGC 玻璃温室 B0–B8 执行状态增补 r30

日期：2026-10-02。承接执行状态 r29。

- B1–B3 守恒内核、运行时/快照、共享通风、多节点热通量、根区排液、水力供热及 CO₂通量组件回归：**158 passed**。
- 在 r119 后另行验证 B8 捕获器、完成证据审计和权威状态闸门：**21 passed in 1.08s**。
- B0 当前工作树快照仍为[r10](agc_b0_dataset_integrity_20261002_r10.md)：714 个源码哈希，发布数据 24/24 匹配。新一轮 21 项仅验证既有捕获/审计流程，没有更改运行源码或数据。
- B8 权威捕获更新为[r120](agc_b8_authoritative_gate_inputs_20261002_r120.md)，并作为当前稳定指针；绑定活动 B7 r42/r26 与 `20261001_r1` 检查点。哈希仍为 `3fa4b6ca…b654ce7f`，17/24，`ready=false`。
- 完成证据审计[r24](agc_b0_b8_completion_evidence_audit_20261002_r24.md)：9/9 批次登记，缺失证据和非法 JSON 为 0；9/9 仍有开放项，预测验收 `not_passed`，晋级 `hold`。
- 本次复核时，B7 主运行进程仍存活但检查点未推进；Reference 全年 shadow replay 仍存活且尚无结果文件。后者是较早加载源码版本启动的进程，不能充当 schedule 队列优化版及 `ControlIntent` bridge 的当前实现集成证明。

结论：B0–B8 总目标仍未完成。工程回归结果不等于预测有效；模型状态保持 `experimental / hold`。
