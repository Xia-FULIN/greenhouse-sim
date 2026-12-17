# AGC B0–B8 完成证据清单审计 r150

基于 B8 不可变捕获 r246。本审计仅核实已登记证据存在性与 JSON 可解析性，并汇总尚未关闭事项；不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失登记证据 0；非法 JSON 0；9/9 批次仍有开放项。
- `formal_prediction_acceptance=not_passed`，`completion_proven=false`；模型保持 `experimental`，晋级保持 `hold`。
- B0 开放 6 项；B1 登记证据 801 项、开放 14 项；B2 开放 7 项；B3 开放 3 项；B4 开放 3 项；B5 开放 3 项；B6 开放 3 项；B7 开放 5 项；B8 开放 3 项。
- B0 几何证据将固定桌面投影面积明确限定为几何参考量，不再把它解释成作物实际占用面积或竞赛评估面积。有效种植/评估面积、根区分母映射及窗、幕、玻璃和管路有效几何仍待证据确认；未将未知几何写入运行时默认值。
- 4.130 m 图纸垂直标注支持檐口以下几何子体积 396.48 m³；468.48 m³ 全屋脊体积仍是依赖 1.50 m 屋脊升高先验的绘图推断候选，`default_allowed=false`；有效混合空气体积仍未知。
- 评价区/收获区版本差异仍未裁决。4TU 文件列表接口与 WUR 发布记录的文件数量差异、归档成员审查和文件级许可范围仍开放。
- V1 当前回放审计 r26 通过：六团队冻结字段保持一致，指标仅存在审计规则范围内的浮点舍入差异；这不证明 V2 等价、命令响应因果关系或自由运行预测性能。
- 本轮几何、AGC 证据、B8 捕获构建器/门禁、完成度审计及数据集许可/API 相关定向测试 **136 项通过**。未重跑全仓测试；不得引用旧的全仓测试结果作为本轮验证。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r150.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r150.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r246.md](agc_b8_authoritative_gate_inputs_20261007_r246.md)。
V1 冻结回放审计：[agc_b1_v1_default_replay_current_audit_20261007_r26.md](agc_b1_v1_default_replay_current_audit_20261007_r26.md)。
几何证据修订：[agc_b0_official_geometry_evidence_20261007_r2.md](agc_b0_official_geometry_evidence_20261007_r2.md)。
4TU 发布访问审计：[agc_b0_4tu_release_access_20261007_r3.md](agc_b0_4tu_release_access_20261007_r3.md)。
