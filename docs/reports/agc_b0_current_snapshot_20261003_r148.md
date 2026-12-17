# AGC B0 当前工作区快照 r148

机器清单：[agc_b0_current_snapshot_20261003_r148.json](../results/agc_b0_current_snapshot_20261003_r148.json)，SHA-256：`e9bd86440d46afa4317e9a003548f3deaab867e632fe20af0d02377868f589af`。

- 当前工作树清单记录 756 个运行、测试、实验及工具 Python 源文件；比 r147 多 6 个文件：`experiments/run_agc_b0_baseline_audit.py` 与 5 个 `tools/model_explained*` 文件。本快照仅登记，不把其来源或功能推断成模型验收证据。
- 24/24 个发布数据文件与既有数据 manifest 的 SHA-256 匹配；未修改原始数据或冻结的 V1 历史产物。
- 最近一次全仓 pytest：2026-10-03 的 `1078 passed in 949.21s`。本次六队整日恢复审计另行完成；全仓测试未在该长时审计之后重跑。
- 当前模型仍为 `experimental`，`promotion_status=hold`；B8 预测门槛未通过。

该快照更新的是当前工作区文件清单，不重写冻结基线，也不代表 B0–B8 总体验收完成。
