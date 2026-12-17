# B0 历史单动作矩阵恢复性审计 r1

## 结论

此前“旧 JSON 无法恢复”的结论过强。只读检查当前 Git 对象库后，发现一组未被引用的历史对象中存在一个有效的 2026-09-29 单动作矩阵 JSON，以及同一树对象中的配套 Markdown 报告。因此旧结果目前有可恢复候选；但它尚未从对象库物化到工作区，也没有与当时独立保存的基线哈希核对，不能直接宣称已恢复成原始基线。

## 对象与校验

- 历史 JSON 路径：`results/agc_b1_single_action_effect_matrix_v1.json`
- JSON Git blob：`0ea0da5930eadd9b229ee39ca1c1e8b4c01620b6`
- JSON 长度：986,469 bytes；SHA-256：`86604c74a079764408118d483cd342ccb49f3f5314ddfe4d6604173d61a9c78d`
- JSON 内部生成时间：`2026-09-29T01:44:06.994523+00:00`；schema：`agc-b1-single-action-effect-matrix-v1`
- 配套 Markdown blob：`eb85600a3820519254ae3e47f1e291e3940a495f`
- Markdown 长度：2,194 bytes；SHA-256：`ba8b014a919d6a0d1d9153fff62352543b1dbe10274b342ea2234f5ed303046b`
- 同一未引用根 tree：`6082fc82bfd3941fb45a21349a94914e2bec6ca0`

当前固定名 JSON 与日期版 `agc_b1_single_action_effect_matrix_20261002_r1.json` 的 SHA-256 均为 `1d7bb1c63557887a769d3f5fc9e6478b4a2cedb30382f16d597fdc94e24bde91`；两者是同一份 2026-10-01 重跑文件，不是上述 2026-09-29 候选。当前固定名报告与日期版报告则各自哈希不同于历史 Markdown blob。

## 证据边界与下一步

这次确认的是 Git 对象库里确有可解析的旧版候选，不是已恢复的工作区文件，也不是已证明的正式冻结基线。应先将两份历史 blob 以独立恢复副本保存，逐字节复核 blob ID、SHA-256、内部时间与配套报告，再更新 B0/B8 证据；在完成这些检查前，保留当前重跑副本，不覆盖或删除它，并保持 B0 `partial`。

检查只读取了现有文件和 Git 对象；未修改原始/日期版矩阵、Git refs 或其他历史产物。
