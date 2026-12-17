# AGC B0–B8 完成证据清单审计 r155

基于 B8 不可变捕获 r251。本审计核实登记证据存在性与 JSON 可解析性，并汇总开放事项；不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失登记证据 0；非法 JSON 0；9/9 批次仍有开放项。
- `formal_prediction_acceptance=not_passed`，`completion_proven=false`；模型保持 `experimental`，晋级保持 `hold`。
- 开放项：B0 6、B1 14、B2 7、B3 3、B4 3、B5 3、B6 3、B7 5、B8 3。
- 全仓测试：**1350 passed、0 failed，747.97 秒**；权威捕获 r251 登记了测试记录 r4。B8 捕获后，门禁哈希、4TU 更正审计和 completion-evidence 同步定向测试另有 **111 项通过**。
- B0 API 结论已纠正：不可变 r3/r4 的 25 字节响应哈希与 `{"status": "maintenance"}` 完全一致，旧解析器错误地将其计为空列表。最新审计 r5 记录元数据端点与文件列表端点的维护响应。DOI 到 4TU 记录/版本映射仍未核实，WUR 列出的发布 ZIP 尚未取得或检查；文件级许可仍开放。
- V2 根区旧状态适配器在缺失换算几何时保持库存未知；V1 六团队冻结回放仍只证明容差内重现，不证明 V2 与 V1 物理等价或自由运行预测性能。
- Reference 顶空气 RH 边界、隐藏热湿状态的独立观测、真正未触碰的时间/隔间留出、AGC 命令读回及联合预测验收仍未解决。工程测试通过不等于模型晋级。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r155.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r155.json)。  
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r251.md](agc_b8_authoritative_gate_inputs_20261007_r251.md)。  
4TU 更正审计：[agc_b0_4tu_release_access_20261007_r5.md](agc_b0_4tu_release_access_20261007_r5.md)。  
全仓测试记录：[agc_full_suite_test_20261007_r4.json](../results/agc_full_suite_test_20261007_r4.json)。  
B0 工作区快照：[agc_b0_current_snapshot_20261007_r357.md](agc_b0_current_snapshot_20261007_r357.md)。
