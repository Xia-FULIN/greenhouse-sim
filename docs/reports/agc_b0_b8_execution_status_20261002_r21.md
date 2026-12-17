# AGC 玻璃温室 B0–B8 执行状态增补 r21（运行身份更正）

日期：2026-10-02。此更正增补 r20，不删除历史记录。r20 中的 24/24 结论对应另一条已完成的旧运行，不对应当前活动 B7 主运行。

## 当前权威状态

- 活动 B7 进程命令行使用 `agc_v2_b7_multi_origin_free_run_20261001_r1.json.checkpoint.json`，运行指纹为 `f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`。当前检查点为 **14/24**，覆盖 Agrifusion 4 个、Ideas 4 个、Mugrow 4 个、Reference 2 个起点；TomatoNuts 与 Trigger 尚无完成起点。
- 正确活动运行摘要为[r39](agc_v2_b7_multi_origin_progress_20261002_r39.md)，静态源码覆盖审计为[r23](agc_b7_source_fingerprint_coverage_20261002_r23.md)：二者 checkpoint SHA 均为 `a2a939bf…d8e5ad`，声明的 107 个 Python 文件覆盖 AST 静态闭包 107 个。该静态覆盖不等同于运行时动态依赖追踪或预测验证。
- 截至 14/24，候选相对初始状态保持基线在 5 分钟温度 MAE 为 1.848°C 对 0.171°C、RH 为 3.65 对 1.05 个百分点、CO₂为 97.59 对 25.21 ppm；24 小时端点分别是温度 1.51 对 1.41°C、RH 27.69 对 5.94 个百分点、CO₂ 271.07 对 62.07 ppm。短时和 24 小时温湿度/CO₂筛查明显退化；这是不完整的回顾性条件筛查，基线也不是运营天气/动作基线。
- B8 权威捕获[r111](agc_b8_authoritative_gate_inputs_20261002_r111.md)显式绑定活动 `20261001` 检查点、r39/r23、B0 当前工作树快照 r3、B1 整日恢复审计 r4 和 48 项定向回归；`ready=false`。
- 完成证据审计[r15](agc_b0_b8_completion_evidence_audit_20261002_r15.md)：9/9 批次有登记，缺失文件和 JSON 错误均为 0，但 9/9 批次仍有开放项；正式预测验收 `not_passed`、晋级 `hold`。

## 运行身份说明

`agc_v2_b7_multi_origin_free_run_20260930_r1.json.checkpoint.json` 是不同指纹 `2c4c7c…4de7a135` 的旧检查点，已完成 24/24。由它生成的 r38/r22/r109/r110 作为该旧 run 的独立记录予以保留；它们不能描述当前 `20261001` 活动运行。先前自动选择默认检查点导致这两条身份混淆，本增补及 B8 r111 已修正绑定关系。之前的执行账本[r20](agc_b0_b8_execution_status_20261002_r20.md)中相反表述以本更正为准。

本轮影子回放时间门禁加固仍成立：每个保持值须有已知时区、采样时间与可用时间不晚于读时刻，且年龄不超过 1800 秒；48 项定向测试通过。B0 数据 24/24 哈希匹配。总体状态仍为 `experimental / hold`。
