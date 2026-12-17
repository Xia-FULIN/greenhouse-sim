# B0 当前工作区快照 r159

基于当前工作区重新生成的不可覆盖机器快照，包含本轮 B1 Reference 补充诊断、B8 证据登记器及其测试。

- Python 源码、测试、实验与工具：762 项，逐文件 SHA-256 已记录。
- 发布数据清单：24 项，全部匹配既有 `docs/data_manifest.json`；零哈希不匹配。
- 两版官方技术文档及 GreenLight / Greenhouses 引用固定版本继续纳入证据链。
- 完整测试套件最近一次结果：1089 passed、0 failed（930.79 秒），但发生在本轮补充诊断、报告、B8 登记器和测试修改之前，不能当成本轮修改后的完整回归结果。
- 本轮之后：B8 新诊断登记测试 1 passed；随后 `tests/test_b8_capture_builder.py` 与 `tests/test_b8_authoritative_state_gate.py` 联跑时，42 passed、1 failed。失败仅因当前 B8 指针仍是旧 r14，其存档源码哈希不可能匹配刚修改的 B8 登记器；因此刷新 r15 后仍需重跑完整定向集。
- Reference 幕上空气体积四情景敏感性运行均保留了 00:50 UTC 的 RH 边界失败；它是诊断证据，不是“通过”的数值收敛结果。
- 新增 pyrgeometer / 固定天空温度边界补充审计，机器数据明确记录理想黑体换算假设及未解决的传感器视场/玻璃换算，不作为校准值。

预测验收仍未通过；模型保持 `experimental`，晋级保持 `hold`。此快照不将工程软件测试扩张为物理模型验证。

机器快照：[agc_b0_current_snapshot_20261004_r159.json](../results/agc_b0_current_snapshot_20261004_r159.json)。
