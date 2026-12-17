# 当前工作树 V1 默认回放核对 r12

日期：2026-10-01  
机器结果：[agc_b1_v1_default_replay_current_audit_20261001_r12.json](../results/agc_b1_v1_default_replay_current_audit_20261001_r12.json)

## 结果

- 六团队共比较 42 个冻结团队字段；没有超出比较政策的字段差异。
- 所有非 metric 冻结字段逐位一致。
- 104 个 metric 叶节点有浮点末位差异，均满足 `rel_tol=1e-12`、`abs_tol=1e-12`；最大绝对差约 `2.96e-12`。
- 状态为 `passed_current_v1_replay_with_floating_point_roundoff`，`audit_pass=true`，没有改写历史基线。
- 本轮重跑仅刷新当前实现的 provenance 哈希；V1 观测回放的计算路径和历史对照文件均未更改。

## 证据边界

这证明当前 V1 默认观测回放在声明容差内重现冻结结果；不证明 V2 输出相同、不证明命令响应因果关系，也不证明端到端自由预测或控制收益。模型状态继续为 `experimental`，晋级状态继续为 `hold`。

