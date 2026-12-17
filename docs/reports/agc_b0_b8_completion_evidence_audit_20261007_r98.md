# AGC B0–B8 完成证据审计 r98

审计对象：[B8 权威输入捕获 r193](../results/agc_b8_authoritative_gate_inputs_20261007_r193.json)。本次依据当前捕获核对九个批次的登记证据是否存在、JSON 是否可解析，以及开放项是否仍保留；这不是模型科学验收。

## 当前结果

- 完成证据状态：`not_complete_open_items_remain`。
- 9/9 批次仍有开放事项；登记证据缺失 0 项、无效 JSON 0 项。
- 六团队 B7 多起点运行完成 24/24 episodes，但正式预测验收仍为 `not_passed`。
- B8 仍 `ready=false`；`model_status=experimental`、`promotion_status=hold`。
- 全量测试：`1278 passed`，1 项第三方 `fontTools` 弃用警告。随后对 B8 捕获器、当前指针和新增诊断执行定向测试：`96 passed`。

## 本次新增的 B1 诊断

基于保存的 Reference 幕上空气轨迹，新增了九个相邻五分钟区间的 RH 温度/含湿比 Shapley 分解。累计温度项为 `+14.8919 pp`，含湿比项为 `+3.8556 pp`，数值闭合误差为零。该结果只描述候选轨迹；幕上温湿度未观测，不能据此确定降温来源、调节凝结参数或宣称模型预测通过。完整逐区间表及证据边界见[诊断报告](agc_b1_reference_top_air_rh_trajectory_20261007_r1.md)和[机器结果](../results/agc_b1_reference_top_air_rh_trajectory_20261007_r1.json)。

## 仍未关闭的核心门槛

B0 的设备几何、时间和数据语义仍有缺项；B1 的 Reference 幕上 RH 边界故障仍缺独立隐藏状态观测和未触碰留出；B2–B4 的设备实际输出、计量边界和 Priva/执行器命令响应仍未完整观测；B5–B7 缺少可用于独立校准、延迟识别和正式预测验收的 untouched 留出及参数不确定性传播；B8 因依赖的预测、执行器和目标边界尚未通过验证而保持关闭。

机器明细：[agc_b0_b8_completion_evidence_audit_20261007_r98.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r98.json)。此审计证明证据登记完整性与开放事项仍被保留，不证明任何批次已完成。
