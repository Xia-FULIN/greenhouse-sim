# AGC B0 当前工作区快照 r96

完整 SHA-256 清单见[机器证据](../results/agc_b0_current_snapshot_20261002_r96.json)。

- 源文件 725 个；发布数据 manifest 24/24 匹配。
- 新增六队 24 小时多节点 0.5/1.0 s 步长结果的边界勘误和 B8 注册：原 r1 数值结果与 12 个 checkpoint 保留；r3 只修正过时 open item，并记录 checkpoint 源码指纹。
- 12 个 checkpoint 文件哈希均与 r1 reproduction 清单一致；checkpoint 所记录的审计脚本指纹与当前修复源码不同，因此没有声称按当前源码重跑数值矩阵。
- 聚焦 B1 收敛、勘误、目标步长与 B8 捕获器测试：**34 passed**；全仓测试未运行。
- 结果仅支持 2024-09-03 同一条件回放下的数值步长一致性和账本残差检查；额外天气/执行器情景、独立留出、方程充分性、参数校准和自由运行预测仍未通过验收。
- 模型保持 `experimental`，晋级状态保持 `hold`；数据文件哈希与既有 manifest 匹配。
