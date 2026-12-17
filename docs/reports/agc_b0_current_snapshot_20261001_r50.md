# AGC B0 当前工作区快照 r50

日期：2026-10-01  
机器快照：[agc_b0_current_snapshot_20261001_r50.json](../results/agc_b0_current_snapshot_20261001_r50.json)  
SHA-256：`F72A123CB292CD1DDA37B2630EE567A6BF26FEA7AA794A57F03A11DDB914C197`

- 707 个运行、测试、实验与工具 Python 源文件；24 个发布数据文件全部与现有 manifest 匹配。
- V2 状态入口边界修正通过聚焦回归测试；当前源码下 V1 冻结回放仍符合既定比较容差，历史结果未覆盖。
- 基础与显式雾化候选边图、独立 expected-edge 对账及雾化多域闭合均已按当前源码重新生成；候选/未验证证据边界保留。
- 全仓测试：**964 passed，0 failed，751.38 秒**。这证明工程回归通过，不代表模型物理充分性或预测准确性。

此快照不表示 B0/B1 完成、AGC 预测验证通过或候选模型晋级。模型仍为 `experimental`，晋级仍为 `hold`。
