# B0 4TU 官方发布文件清单访问审计 r7

## 结论

官方记录接口当前可读，版本为 1，内嵌清单含 3 个文件。该时点证据不代表归档成员已经审查。
文件级许可与再分发结论仍未解除；本审计不把 HTTP 200 本身当成 API 成功。

## 采样记录

- 采样时间（UTC）：`2026-10-07T10:56:10.600442+00:00`。
- 记录元数据端点：[https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce](https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce)；HTTP `200`，JSON `True`，维护响应 `False`。记录 UUID/标题只有解析到有效记录时才填写。
- 记录元数据端点：[https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce](https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce)；HTTP `200`，Content-Type `application/json`，JSON `True`，维护页 `False`。
- 官方文件列表接口：[https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce#files](https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce#files)。4TU 的 API 文档将 `/v2/articles/<dataset-id>/files` 定义为数据集文件列表接口：[4TU API 文档](https://djehuty.4tu.nl/api/)。
- 共请求 1 次；HTTP 状态序列：`[200]`；Content-Type 集合：`['application/json']`。每次响应的字节数、哈希及格式判定均记录在机器结果中。
- WUR 数据集记录：[官方记录](https://research.wur.nl/en/datasets/4th-autonomous-greenhouse-challenge-dwarf-tomato-timeseries-and-i/)列出的发布物为 `Timeseries.zip` 与 `Canopy_camera.zip`。

## 边界与下一步

本审计不把 HTTP 200 或 JSON Content-Type 自动视为文件列表。它没有下载、解包或检查官方归档成员；需要在服务恢复后确认 DOI 与仓库 UUID/版本的对应关系，再核验文件大小并逐一检查 NOTICE、引用和第三方材料。此前不得把本审计解释为许可批准。

本记录为独立采样 `20261007_r7`，不覆盖前序快照。机器结果：[agc_b0_4tu_release_access_20261007_r7.json](../results/agc_b0_4tu_release_access_20261007_r7.json)。
