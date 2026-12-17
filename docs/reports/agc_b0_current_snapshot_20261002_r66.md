# AGC B0 当前工作区快照 r66

日期：2026-10-02  
机器快照：[agc_b0_current_snapshot_20261002_r66.json](../results/agc_b0_current_snapshot_20261002_r66.json)

- 本次快照哈希了 710 个运行、测试、实验与工具源文件；发布数据 manifest 为 24/24 匹配。
- 全仓 pytest 最近结果仍是前一修订上的 977 项通过（721.62 秒）。当前修订的定向结果为：B7 摘要/指纹 17 项、B1 runtime/snapshot/closed-loop/contracts/multinode/V1 adapter 171 项、B0–B8/B8 门禁 9 项、B8 捕获器（含本次检查点路径回归）10 项通过。全仓测试尚未在这些修改后重跑。
- B7 `20261001_r1` 检查点在捕获时为 4/24；静态本地源码闭包指纹覆盖 107/107，无遗漏。两项都不是预测准确性证据。
- B0 仍为 `partial`，B1 系统验收仍开放；总体模型状态保持 `experimental`，晋级保持 `hold`。
