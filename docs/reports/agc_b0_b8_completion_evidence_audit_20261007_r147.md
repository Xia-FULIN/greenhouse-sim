# AGC B0–B8 完成证据清单审计 r147

基于 B8 不可变捕获 r243。该清单审计核实登记证据的存在性与 JSON 可解析性，并保留各批次开放事项；不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失登记证据 0；非法 JSON 0；9/9 批次仍有开放项。
- `formal_prediction_acceptance=not_passed`，`completion_proven=false`；模型仍为 `experimental`，晋级状态为 `hold`。
- B0 开放项 6 项；新增官方几何证据确认为 9.6 × 10 m、96 m² 毛地面和三张 1.62 × 6.12 × 0.8 m 台面。台面面积仅为几何乘积；没有据此推断净空气体积、有效通风面积、覆盖/幕布面积或加热管几何。
- 2024-06-14_2 的“评价区域接近 10 m²”与 2024-06-28 的“收获 50 株、面积随株距变化”作为不同定义保留，未合并成固定作物面积参数。
- 官方 4TU 文件端点三次返回 HTTP 200、25 字节 JSON 空数组，和 WUR 页面列出的两个 ZIP 不一致。不能推断数据集无文件；尚未取得或检查发布 ZIP，文件级许可范围继续开放。
- B1 登记证据 799 项、开放项 14 项；B2 开放 7 项；B3 开放 3 项。
- 本轮几何、API、许可、证据清单及完整捕获构建器相关测试 **116 项通过**。本轮未重跑全仓测试；此前 1338 项全仓通过发生在本轮变更之前。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r147.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r147.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r243.md](agc_b8_authoritative_gate_inputs_20261007_r243.md)。
官方几何证据：[agc_b0_official_geometry_evidence_20261007_r1.md](agc_b0_official_geometry_evidence_20261007_r1.md)。
4TU 发布访问审计：[agc_b0_4tu_release_access_20261007_r3.md](agc_b0_4tu_release_access_20261007_r3.md)。
本地归档审计：[agc_b0_source_dataset_archive_scope_20261007_r1.md](agc_b0_source_dataset_archive_scope_20261007_r1.md)。
