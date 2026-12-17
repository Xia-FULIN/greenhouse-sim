# 当前工作树 V1 默认回放核对 r10

日期：2026-10-01  
状态：当前 V1 冻结对照回放通过声明的数值比较政策；不是 V2 等价或预测验证。

机器结果：[agc_b1_v1_default_replay_current_audit_20261001_r10.json](../results/agc_b1_v1_default_replay_current_audit_20261001_r10.json)。

## 结果

- 六团队共比较 42 个冻结团队字段；没有超出比较政策的字段差异。
- 所有非 metric 冻结字段逐位一致。
- 104 个 metric 叶节点出现浮点末位差异，均满足 `rel_tol=1e-12`、`abs_tol=1e-12`；最大绝对差约 `2.96e-12`。状态为 `passed_current_v1_replay_with_floating_point_roundoff`，不是 bitwise exact。
- 审计 `audit_pass=true`，没有改写历史基线；V1 源码指纹已更新到本轮工作树。

本次重跑是由于候选短波/LED 模块和运行配置源码发生变化，导致旧审计的全包源码 SHA-256 不再代表当前工作树。V1 默认回放仍满足冻结比较政策。

## 证据边界

这证明当前 V1 默认观测输出回放在声明容差内重现冻结结果；它不证明 V2 输出相同、不证明命令响应因果关系，也不证明端到端自由预测或控制收益。
