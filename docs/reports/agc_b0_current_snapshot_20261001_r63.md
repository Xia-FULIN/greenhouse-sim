# AGC B0 当前工作区快照 r63

日期：2026-10-01  
机器快照：[agc_b0_current_snapshot_20261001_r63.json](../results/agc_b0_current_snapshot_20261001_r63.json)

- 记录 710 个运行、测试、实验与工具源文件；24 项发布数据均与既有 manifest 哈希匹配。
- B3 相变边契约定向测试 136 项通过；证据刷新后的 hydronic、fogging reconciliation、V1 replay 和 B8 builder 定向测试合计 18 项通过。
- `reference_kb.py verify` 返回 `VERIFY OK`。
- 全仓测试在证据刷新前为 972 项通过、5 项失败，失败涉及过期哈希/证据引用。已重建相应证据并通过定向测试，但本快照生成时没有重跑全仓；因此不报告全仓通过。
- V1 r14 六团队冻结回放审计通过 42 个字段比较。该结果只证明冻结路径回放一致性，不代表候选预测验证。
- 当前变更增加相变水质量边与潜热边的节点端点契约；没有提升模型状态。AGC 实际雾化响应仍未证实，雾化轨迹仅为显式假设情景。
- B0 仍为 `partial`，B1 验收仍开放；模型 `experimental`、晋级 `hold`。
