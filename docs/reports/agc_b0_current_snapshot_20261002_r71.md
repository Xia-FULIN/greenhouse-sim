# AGC B0 当前工作区快照 r71

日期：2026-10-02  
机器快照：[agc_b0_current_snapshot_20261002_r71.json](../results/agc_b0_current_snapshot_20261002_r71.json)

- 快照纳入 712 个源码文件；24 个发布数据文件与既有 manifest 匹配。原始发布数据未修改。
- 当前 B1 定向回归：76 passed in 40.24s；集成配置边审计测试：4 passed in 0.55s。全仓 984 passed in 734.97s 是本轮审计工具修改之前的结果，本轮未重跑全仓。
- 当前 B7 多起点筛查检查点：10/24；静态源码闭包覆盖 107/107。该筛查仍是历史天气/设定值条件下的回顾性自由运行，不是独立预测验证。
- B0 语义边界、官方文档冲突和若干字段权限/时间解释仍开放；B1 profile closure 仍 `review_required`，unknown 不得视作已关闭。
- 模型维持 `experimental`，晋级维持 `hold`；此快照不代表接受预测性能或隐藏状态辨识。
