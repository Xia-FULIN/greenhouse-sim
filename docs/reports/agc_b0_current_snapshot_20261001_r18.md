# AGC B0 当前工作区快照 r18

本快照从 r16 刷新完整源码/测试/实验/工具清单、发布数据哈希及官方文档哈希，并纳入可复用的版本化 B8 捕获生成器。r17 是生成器改造过程中的中间快照；r18 对应最终生成器源码。

- 源码/测试/实验/工具文件数量：**703**
- 发布数据 manifest：**24/24** 项哈希匹配
- B7 中间结果：生成时由 checkpoint 与 `agc_v2_b7_multi_origin_progress_20261001_r14.json` 的哈希一致性门禁核实
- 参考知识库：本轮执行 `python tools/reference_kb.py verify`，此前结果为 `VERIFY OK`
- 全仓测试未重跑；生成器改造过程中的测试失败仅因稳定指针仍绑定旧生成器哈希，须以新不可变捕获生成后的定向测试结果为准。

机器快照：[agc_b0_current_snapshot_20261001_r18.json](../results/agc_b0_current_snapshot_20261001_r18.json)。

机器快照 SHA-256：`9dbc121aa4bd6b3d7b5efc6cd5ccf46bf763d236d4886a335f7457dce3331597`。

本快照是工作区哈希证据，不代表 B0–B8 总体验收、B7 预测验证或模型晋级。
