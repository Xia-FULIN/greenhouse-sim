# AGC B0 当前工作区快照 r70

日期：2026-10-02  
机器快照：[agc_b0_current_snapshot_20261002_r70.json](../results/agc_b0_current_snapshot_20261002_r70.json)

- 快照覆盖 710 个运行、测试、实验与工具源文件；24 个发布数据文件全部符合既有 manifest。
- 捕获器新增显式当前 V1 审计输入后，全仓 pytest **984 passed in 734.97s**；B8 捕获器及 B0–B8 证据定向组 **13 passed**。
- 当前 V1 默认观测回放：六团队、42 个冻结字段，无超容差差异；104 个浮点差异全部满足 `rel_tol=1e-12`、`abs_tol=1e-12`。历史结果未被写入：[V1 回放审计 r1](agc_b1_v1_default_replay_current_audit_20261002_r1.md)。
- B7 自由运行筛查为中期 7/24，覆盖 Agrifusion 与 ideas；不是预测验证。整体模型保持 `experimental`，晋级保持 `hold`。
