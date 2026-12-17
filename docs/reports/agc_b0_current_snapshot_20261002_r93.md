# AGC B0 当前工作区快照 r93

完整 SHA-256 清单见[机器证据](../results/agc_b0_current_snapshot_20261002_r93.json)。

- 源文件 720 个；发布数据 manifest 24/24 匹配。
- B3 隐藏温度敏感性与 B7 pilot 定向套件 **15 passed in 74.56s**；B4 结果登记后，B8 捕获器/B3 审计合同 **23 passed, 1 deselected in 0.39s**。被排除的高成本真实 pilot 场景在首套件中通过；全仓测试未运行。
- B3 r5 是 analyst 隐状态先验敏感性，不构成 AGC 状态校准或预测验证。B4 Reference 回放已经完成，但预 provenance 运行不能补造源码/数据哈希。
- 工程测试通过不等于控制行为或温室预测验证；V1 仍冻结，晋级保持 `hold`。
