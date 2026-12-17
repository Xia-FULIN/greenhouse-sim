# B0 4TU 官方发布文件清单访问审计 r8

## 结论

官方记录接口当前可读，版本为 1，内嵌清单含 3 个文件。该时点证据不代表归档成员已经审查。
文件级许可与再分发结论仍未解除；本审计不把 HTTP 200 本身当成 API 成功。

## 采样记录

- 采样时间（UTC）：`2026-10-07T10:58:41.933786+00:00`。
- 记录元数据端点：[https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce](https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce)；HTTP `200`，JSON `True`，维护响应 `False`。记录 UUID/标题只有解析到有效记录时才填写。
- 记录元数据端点：[https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce](https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce)；HTTP `200`，Content-Type `application/json`，JSON `True`，维护页 `False`。
- 官方记录内文件清单：[https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce#files](https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce#files)；文件数组内嵌于公共记录 JSON。
- 共请求 1 次；HTTP 状态序列：`[200]`；Content-Type 集合：`['application/json']`。每次响应的字节数、哈希及格式判定均记录在机器结果中。
- WUR 数据集记录：[官方记录](https://research.wur.nl/en/datasets/4th-autonomous-greenhouse-challenge-dwarf-tomato-timeseries-and-i/)列出的发布物为 `Timeseries.zip` 与 `Canopy_camera.zip`。


## 记录内文件清单

记录标题：4th Autonomous Greenhouse Challenge: Dwarf Tomato Timeseries and Images ；DOI：10.4121/fa102772-32db-4b30-bace-12f2016722ce.v1；记录级许可：CC BY 4.0。

| 文件 | 字节数 | 官方计算 MD5 |
|---|---:|---|
| autonomous_greenhouse_challenge4_canopy_camera.zip | 31416872168 | 671a1c6e2b2e1627f821a36e431ceb28 |
| autonomous_greenhouse_challenge4_timeseries.zip | 6014133 | c4da1b2696c4a1e5ea5744f2482b0f93 |
| README.md | 3715 | f22125b584f3e25ae80ed87e2ba72de1 |
## 边界与下一步

虽然当前记录已解决 DOI/版本对应关系并列出归档文件，但本审计没有下载、解包或检查成员；下一步应在数据访问和许可范围允许后审查 NOTICE、引用与第三方材料。

本记录为独立采样 `20261007_r8`，不覆盖前序快照。机器结果：[agc_b0_4tu_release_access_20261007_r8.json](../results/agc_b0_4tu_release_access_20261007_r8.json)。
