# AGC 玻璃温室 B0–B8 执行状态增补 r38

日期：2026-10-02。承接 r37；B7 六队多起点自由运行现已终止并生成完整结果，B0/B8 权威捕获同步刷新。

- B0 当前工作区快照 r83：717 个运行/测试/实验源码文件；发布数据 manifest 24/24 匹配，未匹配 0。官方文档差异仍未自动裁决，V1 默认路径保持单独标识。
- B7 r48：六队各 4 个起点，共 24/24 个 24 小时 episode；内部步长 1 s，记分时距 5m、30m、60m、6h、24h。源码指纹静态闭包覆盖 107/107，未登记静态 Python 路径 0；动态导入和真实运行时加载集合仍受审计方法限制。
- B7 结果不是“验证通过”：候选与初始状态保持基线比较，5m/30m 的室内温度、RH、CO₂和 PAR 全部更差；6h 温度、CO₂和 PAR 改善而 RH 更差；24h 温度、RH、CO₂与 PAR 均更差。指标为 24 个团队—起点端点的描述性聚合，团队间另有报告。
- B7 是回顾性冻结协议，不是未触碰最终测试集；未来实测天气和历史设定值按行输入，但可用时刻未知，因此不是无未来信息泄漏的运营预测技能评估，也不支持因果执行器辨识。
- B8 权威捕获 r132 绑定 B7 24/24 终态检查点；`ready=false`、`model_status=experimental`、`promotion_status=hold`。定向联合测试 27 passed in 1.95s；全仓测试未运行。
- 完成证据审计 r33：9/9 批次仍有开放项；缺失证据 0、非法 JSON 0；正式预测验收 `not_passed`；整体完成 `false`。
- 独立 Reference shadow controller replay 进程仍在运行；其启动时源码早于当前回合修改。尚无已核验的终态结果，不将其纳入本次验证结论。

关键证据：

- B7 结果摘要：[多起点进度报告 r48](agc_v2_b7_multi_origin_progress_20261002_r48.md)；[机器结果](../results/agc_v2_b7_multi_origin_free_run_20261001_r1.json)。
- B7 来源覆盖：[报告 r32](agc_b7_source_fingerprint_coverage_20261002_r32.md)。
- B0 快照：[报告 r83](agc_b0_current_snapshot_20261002_r83.md)；[机器结果](../results/agc_b0_current_snapshot_20261002_r83.json)。
- B8 权威捕获：[报告 r132](agc_b8_authoritative_gate_inputs_20261002_r132.md)；[机器结果](../results/agc_b8_authoritative_gate_inputs_20261002_r132.json)。
- 完成门槛：[审计报告 r33](agc_b0_b8_completion_evidence_audit_20261002_r33.md)；[机器结果](../results/agc_b0_b8_completion_evidence_audit_20261002_r33.json)。

整体 B0–B8 目标继续开放。运行完成、工程测试通过、预测验证通过和模型晋级是不同门槛；当前只确认本次运行完成与选定定向测试通过。
