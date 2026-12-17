# AGC B0 当前工作区快照 r44

日期：2026-10-01  
机器快照：[agc_b0_current_snapshot_20261001_r44.json](../results/agc_b0_current_snapshot_20261001_r44.json)  
SHA-256：`E11A571F86CEB86E3DE1F4BC84C6295AEF2080D93EE2C255C96ADF35910EE43D`

- 707 个运行/测试/实验/工具源文件；24 个发布数据文件均与冻结 manifest 匹配。
- B0 当前审计覆盖 287 个参数注册条目、35 行 B7 多节点参数交叉表；状态仍为 partial。
- 当前全仓回归首次完成：955 passed、1 failed（652.83 s）。唯一失败是 B8 当前捕获哈希对应的 builder 在捕获后又有证据列表更新；其余 955 项通过。
- 45 项定向 B0/B1/B8 测试通过；Greenhouse 参考知识库 `VERIFY OK`。
- B8 捕获指针随后刷新；必须用新捕获重跑唯一失败的指针完整性测试，方可报告最终联合验证状态。

此快照记录工程状态，不证明模型预测验证或晋级通过。
