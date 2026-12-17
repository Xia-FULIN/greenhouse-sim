# AGC B0–B8 完成证据清单审计 r121

基于最新 B8 权威捕获 r216。该审计检查登记证据文件是否存在、JSON 是否可解析；不替代各批科学、数值、预测或控制验收。

- B0–B8：9/9 批次登记完整；缺失批次 0。
- 缺失证据：0；非法 JSON：0。
- 仍有开放项：9/9 批次。
- 全仓回归：1299 passed（724.39 秒，退出码 0）。这只证明本次软件测试通过，不代表正式预测验收。
- 正式预测验收：`not_passed`；`completion_proven=false`。
- 当前模型状态：`experimental`；晋级：`hold`。
- 最新 B8 门禁：`ready=false`；稳定指针与不可变 r216 捕获字节一致。

本次将全仓测试结果写入 B0 工作区快照 r341 和 B8 捕获 r216。数据集清单 24 个文件仍与既有 manifest 哈希一致。此前 B1 中央 V2 求解路径审查、共享根区热通量候选以及 B3 基质温度观测证据仍只是工程/结构证据；留出预测、Reference 高湿边界、隐藏状态独立观测和完整设备物理闭合等门槛仍未关闭。

机器审计：[agc_b0_b8_completion_evidence_audit_20261007_r121.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r121.json)

权威捕获：[agc_b8_authoritative_gate_inputs_20261007_r216.md](agc_b8_authoritative_gate_inputs_20261007_r216.md)

工作区快照：[agc_b0_current_snapshot_20261007_r341.json](../results/agc_b0_current_snapshot_20261007_r341.json)
