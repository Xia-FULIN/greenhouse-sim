# AGC B0 当前工作区快照 r57

日期：2026-10-01  
机器快照：[agc_b0_current_snapshot_20261001_r57.json](../results/agc_b0_current_snapshot_20261001_r57.json)  
SHA-256：`950cfee0919ae726952dc3953b552db0e2ec7b2e53a964f17e6158b31b001382`

- 707 个运行、测试、实验与工具 Python 源文件；发布数据 24 项全部匹配既有 data manifest。
- 该快照记录 RH 边界与 B1 当前源边图/通量闭合刷新；V1 默认路径继续独立保留，没有改写历史基线数据。
- 快照 `verification.test_suite` 字段捕获时记录：RH/中央求解器/配置/多节点 112 passed；B1 expected-edge/激活对账 13 passed；B8 builder 8 passed；B8 gate 语义测试 3 passed（当时尚未刷新 pointer，因此完整 current-pointer 源哈希检查待新 capture 后执行）。
- 快照之后另行通过：B0 hydronic parameter provenance 4 passed；参考知识库校验 `VERIFY OK`。这些是后续证据，不回写快照原字段。
- 全仓测试未重跑；上述分组结果不是 B0/B1 整体验收，也不是预测验证。

B0 仍为 `partial`，B1 仍为 `acceptance_open`；正式预测验收未通过。模型保持 `experimental/hold`。

