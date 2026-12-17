# AGC B0–B8 完成证据清单审计 r151

基于 B8 不可变捕获 r247。本审计核实登记证据存在性与 JSON 可解析性，并汇总开放事项；不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失登记证据 0；非法 JSON 0；9/9 批次仍有开放项。
- `formal_prediction_acceptance=not_passed`，`completion_proven=false`；模型保持 `experimental`，晋级保持 `hold`。
- B0 开放 6 项；B1 登记证据 801 项、开放 14 项；B2 开放 7 项；B3 开放 3 项；B4 开放 3 项；B5 开放 3 项；B6 开放 3 项；B7 开放 5 项；B8 开放 3 项。
- 几何注册将桌面投影明确作为固定几何参考，不等同于作物实际占用面积或竞赛评估面积。有效种植/评估面积、根区分母映射及窗、幕、玻璃和管路有效几何仍待证据确认；没有将未知几何写入运行时默认值。
- 4.130 m 图纸垂直标注支持檐口以下几何子体积 396.48 m³；468.48 m³ 全屋脊体积仍是依赖 1.50 m 屋脊升高先验的绘图推断候选，`default_allowed=false`；有效混合空气体积仍未知。
- 评价区/收获区版本差异仍未裁决。4TU 文件列表接口与 WUR 发布记录的文件数量差异、归档成员审查和文件级许可范围仍开放。
- V1 当前回放审计 r26 通过：六团队冻结字段保持一致，指标仅存在审计规则范围内的浮点舍入差异；这不证明 V2 等价、命令响应因果关系或自由运行预测性能。
- 全仓 pytest：**1346 passed, 0 failed**，运行时间 743.99 秒。该结果发生在 B8 r246 捕获之后，已作为独立机器证据登记，并由 r247 捕获；工程测试通过不代表预测验收或模型晋级。
- B8 r247 捕获后，捕获器、权威门禁和完成度审计回归再通过 **106 项**；当前指针与 r247 不可变 JSON 的 SHA-256 一致。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r151.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r151.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r247.md](agc_b8_authoritative_gate_inputs_20261007_r247.md)。
全仓测试记录：[agc_full_suite_test_20261007_r1.json](../results/agc_full_suite_test_20261007_r1.json)。
V1 冻结回放审计：[agc_b1_v1_default_replay_current_audit_20261007_r26.md](agc_b1_v1_default_replay_current_audit_20261007_r26.md)。
几何证据修订：[agc_b0_official_geometry_evidence_20261007_r2.md](agc_b0_official_geometry_evidence_20261007_r2.md)。
4TU 发布访问审计：[agc_b0_4tu_release_access_20261007_r3.md](agc_b0_4tu_release_access_20261007_r3.md)。
