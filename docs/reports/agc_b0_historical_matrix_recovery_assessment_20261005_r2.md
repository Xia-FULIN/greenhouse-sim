# B0 历史单动作矩阵恢复与来源核验 r2

## 结果

2026-09-29 单动作矩阵 JSON 及同一历史 Git tree 中的配套 Markdown 已从未引用 Git blob 恢复到独立文件名；原固定名和 2026-10-01 重跑日期版均未覆盖。两份恢复文件均逐字节匹配对象 ID 对应内容、预期长度与 SHA-256；JSON 的 schema 和生成时间也已验证。恢复实现和防覆盖测试分别在 `tools/recover_historical_matrix_blobs.py` 与 `tests/test_b0_historical_matrix_blob_recovery.py`。

| 类型 | 恢复路径 | 来源 blob | 字节数 | SHA-256 |
|---|---|---|---:|---|
| JSON | `docs/results/agc_b1_single_action_effect_matrix_recovered_20260929_r1.json` | `0ea0da5930eadd9b229ee39ca1c1e8b4c01620b6` | 986,469 | `86604c74a079764408118d483cd342ccb49f3f5314ddfe4d6604173d61a9c78d` |
| Markdown | `docs/reports/agc_b1_single_action_effect_matrix_recovered_20260929_r1.md` | `eb85600a3820519254ae3e47f1e291e3940a495f` | 2,194 | `ba8b014a919d6a0d1d9153fff62352543b1dbe10274b342ea2234f5ed303046b` |

JSON 内 `generated_at_utc` 为 `2026-09-29T01:44:06.994523+00:00`，schema 为 `agc-b1-single-action-effect-matrix-v1`。历史 JSON 与 Markdown 在未引用 tree `6082fc82bfd3941fb45a21349a94914e2bec6ca0` 下成对出现。

## 尚未解决的来源边界

这证明恢复文件逐字节等同于该 Git blob，并且文件路径、同树配套报告及内部生成时间互相一致；它不证明该 2026-09-29 版本就是当时正式冻结并用于 B0 验收的唯一版本，因为尚未找到同时期的独立 SHA-256 基线记录。B0 的历史完整性项因此仍保留为 open。恢复文件作为可追溯候选，不替换当前固定名或 2026-10-01 日期版，也不更改历史重跑事实。

恢复测试：`python -m pytest tests/test_b0_historical_matrix_blob_recovery.py -q`（2 passed）。
