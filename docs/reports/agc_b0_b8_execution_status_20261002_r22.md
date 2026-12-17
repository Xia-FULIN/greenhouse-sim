# AGC 玻璃温室 B0–B8 执行状态增补 r22

日期：2026-10-02。承接运行身份更正[r21](agc_b0_b8_execution_status_20261002_r21.md)。

- 活动 B7 进程仍存活，运行指纹 `f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`。本次观察到检查点推进至 **15/24**；新摘要 [r40](agc_v2_b7_multi_origin_progress_20261002_r40.md) 与源码审计 [r24](agc_b7_source_fingerprint_coverage_20261002_r24.md) 的 SHA 均为 `ed4d74db…1fb1733d`。完成队伍仍为 Agrifusion、Ideas、Mugrow、Reference；TomatoNuts/Trigger 尚未开始或完成。
- 当前已完成起点上的 5 分钟温度 MAE 为 1.76°C，对照初始状态保持为 0.17°C；RH 为 3.60 对 1.13 个百分点；CO₂为 91.57 对 24.53 ppm。24 小时端点当前 MAE 为温度 1.42 对 1.34°C、RH 28.65 对 5.71 个百分点、CO₂278.71 对 59.87 ppm。短时与多变量表现仍显示筛查退化；样本不完整且基线是初态保持，不是运营天气/动作基线。
- 新增独立的源码声明一致性检查器与 2 项单测。对活动 r24 审计复核：固定报告列出的 13 个“遗漏”源路径全部已在本检查点声明集合内，真实未声明数为 0。更正说明见[解释更正 r2](agc_b7_source_fingerprint_coverage_interpretation_20261002_r2.md)。原审计生成器处于 B7 冻结源码集合，活动运行结束前不修改。
- 相关定向回归共 **50 passed**；B0 当前工作树快照 r4 哈希 712 个源码文件，发布数据 24/24 哈希匹配，B8 捕获[r112](agc_b8_authoritative_gate_inputs_20261002_r112.md)绑定了 r40/r24 和 B0 r4，`ready=false`。
- 完成证据审计[r16](agc_b0_b8_completion_evidence_audit_20261002_r16.md)显示 9/9 批次有登记且无缺失/JSON 错误，但 9/9 批次仍有开放项；正式预测验收未通过，晋级保持 `hold`。

总体状态仍为 `experimental / hold`。该进度不构成留出预测验证或模型晋级证据。
