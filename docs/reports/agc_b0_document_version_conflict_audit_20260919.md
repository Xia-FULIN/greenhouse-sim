# B0 官方文档版本冲突审计（2026-09-19）

本审计只检查两版官方文档是否存在、哈希是否已记录，以及已知差异是否仍保留为待确认；不替用户裁决冲突。

| 文档角色 | 版本 | 文件存在 | SHA-256 |
|---|---|---|---|
| primary | 20240614_2 | True | `785423fbe8b1244a00af56b362461dcdbd621c87567b0c9847b5731e323e1ebf` |
| comparison | 20240628 | True | `d887bc419761579d59f76192c5282dfad5833afd01fd8162d929c7d9c93bf9c7` |

| 已知差异 | 状态 |
|---|---|
| irrigation cumulative minutes wording | `requires_user_confirmation` |
| drainage unit and denominator | `requires_user_confirmation` |
| Table 4 control channels | `requires_user_confirmation` |

审计通过：`True`；冲突保持未决：`True`。

20240614_2 保持主文档，20240628 保持对照文档；灌溉累计分钟、排液单位/分母和 Table 4 控制通道差异均未自动合并。

机器结果：[JSON](../results/agc_b0_document_version_conflict_audit_20260919.json)
