# AGC 玻璃温室 B0–B8 执行状态增补 r39

日期：2026-10-02。承接 r37；新增 B7 六队多起点自由运行终态审查，并刷新 B0/B8 权威捕获。

- B0 当前工作区快照 r84：沿用 r82 的包含 `tools/` 清单口径，720 个源码文件哈希，发布数据 manifest 24/24 匹配。中间 r83 使用较窄的旧采集器，少记了工具脚本和采集器本身；没有文件被删除，r84 已作为一致口径的当前快照。
- B7 r48：六队各 4 个起点，共 24/24 个 24 小时 episode；内部步长 1 s，记分时距 5m、30m、60m、6h、24h。来源审计静态闭包 107/107，未登记静态 Python 路径 0；动态导入和真实运行时加载集合仍受静态审计限制。
- B7 结果是回顾性冻结协议下的条件性筛查，不是未触碰最终测试集。未来实测天气与历史设定值按行输入，但 available-time 未知，所以不是无未来信息泄漏的运营预测，也不支持因果执行器辨识。
- 与初始状态保持基线相比，候选模型在 5m/30m 的温度、RH、CO₂、PAR 全部更差；6h 温度、CO₂、PAR 较好而 RH 更差；24h 温度、RH、CO₂、PAR 全部更差。每项为 24 个团队—起点端点聚合，详见逐团队报告；该差异被保留为诊断信号，不用于重新拟合或晋级。
- B8 权威捕获 r133 绑定 B7 24/24 终态检查点；`ready=false`、`model_status=experimental`、`promotion_status=hold`。定向联合测试 27 passed in 1.95s；全仓测试未运行。
- 完成证据审计 r34：9/9 批次仍有开放项；缺失证据 0、非法 JSON 0；正式预测验收 `not_passed`；整体完成 `false`。
- Reference shadow controller replay 仍在后台执行，启动时源码早于本回合修改；同名结果文件存在且声明为 `completed_candidate_decision_diagnostics`，但未包含可核对的源码指纹，且进程仍存活。因此无法确认该文件属于当前活动运行的终态，不纳入本次验证结论。

关键证据：

- B7：[多起点进度报告 r48](agc_v2_b7_multi_origin_progress_20261002_r48.md)、[机器结果](../results/agc_v2_b7_multi_origin_free_run_20261001_r1.json)、[来源覆盖报告 r32](agc_b7_source_fingerprint_coverage_20261002_r32.md)。
- B0：[快照报告 r84](agc_b0_current_snapshot_20261002_r84.md)、[机器结果](../results/agc_b0_current_snapshot_20261002_r84.json)。
- B8：[权威捕获报告 r133](agc_b8_authoritative_gate_inputs_20261002_r133.md)、[机器结果](../results/agc_b8_authoritative_gate_inputs_20261002_r133.json)。
- 完成门槛：[审计报告 r34](agc_b0_b8_completion_evidence_audit_20261002_r34.md)、[机器结果](../results/agc_b0_b8_completion_evidence_audit_20261002_r34.json)。

整体 B0–B8 目标继续开放。运行完成、工程测试通过、预测验证通过和模型晋级是不同门槛；当前只确认 B7 批处理完成及选定定向测试通过。
