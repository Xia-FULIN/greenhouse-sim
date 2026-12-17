# AGC 官方文档版本差异复核 r1

本复核对两份固定 PDF 的 Table 4 做了逐页文本提取与图像核对。原始 P0 确认矩阵和 2026-09-19 历史审计均未覆盖；本记录只修正对差异类别的描述，不更改运行时语义。

- 主文档 `20240614_2` SHA-256：`785423fbe8b1244a00af56b362461dcdbd621c87567b0c9847b5731e323e1ebf`（印刷页 15–16）
- 对照文档 `20240628` SHA-256：`d887bc419761579d59f76192c5282dfad5833afd01fd8162d929c7d9c93bf9c7`（印刷页 16–17）
- Table 4 控制行一致：`True`
- 灌溉累计分钟：主文档=False；对照文档=True
- 排液单位：主文档 `litre/m2`；对照文档 `litre/(10 pots)`

## 解释

旧审计所列 `Table 4 control channels` 不是这两版 Table 4 控制行之间的版本差异：逐行控制字段和单位相同。实际可见的 Table 4 差异属于测量字段：20240628 增加灌溉累计分钟，并把排液单位从 `litre/m²` 写为 `litre/(10 pots)`。两项真实差异仍待权威确认；不能仅凭文档版本或候选换算把数据合并。

本复核没有证明发布 CSV/metadata 与哪一版测量定义一致；需要后续字段元数据、原始计量来源或 AGC/WUR 确认。模型维持 `experimental / hold`。

机器结果：[JSON](../results/agc_b0_document_version_conflict_recheck_20261006_r1.json)
