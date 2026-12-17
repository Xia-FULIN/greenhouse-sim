# AGC B0 当前工作树完整性快照 r8

日期：2026-10-02。记录 schedule provenance 元数据保护规则后的当前源码版本；不替代 V1 冻结基线。

- 发布数据 manifest：**24/24** 文件 SHA-256 一致，0 项不匹配。
- 当前运行/测试/实验/配置源码：714 个文件已记录哈希。
- schedule → `ControlIntent` 的保留 lineage/拒绝诊断键不可被调用方 `strategy` 覆盖。
- 定向回归：**55 passed**。
- Reference 全年五种延迟情景 replay 仍在执行，尚未核验。

逐文件证据：[机器快照](../results/agc_b0_dataset_integrity_20261002_r8.json)。
