# B0 离线说明书压缩包许可范围审计 r1

## 结论

当前两个离线说明书 ZIP 均未达到再分发许可清理门槛：包内未发现 `LICENSE` 或 `NOTICE`，仓库根目录未发现项目许可证文件，`pyproject.toml` 也未声明项目许可证。AGC 数据集 DOI 的 DataCite 元数据登记 CC BY 4.0，只支持该数据集 DOI 级权利声明，不能自动授权本项目源码、图表或说明书整体再分发。

因此，本审计状态为 **not cleared for redistribution**。这不是判定内容侵权，也不是法律意见；它表示当前证据不足以放行再分发。

## 检查范围与事实

- `model-explained-offline.zip`：243 个 ZIP 成员，5,164,525 字节；SHA-256 `0FAE3AD875D3A14463B05D1BFF6E0DD194F19747A4AC828BC9DB38B2E080B21F`。
- `model-explained-three-parts.zip`：246 个 ZIP 成员，5,444,772 字节；SHA-256 `61D5EC603AB676A514550F1FC9C371C26D01F51A72787157A5EDF3AFA10564DF`。
- 两包的冻结来源清单各登记 122 个本地运行时源码快照，以及 7 个测量 CSV 输入引用；ZIP 内没有 CSV 成员。该事实只能说明原始 CSV 未被直接打包，不能证明包内不存在任何由数据生成的图表或摘要。
- 本次成员名检查未发现随包分发的 GreenLight 或 Greenhouses Modelica Library 源码；但没有逐项审查每张图、公式转述、文献摘录或其他第三方素材。
- ZIP 清单和哈希对应的是当前已有离线说明书包；不能据此推断它们曾公开发布或获得外部授权。

## 放行前必须完成

1. 由权利人确定并登记本项目代码/文档许可证。
2. 审查图表、公式转述、引文和第三方素材的来源与许可。
3. 从冻结版本重新生成压缩包，并加入获批的许可证、署名和 NOTICE。
4. 重新核验成员清单、哈希及数据派生内容。

机器记录：[agc_b0_offline_archive_license_scope_20261007_r1.json](../results/agc_b0_offline_archive_license_scope_20261007_r1.json)。本审计不改变运行时模型；全局状态仍为 `experimental/hold`。
