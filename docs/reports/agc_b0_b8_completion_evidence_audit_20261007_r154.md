# AGC B0–B8 完成证据清单审计 r154

基于 B8 不可变捕获 r250。本审计核实登记证据存在性与 JSON 可解析性，并汇总开放事项；不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失登记证据 0；非法 JSON 0；9/9 批次仍有开放项。
- `formal_prediction_acceptance=not_passed`，`completion_proven=false`；模型保持 `experimental`，晋级保持 `hold`。
- 开放项：B0 6、B1 14、B2 7、B3 3、B4 3、B5 3、B6 3、B7 5、B8 3。
- 更正 4TU API 证据语义：不可变 r3/r4 的 25 字节响应哈希与实测 `{"status": "maintenance"}` 完全一致；旧解析器把该维护载荷误计为空文件列表。新审计 r5 分别记录文章元数据与文件列表端点，均显示维护响应；WUR 所列 ZIP 与 4TU DOI/记录映射仍未核实，官方归档和文件级许可仍未检查。不得据旧 r3/r4 声称 4TU 返回了空文件集。
- 审计器和捕获器定向回归：108 项通过。全仓测试在捕获 r250 后为 **1349 passed、1 failed**；唯一失败是当前门禁已有 r250、但 completion-evidence 审计还未为 r250 生成对应条目。本 r154 正是该缺失审计条目；需重跑失败用例及全仓测试确认闭环。
- 旧根区状态适配器修正与 V1 回放审计 r27 的边界维持不变：前者阻止缺少根区换算参数时静默生成库存；后者仅证实六团队 V1 冻结回放在登记浮点容差内一致，不证明 V2 等价或预测性能。
- Reference 顶空气 RH 边界、独立隐藏状态观测、真正未触碰的时间/隔间留出、AGC 执行器读回及联合预测门槛仍未通过；不得因软件和清单测试提升模型状态。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r154.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r154.json)。  
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r250.md](agc_b8_authoritative_gate_inputs_20261007_r250.md)。  
4TU 更正审计：[agc_b0_4tu_release_access_20261007_r5.md](agc_b0_4tu_release_access_20261007_r5.md)。  
B0 工作区快照：[agc_b0_current_snapshot_20261007_r356.md](agc_b0_current_snapshot_20261007_r356.md)。
