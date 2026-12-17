# AGC B0 当前工作区快照 r101

完整 SHA-256 清单见[机器证据](../results/agc_b0_current_snapshot_20261002_r101.json)。

- 源文件 724 个；发布数据 manifest 24/24 匹配。
- 快照包含 CO₂计量语义审计、schema/semantic registry 修正及 B8 注册器更新；原始发布数据未修改。
- 定向 B2 CO₂语义、B8 capture builder 和 B8 authoritative gate 测试：**29 passed**；全仓测试未运行。
- 六队 129,440 个非重置相邻样本支持 `energy/co2_dosage` 为 kg/m²区间计量；官方午夜重置与观测到的本地 07:00–08:35 计数器下降未解释。
- 该交叉核对不等于 AGC/Priva 阀门质量流量的独立校准，也不构成预测验证。
- 模型 `experimental`，晋级 `hold`；数据 manifest 匹配。
