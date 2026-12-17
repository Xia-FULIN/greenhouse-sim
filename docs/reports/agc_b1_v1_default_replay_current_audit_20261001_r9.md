# 当前工作树 V1 默认回放核对 r9

日期：2026-10-01  
状态：当前 V1 冻结对照回放通过声明的数值比较政策；不是 V2 等价或预测验证。

机器结果：[agc_b1_v1_default_replay_current_audit_20261001_r9.json](../results/agc_b1_v1_default_replay_current_audit_20261001_r9.json)。

## 结果

- 六团队共比较 42 个冻结团队字段；没有超出比较政策的字段差异。
- 所有非 metric 冻结字段逐位一致。
- 104 个 metric 叶节点有浮点末位差异，均满足 `rel_tol=1e-12`、`abs_tol=1e-12`；最大绝对差约 `2.96e-12`。准确状态为 `passed_current_v1_replay_with_floating_point_roundoff`，不是 bitwise exact。
- 审计 `audit_pass=true`，没有改写历史基线文件；源码哈希已更新到当前工作区。

本次重跑是因为实验性库存更新模块发生边界处理修改，导致旧审计的源文件哈希不再匹配。V1 回放的度量结果仍满足冻结比较政策。

## 证据边界

这证明当前 V1 默认观测输出回放在声明容差内重现冻结结果；它不证明 V2 输出相同、不证明命令响应因果关系，也不证明端到端自由预测或控制收益。
