# AGC 玻璃温室 B0–B8 执行状态增补 r28

日期：2026-10-02。承接执行状态 r27。

- `SetpointSchedule` 查询从每步扫描全字段历史改为可用时间最小堆增量推进；单调读时仅处理新到期样本，非单调查询重建缓存，在线 append 与晚到冲突仍受支持。
- 新增未来可用、乱序读时、延迟重复冲突、缓存后追加和 3000 条单调设定流测试。schedule 专项 **9 passed**；包含 shadow replay、ControlIntent、来源审计、B8 gate/builder 和六队恢复的总定向回归 **59 passed**。schedule 专项测试运行 0.36s；这不是全年仿真基准。
- B0 当前工作树快照 r9 哈希 714 个源码文件，发布数据 24/24 匹配。B8 权威捕获[r118](agc_b8_authoritative_gate_inputs_20261002_r118.md)绑定 B0 r9、活动 B7 r42/r26（17/24），`ready=false`。
- B7 活动运行进程仍可从 OS 进程表确认，检查点已推进到 17/24，摘要与源码覆盖 SHA 一致。B7 结果仍为未完成回顾性条件筛查。
- Reference 五延迟全年 shadow replay 仍由旧加载版本运行，尚未生成输出。它不包含后续优化队列和正式 `to_control_intent()` bridge；完成后仍需基于当前源码复跑才能作整段集成核验。不得将它与当前 schedule 实现的全季输出混为一谈。
- 完成审计[r22](agc_b0_b8_completion_evidence_audit_20261002_r22.md)：9/9 批次仍有开放项，预测验收未通过、晋级 `hold`。

模型状态保持 `experimental / hold`。
