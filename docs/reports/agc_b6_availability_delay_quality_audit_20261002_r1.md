# AGC B6 可用时间、延迟情景与观测质量复核 r1

日期：2026-10-02。复核 B6 三项可复跑审计；证据只覆盖数据接口、队列边界及质量记录，不证明状态估计精度。

## 结果

- 六团队发布 CSV 都只有采样时间列，没有逐记录 `available_time` 或控制器读取时间。因此发布记录时间不能解释为零延迟；当前接口按未知可用时间拒绝进入估计器/闭环，或使用显式情景。
- 0、5、10、20、30 分钟五种声明延迟情景均通过边界测试：观测不得在可用边界前进入，且恰在边界时可用。它们是分析情景，不是从 AGC 日志辨识出的实际延迟分布。
- 六团队质量审计保留原始行、缺失和异常标记，不静默过滤 IQR 标记。每队 climate missing count 为 52；Reference 有 1 项气候状态有效性违规、14 项状态质量错误/对应起始状态排除；其他团队各有 13 项状态质量错误/起始状态排除。该统计依赖已登记的数据质量工件，不等于异常已被语义解释。
- 对应回归：B6 观测/延迟/估计器/传感器测试 **39 passed**。滤波准确度、传感器偏差/噪声、隐藏状态可观测性及记录级延迟仍未由 AGC 观测验证。

## 机器证据

- [延迟情景闸门 r1](../results/agc_b6_delay_scenario_gate_audit_20261002_r1.json)
- [六团队可用时间边界 r1](../results/agc_b6_agc_availability_boundary_audit_20261002_r1.json)
- [观测质量边界 r1](../results/agc_b6_observation_quality_boundary_audit_20261002_r1.json)

三份审计均维持 `model_status=experimental`、`promotion_status=hold`。适用边界：`audit_pass` 表示声明的数据/接口不变量成立，不代表 B6 科学验收通过。
