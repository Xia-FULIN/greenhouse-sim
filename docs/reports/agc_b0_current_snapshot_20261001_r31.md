# AGC B0 当前工作区快照 r31

冻结本轮 V2 温度物理边界修复、回归测试及 B7 多起点运行完成证据。

- 源码/测试/实验/工具文件：**706** 项逐文件 SHA-256
- 发布数据：**24/24** 项与既有 manifest 匹配；原数据未修改
- V2 守恒内核、runtime、闭环及通量组合专项：**105 passed**
- B7 多起点：**24/24** episode 完成；属于回顾性条件自由运行筛查，不是 untouched test 或预测晋级证据
- B7 24h 温度 MAE：候选 1.640°C，persistence 1.371°C；RH、CO₂候选误差显著较高
- 绝对零度：初始状态与热通量更新均加入显式拒绝及诊断；总体 B1 尚未验收
- 全仓测试：未重跑；总体状态保持 `experimental / hold`

机器快照：[agc_b0_current_snapshot_20261001_r31.json](../results/agc_b0_current_snapshot_20261001_r31.json)。

SHA-256：`826c7ba0a945d473dc21c583d1e29a926b442505a7ed5f0039ad0e4c9d21a9cc`。

此快照冻结文件与证据状态；工程边界测试通过、B7 episode 完成和总体模型预测验证是不同门槛。
