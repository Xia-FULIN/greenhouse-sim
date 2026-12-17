# AGC 玻璃温室 B0–B8 执行状态增补 r43

日期：2026-10-02。承接 r42；修复 B3 水膜隐藏温度敏感性实验 harness，完成 54 场景重跑，并刷新 B0/B8/完成审计证据。

- B3 runner 新增冠层/地面初始低温偏移与凝结系数参数的贯通及配置记录；审计读取实际 pilot 的 `interval_count`/trace 合同并逐场景计算膜量转移和质量残差。历史 r1–r4 的 54/54 错误均为 harness 参数/字段/import 缺陷，不是物理求解失败；旧产物保留。
- B3 r5：54/54 完成、0 运行错误。0°C 冷偏移无凝结；2°C 在 18 个场景中 1 个出现冠层/地面凝结；5°C 在 18 个场景中 11 个出现。最大质量守恒残差约 `3.56e-10 kg/m²`。凝结传递系数和隐藏初态为 analyst 情景，不能解释为 AGC 校准或真实表面温度证据。
- B3 报告器的相对链接缺陷在实验结束后修复，新增回归用例；该纯报告修复不改变 r5 物理计算。B0 r90 源码快照在链接修复后生成：720 源文件、manifest 24/24 匹配；B3/B7 定向测试 **15 passed in 74.56s**，全仓测试未运行。
- B8 r139 与新的 B7 progress summary r49、已登记的 Oct-01 checkpoint 及 source-coverage r32 一致绑定；B7 24/24，门禁仍 `ready=false`。构建期间 fail-closed 检查发现并阻止了两次 checkpoint/path 不匹配；均未写入错误捕获。
- 完成审计 r37：9/9 批次仍开放，证据缺失 0、非法 JSON 0，正式预测验收未通过，`completion_proven=false`。总体模型保持 `experimental`、晋级 `hold`。
- 先前 Reference 五延迟长回放仍需独立核查；不能将旧进程结果回溯标记为具备新 provenance。没有终止后台任务。

关键证据：[B3 r5 报告](agc_b3_surface_film_hidden_temperature_sensitivity_20261002_r5.md)、[B0 快照 r90](agc_b0_current_snapshot_20261002_r90.md)、[B8 捕获 r139](agc_b8_authoritative_gate_inputs_20261002_r139.md)、[完成审计 r37](agc_b0_b8_completion_evidence_audit_20261002_r37.md)。

B0–B8 总目标继续开放；本轮推进了 B3 候选表面膜敏感性工具链和证据追溯，不构成完整热湿作物网络、参数辨识、留出预测或虚拟控制的验收。
