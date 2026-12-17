# B0 4TU 官方发布文件清单访问审计 r4

## 结论

三次请求均返回 JSON 空列表，但 WUR 记录明确列出两个发布 ZIP。因此空响应与发布记录不一致；不能把它解释为数据集没有文件，也不能据此检查压缩包内容。
文件级许可与再分发结论仍未解除；本审计不把 HTTP 200 本身当成 API 成功。

## 采样记录

- 采样时间（UTC）：`2026-10-07T04:40:28.156244+00:00`。
- 记录元数据端点：[https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce](https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce)；HTTP `200`，Content-Type `application/json`，JSON `True`，维护页 `False`。
- 官方文件列表接口：[https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce/files](https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce/files)。4TU 的 API 文档将 `/v2/articles/<dataset-id>/files` 定义为数据集文件列表接口：[4TU API 文档](https://djehuty.4tu.nl/djehuty.pdf)。
- 共请求 3 次；HTTP 状态序列：`[200, 200, 200]`；Content-Type 集合：`['application/json']`。每次响应的字节数、哈希及格式判定均记录在机器结果中。
- WUR 数据集记录：[官方记录](https://research.wur.nl/en/datasets/4th-autonomous-greenhouse-challenge-dwarf-tomato-timeseries-and-i/)列出的发布物为 `Timeseries.zip` 与 `Canopy_camera.zip`。

## 边界与下一步

本审计没有将空 JSON 列表或 HTTP 200 自动视为与 WUR 发布记录一致的文件清单，也没有下载、解包或检查官方归档成员。需要向发布记录管理方确认正确的 API/版本端点，或待接口提供与 DOI 记录一致的文件列表后，再核验文件大小并逐一检查 NOTICE、引用和第三方材料。此前不得把本审计解释为许可批准。

本记录为独立采样 `20261007_r4`，不覆盖前序快照。机器结果：[agc_b0_4tu_release_access_20261007_r4.json](../results/agc_b0_4tu_release_access_20261007_r4.json)。
