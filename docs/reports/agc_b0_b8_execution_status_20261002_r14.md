# AGC B0–B8 执行状态增补 r14

日期：2026-10-02。前序记录：[账本 r13](agc_b0_b8_execution_status_20261002_r13.md)。

- 按持续目标要求重新读取完整 objective 文件。
- B1 中央守恒、子步收敛、多节点积分和快照恢复定向组，在当前工作树重跑为 **76 passed in 39.25s**。这仅覆盖软件/数值合同；不证明完整物理方程或 AGC 预测有效。
- B1 六队整日 checkpoint/resume 实验由 2/6 推进到 **3/6**，仍在运行。未重启、未将中间状态标为通过。
- B7 多起点筛查由 11/24 推进到 **12/24**；进度 r34 与源码闭包审计 r18 使用同一检查点 SHA，源码覆盖 107/107。仍为回顾性中期筛查。
- B8 权威捕获更新为[r104](agc_b8_authoritative_gate_inputs_20261002_r104.md)：九批次齐全、捕获源码 hash 无过期项；`ready=false`、模型 `experimental`、晋级 `hold`。当前 completion audit [r9](agc_b0_b8_completion_evidence_audit_20261002_r9.md) 仍显示九批全部有开放项、`completion_proven=false`。
- B8 current-pointer 测试 4 passed in 0.53s。单动作审计 CLI/B8/完成清单/联审组的 27 项结果，以及 `reference_kb` 核验，沿用 r13；全仓测试未重跑。
- B0 仍包含一项明确未关闭的历史完整性偏差：旧固定名单动作结果 JSON 被意外覆盖，原字节无法从已保存快照恢复。本轮已继续将其列为 `open`，不声称 B0 的历史保护门通过。

完整 B0–B8 目标仍 active。应优先等待两项固定输入的运行结果，同时继续逐批关闭语义、几何、现场辨识、留出预测与闭环控制开放门；不得将现有工程测试升级为模型验证。
