# AGC 玻璃温室 B0–B8 执行状态增补 r27

日期：2026-10-02。承接执行状态 r26。

- `SetpointScheduleRead.to_control_intent()` 已加入来源元数据保护：调用方策略不能覆盖 schedule policy、lineage、拒绝原因或 VIP lineage。适配器同时输出通用 `source` 与旧 trace 所需 `source_channel` / `source_row_number`。
- 由于 lineage 键名不匹配曾导致一项回归失败，修正后 schedule、shadow replay 和 climate-computer 组 **30 passed**；包含该修正及 B8、恢复、来源核验的定向集合 **55 passed**。
- B0 快照 r8 记录 714 个源码文件哈希、数据 24/24 哈希匹配；B8 当前指针已更新至[r117](agc_b8_authoritative_gate_inputs_20261002_r117.md)，绑定 B0 r8 和活动 B7 r41/r25（16/24），`ready=false`。
- 活动 B7 进程和 Reference 全年五延迟 shadow replay 仍可从 OS 进程表确认存活；活动 B7 检查点当前哈希仍与 r41/r25 匹配。Reference 全程结果文件尚未落盘，因此当前实现仅有小样本集成测试，尚不能宣称全年回放完成。
- 完成审计[r21](agc_b0_b8_completion_evidence_audit_20261002_r21.md)：9/9 批次仍有开放项；正式预测验收未通过，晋级保持 `hold`。

两个后台运行继续按原 session 观察，不重启、不终止。总体模型状态仍为 `experimental / hold`。
