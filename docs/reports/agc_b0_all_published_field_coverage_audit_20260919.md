# B0 全部已发布字段覆盖审计

本审计扫描六个团队 CSV 与公共 `weather.csv` 的全部表头，并分别与 `channel_info.json` 和本地 `schema_map.json` 对照。

结果共识别 83 个发布字段：其中 20 个已有本地规范映射，63 个仍属于“已发布但未映射”字段；所有扫描字段均能在 `channel_info.json` 找到元数据。每个字段现在都有一条保守语义记录，包含单位、面积基准、读写权限、时间字段、来源、证据等级和回退策略；未映射字段的本地 `kind` 固定为 `unknown`，没有被删除、补值或自动解释。

未映射字段主要包括：微气候与叶温、冠层/荧光指标、基质 EC/介电率/温度、排液 EC/pH、灌溉间隔设定与 VIP、经济成本、CO₂/通风/幕布的设定值与 VIP，以及公共天气中的 PAR、雨、风向和绝对湿度等。

因此，现有运行配置的字段审计不能代表所有发布字段都已进入统一语义层。该结果补充了 B0 的覆盖矩阵，但不改变任何运行模型或字段含义；模型保持 `experimental`，`promotion_status=hold`。

机器结果：[agc_b0_all_published_field_coverage_audit_20260919.json](../results/agc_b0_all_published_field_coverage_audit_20260919.json)
