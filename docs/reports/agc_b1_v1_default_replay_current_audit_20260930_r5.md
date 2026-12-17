# AGC B1：V1 冻结回放基线当前源指纹复核 r5

日期：2026-09-30  
结果：[agc_b1_v1_default_replay_current_audit_20260930_r5.json](../results/agc_b1_v1_default_replay_current_audit_20260930_r5.json)  
状态：V1 冻结输出在声明容差内通过；保留当前源代码指纹  
模型状态：`experimental`；`promotion_status=hold`

## 结果

在执行器 `available_time` 数据契约、V2 快照序列化和闭环控制器可见性边界更新后，重新运行六团队 V1 默认 observed-output 回放，与冻结基线比较。r5 结果为 `audit_pass=true`，六队 42 个团队字段通过；仅 `metrics` 数值叶节点采用 `rel_tol=1e-12`、`abs_tol=1e-12`，所有非指标冻结字段逐位相等。回放未写入或覆盖原始冻结结果。

r5 同时记录本次回放的输入与源文件 SHA-256，以取代“当前审计”测试继续拿 r4 的旧源代码指纹比对新工作树。r4 和更早结果保留为历史证据，不改写。

## 边界

这只说明 V1 历史执行器回放对冻结结果保持规定数值等价，不说明 V2、新增可用性逻辑的预测准确性或控制器复原性，也不构成模型晋级依据。
