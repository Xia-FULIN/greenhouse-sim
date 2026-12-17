# B0 4TU 官方发布文件清单访问审计 r2

> 三次空响应快照；其结论由 r3 复核报告取代。

## 结论

官方接口返回机器可读文件清单，共 0 项；此结果仍不等于已审查压缩包成员或许可例外。
文件级许可与再分发结论仍未解除；本审计不把 HTTP 200 本身当成 API 成功。

## 采样记录

- 采样时间（UTC）：`2026-10-07T03:29:41.398571+00:00`。
- 官方文件列表接口：[https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce/files](https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce/files)。4TU 的 API 文档将 `/v2/articles/<dataset-id>/files` 定义为数据集文件列表接口：[4TU API 文档](https://djehuty.4tu.nl/djehuty.pdf)。
- 共请求 3 次；HTTP 状态序列：`[200, 200, 200]`；Content-Type 集合：`['application/json']`。每次响应的字节数、哈希及格式判定均记录在机器结果中。
- WUR 数据集记录：[官方记录](https://research.wur.nl/en/datasets/4th-autonomous-greenhouse-challenge-dwarf-tomato-timeseries-and-i/)列出的发布物为 `Timeseries.zip` 与 `Canopy_camera.zip`。

## 边界与下一步

三次请求都只返回空 JSON 数组，未取得包含发布文件的清单；这与 WUR 页面列出的两个 ZIP 不一致。没有下载、解包或检查官方归档成员。空列表不能解释为数据集无文件；以 r3 的明确冲突结论为准。此前不得把本审计解释为许可批准。

前序单次访问审计 r1 记录过一次空 JSON 响应；本 r2 通过三次短间隔复核确认响应一致为空列表。r2 的 API 状态描述由 r3 补全；机器结果：[agc_b0_4tu_release_access_20261007_r2.json](../results/agc_b0_4tu_release_access_20261007_r2.json)。
