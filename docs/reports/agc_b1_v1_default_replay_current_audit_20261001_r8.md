# 当前工作树 V1 默认回放核对 r8

日期：2026-10-01  
状态：当前 V1 冻结对照回放通过声明的数值比较政策；不是 V2 等价或预测验证。

机器结果：[agc_b1_v1_default_replay_current_audit_20261001_r8.json](../results/agc_b1_v1_default_replay_current_audit_20261001_r8.json)。

## 结果

- 六团队共比较 42 个冻结团队字段；没有超出比较政策的字段差异。
- 所有非 metric 冻结字段逐位一致。
- 104 个 metric 叶节点有浮点末位差异，均满足 `rel_tol=1e-12`、`abs_tol=1e-12`；最大绝对差约 `2.96e-12`。因此准确状态是 `passed_current_v1_replay_with_floating_point_roundoff`，不是 bitwise exact。
- 审计 `audit_pass=true`，没有改写历史基线文件。

先前 r7 工件仍是其捕获时刻的不可变审计，但它记录的源码哈希不再匹配当前工作树；r8 重新执行完整六团队 V1 回放并捕获当前源码哈希，作为本轮 V1 基线对照证据。

## 证据边界

这证明当前 V1 默认观测输出回放在声明容差内重现冻结结果；它不证明 V2 输出相同、不证明命令响应因果关系，也不证明端到端自由预测或控制收益。
