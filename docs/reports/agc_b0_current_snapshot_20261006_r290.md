# B0 当前工作区快照 r290

捕获时间（UTC）：2026-10-06T09:40:41.721583+00:00

- Python 源码、实验、测试和工具：839 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 测试证据：Full pytest after composite required-input guard: 1241 passed, 9 failed; failing items traced to explicit pre-guard source-hash drift and stale B8 pointer. B8 registrations now annotate exact composite-flux historical artifacts as pre-guard, and fogging reconciliation exposes model-source drift separately from diagnostic-only drift. Focused composite, conservation, fogging, path-ablation, and candidate-activity tests pass; B8 stable pointer refresh remains pending.。
- 预测验收：not_passed; engineering regression is not predictive validation。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261006_r290.json](../results/agc_b0_current_snapshot_20261006_r290.json)。
