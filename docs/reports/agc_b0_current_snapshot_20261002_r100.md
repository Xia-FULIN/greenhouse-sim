# AGC B0 当前工作区快照 r100

完整 SHA-256 清单见[机器证据](../results/agc_b0_current_snapshot_20261002_r100.json)。

- 源文件 724 个；发布数据 manifest 24/24 匹配。
- 本快照包含 CO₂计量语义审计、schema/semantic registry 修正及 B8 注册器更新；没有修改原始发布数据。
- 定向 B2 CO₂语义与 B8 builder 测试：**25 passed**；全仓测试未运行。
- CO₂字段证据仅支持计量列的单位/粒度交叉核对。官方文档记载午夜重置，但数据计数器在本地 07:00–08:35 出现下降；时钟/边界原因未解决。
- 不构成 AGC/Priva 阀门质量流量独立校准、模型方程充分性或预测验证。
- 模型 `experimental`，晋级 `hold`；数据 manifest 匹配。
