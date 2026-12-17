# V1 默认观测回放冻结对照 r1

日期：2026-10-02  
机器结果：[agc_b1_v1_default_replay_current_audit_20261002_r1.json](../results/agc_b1_v1_default_replay_current_audit_20261002_r1.json)

## 结果

- 当前工作树对冻结的 `observed_output_replay_v1.json` 重放通过：6 个团队、42 个冻结字段，无超出数值容差的差异。
- 6 个团队均仅出现已记录的浮点舍入差异；104 个数值叶差异全部满足比较政策 `rel_tol=1e-12`、`abs_tol=1e-12`。最大“差异/允许误差”比为 0.02495，出现在 `mugrow.metrics.par.bias`。
- 比较输入包含冻结基线加六团队和天气数据，共 8 个文件；当前 V1 源码指纹覆盖 123 个 Python 文件。
- 冻结基线 SHA-256：`0445d14a85ac30f96222e9aa6ac8b18abb9d0f6bd09a0bbcc1ecec2327b37117`。审计明确 `historical_artifact_written=false`，没有重写历史结果。

## 证据边界

该结果支持“当前 V1 默认观测回放与冻结结果一致到声明的浮点容差”，不证明 V2 与 V1 等价，也不证明命令驱动反事实、自由运行预测、控制收益或模型晋级条件通过。机器结果保存了逐团队状态、差异明细、输入哈希与源码哈希。
