# B1 当前工作树 V1 默认回放对照审计（2026-09-19）

当前工作树重新运行六个团队的 V1 observed-output replay，并与冻结的 `observed_output_replay_v1.json` 逐字段比较。六个团队共比较 42 个冻结字段，全部精确匹配；历史结果文件未被写回。

这关闭了“当前 V1 默认回放破坏冻结历史结果”的 B1 开放项，但不等于 V2 候选物理模型与 V1 等价，也不证明命令驱动反事实或预测性能。V2 候选仍保持 `experimental / hold`。

机器结果：[JSON](../results/agc_b1_v1_default_replay_current_audit_20260919.json)。
