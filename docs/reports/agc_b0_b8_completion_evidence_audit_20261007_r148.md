# AGC B0–B8 完成证据清单审计 r148

基于 B8 不可变捕获 r244。该审计核实登记证据存在性与 JSON 可解析性，并保留各批次开放事项；不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失登记证据 0；非法 JSON 0；9/9 批次仍有开放项。
- `formal_prediction_acceptance=not_passed`，`completion_proven=false`；模型仍为 `experimental`，晋级 `hold`。
- 几何审计 r2 补齐 r1 对图纸高度的遗漏：4.130 m 垂直标注可支撑檐口以下几何体积 396.48 m³；全屋脊体积 468.48 m³ 是既有绘图推断候选，屋脊升高先验 1.35–1.65 m，`default_allowed=false`；有效混合空气体积仍未知。该审计核对了 `agc_evidence` 与 V2-B 几何注册，未发现推断全体积被作为默认值启用。
- 评价区/收获区版本差异保持未裁决；有效通风窗面积、窗高/开度曲线、幕/玻璃面积及管路几何仍开放。
- 4TU 文件列表接口三次返回 HTTP 200、25 字节 JSON 空数组，而 WUR 发布记录描述两个 ZIP。记录冲突与端点映射未解；没有下载或审查 ZIP 成员，文件级许可范围未清。
- B0 开放项 6 项；B1 登记证据 799 项、开放 14 项；B2 开放 7 项；B3 开放 3 项。
- 几何、AGC 证据、API/许可、清单和完整 B8 捕获构建器相关测试 **138 项通过**。本轮未重跑全仓测试；先前 1338 项全仓通过不是本轮变更后的全量结果。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r148.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r148.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r244.md](agc_b8_authoritative_gate_inputs_20261007_r244.md)。
几何证据修订：[agc_b0_official_geometry_evidence_20261007_r2.md](agc_b0_official_geometry_evidence_20261007_r2.md)。
4TU 发布访问审计：[agc_b0_4tu_release_access_20261007_r3.md](agc_b0_4tu_release_access_20261007_r3.md)。
