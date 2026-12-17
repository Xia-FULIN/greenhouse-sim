# AGC B1：V1 冻结回放基线当前源指纹复核 r6

日期：2026-09-30  
结果：[agc_b1_v1_default_replay_current_audit_20260930_r6.json](../results/agc_b1_v1_default_replay_current_audit_20260930_r6.json)  
状态：V1 冻结输出在声明容差内通过；记录当前源代码指纹  
模型状态：`experimental`；`promotion_status=hold`

## 结果

在增加执行器 `available_time`、闭环控制器读取边界和数据类位置参数兼容测试后，重新运行六团队 V1 默认 observed-output 回放。r6 的 `audit_pass=true`，六队 42 个冻结团队字段均通过：仅 `metrics` 数值叶节点使用 `rel_tol=1e-12`、`abs_tol=1e-12`；所有非指标冻结字段逐位相等。历史冻结结果未被写入或覆盖。

r6 记录本次运行输入及源文件 SHA-256。r4 和 r5 均保留为历史审计结果；r6 是对应当前工作树的源指纹版本。

## 边界

该结果只验证 V1 历史执行器回放与冻结结果的一致性，不证明 V2 候选预测、AGC 通信延迟或控制逻辑等价，也不构成模型晋级依据。
