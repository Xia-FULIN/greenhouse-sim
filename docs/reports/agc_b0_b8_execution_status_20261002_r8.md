# AGC B0–B8 执行状态增补 r8

日期：2026-10-02。此前执行记录沿用[账本 r7](agc_b0_b8_execution_status_20261002_r7.md)。本轮按完整 B0–B8 目标继续，不以阶段性快照替代总体验收。

## 本轮核实与修复

- 重新读取完整目标文件。文件把“V2 中央通量内核尚未实现”写为当前事实，但源码现状不同：`V2Runtime` 已将 `FluxBundle` 送入 `CentralConservationSolver` 并更新 `PhysicalState`。仍需满足各批次的完整验收，不能据此宣布 B1 完成。
- 发现 B8 捕获器的 current/immutable captures 只包含 B0、B1、B5、B6、B7，遗漏登记状态中已有的 B2、B3、B4、B8。修复 `build_b8_authoritative_gate_capture.py`：新捕获前从登记的 `source_state_snapshot` 恢复缺失批次、保留已有的更新批次，并在源登记缺批时 fail closed。新增覆盖九批次保留与缺项拒绝的回归测试。
- 当前 B8 捕获更新为[r95](agc_b8_authoritative_gate_inputs_20261002_r95.md)；机器快照含 B0–B8 全部九批次，`ready=false`、`experimental / hold`。修复后的定向 B8、B0–B8 清单与 B1 联审测试 **23 passed in 0.81s**。
- Canonical B0 工作区快照为[r73](agc_b0_current_snapshot_20261002_r73.md)：712 个源码文件，24 个发布数据文件与 manifest 相符。中间 r72 来自较窄范围的旧 builder，排除了 `tools/`；已明确标为不可与 canonical 数量比较，不作为门禁输入。
- B7 检查点摘要[r29](agc_v2_b7_multi_origin_progress_20261002_r29.md) 与源码闭包审计[r13](agc_b7_source_fingerprint_coverage_20261002_r13.md) 同 SHA，覆盖 107/107；捕获时为 10/24，仍是进行中的回顾性条件自由运行筛查，不是 B7 验证。
- 当前源码下的六队、整日、5 秒 V2 checkpoint/resume 审计已启动，输出为 `agc_b1_six_team_full_day_runtime_snapshot_resume_20261002_r4.json`。在它实际完成并通过前，旧 r3 仍是历史证据，不能改标 current。

## 未关闭状态

- B0 官方文档冲突、字段语义/权限缺口与有效几何/设备参数缺失仍需证据或用户裁决。
- B1 虽有中央求解器、节点通量及软件恢复结构，仍有 profile closure unknown、当前源码整日恢复重跑和物理/预测验证缺口。
- B2–B4 的设备实测/命令响应与隐藏边界证据不足；B3 隐藏表面状态仍不可由现有数据直接验证。
- B5 参数可辨识和独立留出未通过；B6 估计器仍为候选、尚无可验证逐记录可用时间；B7 的留出/预测联合门未通过；故 B8 虚拟控制只能保留 fail-closed 合同，不能作 AGC 控制效果主张。

本轮没有重跑全仓测试；`984 passed in 734.97s` 仍是此前运行记录。B7 多起点筛查和 B1 checkpoint/resume 审计均未被本账本中断或重启。整体目标继续保持 active，模型 `experimental`、晋级 `hold`。
