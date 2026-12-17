# AGC B0 当前工作树完整性快照 r7

日期：2026-10-02。记录 `SetpointScheduleRead → ControlIntent` 桥接及 lineage 字段兼容修正后的源码状态；不替代 V1 冻结基线。

- 发布数据 manifest：**24/24** 文件 SHA-256 一致，0 项不匹配。
- 当前运行/测试/实验/配置源码：714 个文件已记录哈希。
- 定向测试：**55 passed**，包括 schedule 规则、快照往返、`ControlIntent` 时间语义、replay 追踪、B8 门禁和六队恢复回归。
- Reference 全年五种延迟情景完整回放仍在运行，尚未核验结果。

逐文件证据：[机器快照](../results/agc_b0_dataset_integrity_20261002_r7.json)。
