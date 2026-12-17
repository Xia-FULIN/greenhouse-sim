# AGC B0 当前工作区快照 r129

SHA-256 清单见[机器记录](../results/agc_b0_current_snapshot_20261002_r129.json)。共记录 743 个运行、测试、实验及工具 Python 源文件；24/24 个发布数据文件与既有 manifest 匹配。

- V1 六队 42 字段当前回放重新运行仍 bitwise exact；新工件为 `agc_b1_v1_default_replay_current_audit_20261002_r4.json`。
- B1 基础/雾化假设多域通量证据按当前源码重跑；雾化情景仍标为 hypothetical，未改写实测回放标签。
- 全仓 pytest 在刷新前完成：1052 passed、3 failed；三项均为旧证据工件的源码哈希过期。刷新后相关定向测试 31 passed；完整全仓重跑待进行。
- B7 单团队五延迟全日回放已注册，但不是自由运行预测验证。B1、B3–B8 仍有开放验收项。
- V1 保持独立；全局模型状态仍为 `experimental/hold`。
