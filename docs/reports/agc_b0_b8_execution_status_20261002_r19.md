# AGC B0–B8 执行状态增补 r19

日期：2026-10-02。前序记录见[账本 r18](agc_b0_b8_execution_status_20261002_r18.md)。

- 按持续任务要求重读 B0–B8 目标文件。目标文件关于 V2 中央内核尚未建立的描述与当前代码不符；继续在现有 V2 主接口上推进。
- **B1 整日恢复审计 r4 已完成：6/6 团队 passed**，每队 288 个间隔、5 s 子步；所有团队的直接与恢复分支最终物理状态/完整快照完全一致，积分过程总量和最大诊断均在 `1e-12` 容差内，且都实际从六小时部分检查点恢复。结果与边界见[报告](agc_b1_six_team_full_day_runtime_snapshot_resume_20261002_r4.md)。这是回放恢复工程证据，不是自由运行预测或 B1 总体验收。
- 捕获器已新增 fail-closed 的逐团队 B1 终态验证（场景、全部全局断言、六队逐项断言及来源源码哈希），相关构建器与门禁测试通过。B8 r107 最初绑定 B7 13/24，后因运行前进再次捕获为[r108](agc_b8_authoritative_gate_inputs_20261002_r108.md)，绑定 B0 当前源码快照 r2、B1 r4、B7 r37/r21（14/24）。B8 `ready=false`。
- B4 控制模式合同专项核验：auto/manual/limited/fault、available-time gating、VIP 分离、限值溯源、状态快照/恢复与自由运行边界对应测试 **48 passed**；新增[控制模式合同审计](agc_b4_control_mode_contract_audit_20261002_r1.md)。这不是 Priva 内部算法重建，也未通过独立命令响应留出。
- B0 当前快照 r2 再次核验发布数据 24/24 哈希匹配，并捕获 710 个运行/测试/实验/配置源码哈希；见[报告](agc_b0_dataset_integrity_20261002_r2.md)。历史动作矩阵原始覆盖事件仍未解决。
- r108 完成证据清单审计见[r13](agc_b0_b8_completion_evidence_audit_20261002_r13.md)：9/9 批次已登记、缺项 0、JSON 错误 0，但九批均有开放项，预测验收 `not_passed`、晋级 `hold`。
- r108 之后 B8 捕获器、权威指针和 B1 审计回归 **23 passed**。此前本阶段焦点组另有 70 项通风/多节点、22 项 snapshot/B8、63 项 B8/B4 定向测试通过；未重跑全仓 pytest。
- B7 仍在执行；过程检查点必须与各自的进度摘要、107/107 源闭包审计和 B8 哈希捕获保持同一 SHA。模型总体状态继续为 `experimental / hold`。
