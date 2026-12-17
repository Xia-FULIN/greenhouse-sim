# AGC B0–B8 执行状态增补 r16

日期：2026-10-02。前序记录见[账本 r15](agc_b0_b8_execution_status_20261002_r15.md)。

- 按持续任务要求重新读取 B0–B8 目标文件。目标文件对“V2 中央内核尚未建立”的描述与当前工作树不符；以当前代码和已修订的[目标与路线图](../design/agc_mechanistic_digital_twin_target_and_roadmap_20261001.md)为准，不重复创建第二套 V2 内核。
- 本轮共享通风及多节点热通量回归：`tests/test_v2_shared_ventilation_flux.py`、`tests/test_v2_multinode_thermal_flux.py`，**70 passed**。
- 本轮快照恢复审计、B8 捕获器和权威门禁回归：`tests/test_v2_six_team_snapshot_resume_audit.py`、`tests/test_b8_capture_builder.py`、`tests/test_b8_authoritative_state_gate.py`，**22 passed**。
- 当前源码六团队整日 checkpoint/resume 运行 r4 从 3/6 前进到 **4/6**；`run_state=in_progress`，剩余 `tomatonuts`、`trigger`。运行进程仍响应且 CPU 时间持续增加，未中止、未重启。产物：[运行 JSON](../results/agc_b1_six_team_full_day_runtime_snapshot_resume_20261002_r4.json)。该回放是实测执行器与实测天气条件下的恢复一致性检查，不是自由运行预测验证。
- B7 多起点自由运行筛查进程仍响应、CPU 时间持续增加；检查点原始时间戳为 2026-10-01 18:21:59 UTC（上海时间 2026-10-02 02:21:59），本轮未观察到新的原子检查点。上一份匹配的进展摘要仍为 r35（12/24）；该进程不重启。
- B8 稳定指针仍为 r105，尚未绑定 B1 r4 的新中间检查点；待 B1 运行产出稳定终态后再一起更新 B0/B8 不可变证据，避免把正在变化的文件伪装成冻结证据。
- 模型总体状态维持 `experimental`，`promotion_status=hold`。上述 92 项测试是接口、通量和恢复工程证据，不构成方程充分性、参数辨识或预测门通过。
