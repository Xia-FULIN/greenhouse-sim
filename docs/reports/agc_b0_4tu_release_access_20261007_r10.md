# B0 4TU 发布文件范围审计 r10

官方记录状态：`publisher_storage_maintenance_during_file_download`；记录级许可：`CC BY 4.0`。

## 有界下载检查

- `autonomous_greenhouse_challenge4_timeseries.zip`：未取得文件（HTTP `503`；错误 `Storage is temporarily unavailable for maintenance.`）。
- `README.md`：未取得文件（HTTP `503`；错误 `Storage is temporarily unavailable for maintenance.`）。
- `autonomous_greenhouse_challenge4_canopy_camera.zip`：未请求（发布记录大小 31416872168 字节；本次有界审计明确排除大型图像包）。
- 本地提取版 README：2540 字节；与发布 README 校验和匹配：`False`，不能替代发布文件审查。

## 结论与边界

归档成员已审查：`False`；文件级许可范围已确认：`False`；再分发已放行：`False`。
The archive endpoint returned a maintenance response, so no publisher archive members could be reviewed. The local extracted README is not a substitute unless its exact size and checksum match the publisher file.

记录级 CC BY 4.0 不自动等同于每个归档成员的再分发许可；模型仍为 `experimental / hold`。
