# AGC B0 当前工作区快照 r51

日期：2026-10-01  
机器快照：[agc_b0_current_snapshot_20261001_r51.json](../results/agc_b0_current_snapshot_20261001_r51.json)  
SHA-256：`3F793A17A751C2C2B5245064A49F169204FE62133F0FFC3A8098CB687F24906E`

- 707 个运行、测试、实验与工具 Python 源文件；24 个发布数据文件全部与现有 manifest 匹配。
- 最近一次完整全仓测试针对紧邻的先前源码版本：964 passed、0 failed。
- 此后新增 V1/V2 运行路径隔离回归测试；V2 runtime、中央守恒内核和 V1 冻结回放定向测试 70 passed。全仓测试未在此测试增量之后重跑。
- 新测试验证 V2 子步逐次消费 `FluxBundle` 并调用中央 solver；V1 simulator/updater 探针若被调用即失败。

此快照不表示 B0/B1 完成、AGC 预测验证通过或候选模型晋级。模型仍为 `experimental`，晋级仍为 `hold`。
