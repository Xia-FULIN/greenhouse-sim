# AGC 玻璃温室 B0–B8 执行状态增补 r31

日期：2026-10-02。承接执行状态 r30。

- B6 定向测试：观测质量边界、隐藏状态可观测性、估计器证据边界、延迟情景、延迟观测重传播候选、延迟估计会话、AGC 可用时间边界和传感器模型合计 **39 passed in 0.50s**。
- B0 当前工作树快照更新为[r11](agc_b0_dataset_integrity_20261002_r11.md)：714 个运行/测试/实验/配置源码哈希，发布数据 24/24 匹配。该快照还记录此前 158、59、21 项定向工程回归。
- B8 权威捕获[r121](agc_b8_authoritative_gate_inputs_20261002_r121.md)为当前稳定指针，绑定 B0 r11 及当前活动 B7 检查点哈希 `3fa4b6ca…b654ce7f`（17/24），`ready=false`。
- 完成证据审计[r25](agc_b0_b8_completion_evidence_audit_20261002_r25.md)：9/9 批次登记，缺失/非法 JSON 均为 0，但 9/9 批次仍有开放项；预测验收 `not_passed`，晋级 `hold`。
- B6 测试只证明测试覆盖范围内的工程行为；未验证滤波后自由运行精度、AGC 隐藏状态可辨识性或无延迟泄漏。B7 主任务与 Reference 全年 shadow replay 在状态记录时仍在计算，CPU 时间增长，但 B7 尚未写出下一个 episode 检查点，shadow replay 尚无最终结果。

结论：完整 B0–B8 目标仍在进行中。全局模型状态保持 `experimental / hold`。
