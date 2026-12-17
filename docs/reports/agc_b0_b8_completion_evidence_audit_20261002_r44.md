# AGC B0–B8 完成证据审计 r44

来源：`docs/results/agc_b8_authoritative_gate_inputs_20261002_r147.json`；机器结果：[审计 JSON](../results/agc_b0_b8_completion_evidence_audit_20261002_r44.json)。

- 9/9 批次仍有开放项；缺失批次 0，登记证据缺失 0，非法 JSON 0。
- B1 登记了六队同日 24 小时 0.5/1.0 s 多节点候选数值收敛证据及 r1→r5 边界、源码指纹和引用勘误。12 个 checkpoint 哈希一致；历史运行使用的审计源码指纹与当前源码有别，未宣称重跑。
- 证据仅支持 2024-09-03 同日条件回放下的数值步长一致性和通量账本残差检查；不证明方程充分、AGC 参数校准、隐藏状态可观测、跨天气/日期泛化或自由运行预测性能。
- 正式预测验收 `not_passed`；晋级 `hold`；`completion_proven=false`。
- 本审计只核对登记文件存在性和 JSON 语法，不替代物理或预测验收。
