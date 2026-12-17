# AGC B0–B8 执行状态增补 r13

日期：2026-10-02。此前记录见[账本 r11](agc_b0_b8_execution_status_20261002_r11.md)。

## 当前阶段进展

- 已按要求重新读取完整 B0–B8 objective 文件。
- 单动作工程审计实际返回 `completed`：9/9 条合成命令—执行器—通量路径、无运行错误；它只覆盖 Mugrow 一个五分钟窗口，不是历史命令辨识或预测验证。日期版机器结果与报告见 [matrix JSON](../results/agc_b1_single_action_effect_matrix_20261002_r1.json) 和 [报告/来源说明](agc_b1_single_action_effect_matrix_20261002_r1.md)。
- 发生了基线完整性偏差：误把无 CLI 的实验脚本的 `--help` 当作帮助调用，脚本遂运行并覆盖固定名 `agc_b1_single_action_effect_matrix_v1` 文件。当前 workspace/B8 捕获均无旧 JSON 原始 hash，无法据其恢复旧字节。此偏差已列入 B0 `open`，不得声称 B0 历史保持验收通过。日期版当前运行另存并纳入 B8 SHA 清单；脚本已加 argparse 帮助、显式输出参数和“已有文件即拒绝覆盖”保护，回归测试 3 项通过。
- B8 捕获器记录 B0 的历史完整性开放项，并把日期版单动作证据和 hash 写入 B1。当前权威快照为[r103](agc_b8_authoritative_gate_inputs_20261002_r103.md)，九批齐全、无 stale source hash；`ready=false`、模型 `experimental`、晋级 `hold`。
- 完成清单审计[r8](agc_b0_b8_completion_evidence_audit_20261002_r8.md)：9 批、9 批有开放项，缺失证据 0、非法 JSON 0、`completion_proven=false`。
- Canonical B0 快照[r76](agc_b0_current_snapshot_20261002_r76.md)：713 个源码文件；24 个发布数据哈希符合 manifest。
- 相关定向测试 **27 passed in 1.30s**，r103 当前指针测试另 **4 passed in 0.51s**；`reference_kb.py verify` 为 `VERIFY OK`。全仓测试未重跑。

## 长审计运行状态

- B7 多起点检查点仍 11/24；r33/r17 摘要与源码覆盖审计绑定同一 checkpoint SHA，覆盖 107/107；它是回顾性中期筛查。
- 当前源码六队整日 snapshot/resume 审计仍为 2/6，进程活跃；未中止或重启。完成前不更新其证据状态。

总体目标和 B0 历史保全门仍开放。模型继续 `experimental / hold`；测试、守恒与动作接线结果均不构成预测或控制效果验证。
