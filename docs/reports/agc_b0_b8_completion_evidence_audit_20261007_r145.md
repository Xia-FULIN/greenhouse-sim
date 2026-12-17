# AGC B0–B8 完成证据清单审计 r145

基于 B8 不可变捕获 r241 与工作区快照。该清单审计核实登记证据是否存在、JSON 是否可解析，并保留各批次未关闭事项；不替代科学、物理、数值、预测或控制验收。

- B0–B8：9/9 批次；缺失登记证据 0；非法 JSON 0。
- 9/9 批次仍有开放项；正式预测验收 `not_passed`；`completion_proven=false`。
- B0 本轮新增发布数据集本地归档范围审计：扫描到 35 个实质性本地文件，其中 24 个在仓库 manifest 中登记；本地未发现 `Timeseries.zip`、`Canopy_camera.zip` 或文件级许可声明。DataCite DOI 元数据的 CC BY 4.0 是 DOI 级权利信息，不能单独证明每个本地文件均可再分发；因此相关开放项保持不变。
- B1 登记证据 799 项；B2 开放 7 项；B3 开放 3 项。B8 `ready=false`，模型仍为 `experimental`、晋级 `hold`。
- 最近一次全仓测试为 1338 passed（发生在本轮新增审计实现之前）；本轮变更后已重跑定向审计、捕获构建和证据完整性测试，未将前次全仓结果表述为本轮全量回归。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r145.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r145.json)。
权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r241.md](agc_b8_authoritative_gate_inputs_20261007_r241.md)。
数据集本地归档范围审计：[agc_b0_source_dataset_archive_scope_20261007_r1.md](agc_b0_source_dataset_archive_scope_20261007_r1.md)。
