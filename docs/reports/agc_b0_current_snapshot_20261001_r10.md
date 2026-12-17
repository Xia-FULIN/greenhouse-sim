# AGC B0 当前工作区快照 r10

捕获时间：2026-10-01 11:38:47（Asia/Shanghai）

- 快照 JSON：[agc_b0_current_snapshot_20261001_r10.json](../results/agc_b0_current_snapshot_20261001_r10.json)
- SHA-256：`3c6a73021367c848e394610027a05e1bf2160ab4bfe02bdba3dec8a1186831f8`
- 运行、测试、实验与工具 Python 源文件：701 个；数据清单：24 个文件，24/24 哈希匹配。
- 相比 r9，本快照纳入了 B7 导入时源码覆盖审计器及其测试。该快照核对的是当前工作区文件和既有数据清单，不代表全套回归已重跑。
- 本轮定向测试：`tests/test_b7_import_time_source_coverage.py`，2 passed；全仓测试未重跑。
- B7 来源证据：导入 B7 驱动但不执行 episode，检测到 106 个导入时加载的仓库 Python 文件，其中 99 个未登记到当前检查点哈希，已登记项无哈希不匹配。详见[审计报告](agc_b7_import_time_source_coverage_20261001_r1.md)。这不是函数级运行追踪，不能断言 99 个文件都改变了轨迹。
- 当前 B7 `--resume` 的 source list 和运行指纹未改；快照/审计只为完成后修复下一次运行的来源闭包提供证据。
- 冻结 V1 默认路径、正式预测验收、`model_status=experimental` 和 `promotion_status=hold` 均未改变。
