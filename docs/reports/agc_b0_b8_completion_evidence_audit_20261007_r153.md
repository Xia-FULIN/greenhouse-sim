# AGC B0–B8 完成证据清单审计 r153

基于 B8 不可变捕获 r249。本审计核实登记证据存在性与 JSON 可解析性，并汇总开放事项；不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失登记证据 0；非法 JSON 0；9/9 批次仍有开放项。
- `formal_prediction_acceptance=not_passed`，`completion_proven=false`；模型保持 `experimental`，晋级保持 `hold`。
- B0 开放 6 项；B1 登记证据 806 项、开放 14 项；B2 开放 7 项；B3 开放 3 项；B4 开放 3 项；B5 开放 3 项；B6 开放 3 项；B7 开放 5 项；B8 开放 3 项。
- 修正 V2 的旧状态适配器边界：未同时提供根区密度与有效深度时，不再把 `root_zone_water_fraction` 静默换算为 `kg/m²` 库存；缺少两项时保持库存未知，只给一项时显式报错。只有带显式换算参数的调用才会产生每平方米根区质量。V1 气候状态更新路径未修改。
- V1 六团队冻结观测回放审计 r27 通过，指标仅有登记容差内的浮点舍入差异。此项不证明 V2 与 V1 物理等价，也不证明命令响应因果关系或自由运行预测。
- 全仓 pytest：**1348 passed, 0 failed**，耗时 732.71 秒；B8 r249 捕获后，捕获器、门禁、完成审计、状态转换、根区和 AGC 直接装载的定向回归 **244 项通过**。
- 几何闭合仍未解决：固定桌面投影面积不等于实际作物占用/评估面积；有效种植区、根区分母、窗/幕/玻璃/管路有效几何以及隐藏热湿状态仍缺少独立证据。
- 当前 B1–B8 仍有未关闭项。尤其 Reference 顶空气 RH 边界、真正未触碰的时间/隔间留出、隐藏状态可观测性和联合预测门槛未通过；不得因工程测试通过而晋级模型。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r153.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r153.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r249.md](agc_b8_authoritative_gate_inputs_20261007_r249.md)。
全仓测试记录：[agc_full_suite_test_20261007_r2.json](../results/agc_full_suite_test_20261007_r2.json)。
V1 冻结回放审计：[agc_b1_v1_default_replay_current_audit_20261007_r27.md](agc_b1_v1_default_replay_current_audit_20261007_r27.md)。
