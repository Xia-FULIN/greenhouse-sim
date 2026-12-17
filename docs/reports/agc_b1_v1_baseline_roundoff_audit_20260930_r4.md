# AGC B1：V1 冻结回放基线复核与浮点尾差审计 r4

日期：2026-09-30  
结果：六队冻结字段在声明的数值容差内通过；不是逐位完全一致  
模型状态：`experimental`；`promotion_status=hold`

机器结果：[agc_b1_v1_default_replay_current_audit_20260930_r4.json](../results/agc_b1_v1_default_replay_current_audit_20260930_r4.json)  
结果 SHA-256：`E6FAA9CC2A575F68D9E95F26334186B385AC08DF249B702F0384B9760F39B71C`  
冻结基线：[observed_output_replay_v1.json](../results/observed_output_replay_v1.json)

## 复核发现

旧的 2026-09-29 r1 审计记录 42 项团队字段逐位一致。但本次在当前工作树重新运行六队 V1 默认 observed-output replay 后，严格 `==` 审计发现六队的 `metrics` 汇总都存在极小浮点差异。r2/r3 失败审计被保留，没有覆盖。

r3 保存了逐项基线值和当前值。最大绝对差为 `2.9558577807620168e-12`，出现在 IDEAS 的 VPD MAE；指标样本数相同。其余 41 个被冻结的非 `metrics` 团队字段均保持逐位一致。该发现说明“严格位级相同”这一说法不成立，但没有看到实际状态轨迹、字段覆盖或误差样本数发生变化的证据。

## r4 判定规则与结果

对冻结输出采取明确的两层比较：

- 所有非 `metrics` 字段必须逐位相等；
- `metrics` 下的数值叶节点用 `math.isclose(rel_tol=1e-12, abs_tol=1e-12)` 比较；每个容差内差异单独记录；超出容差仍判失败。

r4 结果：六队、42 个冻结团队字段均通过；104 个 `metrics` 数值叶节点记录为容差内浮点差异；超容差差异为 0；历史基线文件未写入。团队状态标为 `within_numeric_tolerance`，不称 `bitwise_exact`。

审计 JSON 保存冻结基线、六队原始 CSV、天气 CSV 和相关 Python 源文件的 SHA-256。`tests/test_b1_v1_default_replay_current_audit.py` 校验这些指纹、容差规则和每个浮点差异；本次测试 `2 passed`。先前 B1 守恒内核、快照、组合通量和 V1 兼容测试共 `60 passed`。

## 证据边界

这支持当前 V1 默认 observed-output replay 对冻结历史结果保持数值等价（按上述窄容差），不代表 V2 等价、命令驱动反事实有效、预测验收通过或模型可晋级。历史 r1、严格失败 r2/r3 与容差审计 r4 全部保留，便于审计比较。
