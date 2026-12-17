# B0 4TU 官方发布文件清单访问审计 r1

> 初步单次响应快照；其解释由 r3 复核报告取代。

## 结论

官方接口返回机器可读文件清单，共 0 项；此结果仍不等于已审查压缩包成员或许可例外。
文件级许可与再分发结论仍未解除；本审计不把 HTTP 200 本身当成 API 成功。

## 采样记录

- 采样时间（UTC）：`2026-10-07T03:28:15.581835+00:00`。
- 官方文件列表接口：[https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce/files](https://data.4tu.nl/v2/articles/fa102772-32db-4b30-bace-12f2016722ce/files)。4TU 的 API 文档将 `/v2/articles/<dataset-id>/files` 定义为数据集文件列表接口：[4TU API 文档](https://djehuty.4tu.nl/djehuty.pdf)。
- HTTP 状态：`200`；Content-Type：`application/json`；响应字节数：`25`；响应 SHA-256：`c43d0aca39f5c55529bbf9a93ea5053e65fc3f14e7b3b07abb44ef42497a5716`。
- WUR 数据集记录：[官方记录](https://research.wur.nl/en/datasets/4th-autonomous-greenhouse-challenge-dwarf-tomato-timeseries-and-i/)列出的发布物为 `Timeseries.zip` 与 `Canopy_camera.zip`。

## 边界与下一步

该次请求只返回 25 字节的空 JSON 数组，未取得包含发布文件的清单；这与 WUR 页面列出的两个 ZIP 不一致。没有下载、解包或检查官方归档成员。此单次响应不能区分端点/版本映射问题与服务端数据异常；以三次复核的 r3 为当前访问状态证据。此前不得把本审计解释为许可批准。

机器结果：[agc_b0_4tu_release_access_20261007_r1.json](../results/agc_b0_4tu_release_access_20261007_r1.json)。
