# AGC 玻璃温室 B0–B8 执行状态增补 r26

日期：2026-10-02。承接执行状态 r25。

- 定型了可复用的 `SetpointSchedule` / `SetpointScheduleRead`，并为 schedule read 提供 `to_control_intent()`。生成的 `ControlIntent` 保留字段单位、逐字段可用时间、采样/可用时间和来源 lineage；VIP 仍独立传递，不被当作设定值。schedule 读取按控制器读时刻、明确 TTL 和同时间冲突策略 fail-closed。
- AGC shadow replay 已实际使用 schedule → `ControlIntent` 桥；逐步 trace 记录来源/时间和拒绝原因，聚合结果统计拒绝原因。没有触及气候计算机规则或物理方程。
- 类型化 schedule、ControlIntent bridge、shadow replay、B8 gate/builder、六队 snapshot-resume 的定向测试 **55 passed**；B0 r7 记录 714 个源码哈希、发布数据 24/24 匹配。
- 新的 Reference 全年、五种延迟情景 replay 已在上一版桥接实现下运行数分钟，当前仍活跃、尚无输出文件；后来加上的 `to_control_intent()` 桥已由小样本集成测试覆盖，但该全年运行并未加载这次新增桥代码，因此其结果不能作为该新增桥的整段回放证据。完整 replay 需要在此进程结束后用当前源码重跑或另做冻结版本标记。
- 活动 B7 主运行仍在 16/24，r41/r25 检查点 SHA 匹配；B8 权威捕获[r116](agc_b8_authoritative_gate_inputs_20261002_r116.md)绑定 B0 r7 和活动 B7，`ready=false`。
- 完成审计[r20](agc_b0_b8_completion_evidence_audit_20261002_r20.md)仍显示九批均有开放项、正式预测验收未通过，晋级 `hold`。

模型总体状态保持 `experimental / hold`。工程接口和小样本测试通过，不等于候选控制或温室模型通过预测验证。
